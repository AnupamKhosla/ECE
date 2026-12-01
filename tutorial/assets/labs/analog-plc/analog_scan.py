"""analog_scan.py: a line-for-line Python model of FB_AnalogIn, the PLC analogue-input function block in lesson P230.

Standard-library Python 3 only. It runs the block's scan every 0.1 s against a simulated 4-20 mA level transmitter
(0-2 m) and a simulated input card, so you can see what scaling, filtering, alarm delay and wire-break detection do.

The simulated card behaves like many PLC analogue cards set to 4-20 mA (Siemens S7 cards, for example):
raw = 0 at 4 mA and 27648 at 20 mA, linear, so 0 mA reads -6912. Check your own card's manual for its numbers.

  python3 analog_scan.py table [--full-scale 27648]
        mA -> raw counts -> level, and what the block reports, at eleven loop currents.
  python3 analog_scan.py run [--filter 2] [--hi-delay 5] [--fault-delay 2] [--full-scale 27648] [--no-check]
        Two minutes of plant: the level rises from 1.0 to 1.7 m, a 1 s noise spike to 20 mA at 20 s, the transmitter
        cable breaks at 80 s (0 mA) and is repaired at 95 s, and the level falls to 1.5 m from 100 s.
        High alarm 1.6 m with 0.05 m deadband. Writes scan.csv.
        --full-scale 32767   the classic scaling mistake: dividing by 32767 instead of the card's 27648
        --no-check           the block without its wire-break check (the PV follows the broken loop)
"""
import argparse, csv

SCAN = 0.1                      # PLC task cycle, s
LRV, URV = 0.0, 2.0             # transmitter range, m
FAULT_LO, FAULT_HI = 3.6, 21.0  # NAMUR NE 43 failure signals: at or below 3.6 mA, at or above 21 mA
RAW_LO, RAW_HI = -691, 29376    # the same limits as card counts: round((3.6 - 4) / 16 * 27648), round(17 / 16 * 27648)


def card(ma):
    """The input card: 16-bit signed result, 0 at 4 mA, 27648 at 20 mA."""
    return max(-32768, min(32767, round((ma - 4.0) / 16.0 * 27648)))


class TON:
    """IEC 61131-3 on-delay timer: Q goes TRUE once IN has been TRUE for PT seconds; IN FALSE resets it."""

    def __init__(self):
        self.et, self.q, self.was = 0.0, False, False

    def __call__(self, inp, pt):
        self.et = (min(pt, self.et + SCAN) if self.was else 0.0) if inp else 0.0   # ET counts from the first TRUE scan
        self.was = inp
        self.q = inp and self.et >= pt - 1e-9
        return self.q


class FB_AnalogIn:
    def __init__(self, full_scale=27648.0, filter_time=2.0, hi=1.6, deadband=0.05, hi_delay=5.0, fault_delay=2.0,
                 check=True):
        self.full_scale, self.tf, self.hi, self.db = full_scale, filter_time, hi, deadband
        self.hi_delay, self.fault_delay, self.check = hi_delay, fault_delay, check
        self.ton_fault, self.ton_hi = TON(), TON()
        self.pv, self.first, self.hi_cond = 0.0, True, False
        self.ma = 0.0
        self.fault = self.bad = self.hi_alarm = False

    def scan(self, raw):
        fraction = raw / self.full_scale                                     # fraction := INT_TO_REAL(Raw) / FullScale;
        self.ma = 4.0 + 16.0 * raw / 27648.0                                  # loop current, for display only
        self.bad = self.check and (raw <= RAW_LO or raw >= RAW_HI)               # NE 43 failure signal
        self.fault = self.ton_fault(self.bad, self.fault_delay)
        if not self.bad:                                                      # a bad reading never reaches the PV
            raw_pv = LRV + fraction * (URV - LRV)
            if self.first:
                self.pv, self.first = raw_pv, False
            self.pv += (raw_pv - self.pv) * SCAN / (self.tf + SCAN)          # first-order filter, time constant tf
        if self.pv > self.hi:                                                 # high alarm with a deadband
            self.hi_cond = True
        elif self.pv < self.hi - self.db:
            self.hi_cond = False
        self.hi_alarm = self.ton_hi(self.hi_cond and not self.fault, self.hi_delay)


def plant_ma(t):
    """The transmitter's loop current at time t for the run scenario."""
    if 80.0 <= t < 95.0:
        return 0.0                                                            # cable broken
    if 20.0 <= t < 21.0:
        return 20.0                                                           # noise spike
    level = 1.0 + 0.7 * min(t, 60.0) / 60.0
    if t >= 100.0:
        level = 1.7 - 0.2 * min(t - 100.0, 10.0) / 10.0
    return 4.0 + 16.0 * (level - LRV) / (URV - LRV)


def table(a):
    fb = FB_AnalogIn(full_scale=a.full_scale, filter_time=0.0)
    print(f'card: 0 at 4 mA, 27648 at 20 mA; block divides by {a.full_scale:g}; range {LRV:g}-{URV:g} m')
    print(f'{"mA":>6} {"raw":>7} {"level m":>8}  block reports')
    for ma in (0.0, 3.6, 3.8, 4.0, 8.0, 12.0, 16.0, 20.0, 20.5, 21.0, 22.0):
        raw = card(ma)
        level = LRV + raw / a.full_scale * (URV - LRV)
        fb.first = True
        fb.ton_fault = TON()
        fb.scan(raw)
        state = 'BAD (NE 43 failure signal), PV held' if fb.bad else f'PV {fb.pv:.3f} m'
        print(f'{ma:6.2f} {raw:7d} {level:8.3f}  {state}')


def run(a):
    fb = FB_AnalogIn(full_scale=a.full_scale, filter_time=a.filter, hi_delay=a.hi_delay, fault_delay=a.fault_delay,
                     check=not a.no_check)
    rows, last = [], None
    print(f'filter {a.filter:g} s, high-alarm delay {a.hi_delay:g} s, fault delay {a.fault_delay:g} s, '
          f'full scale {a.full_scale:g}, wire-break check {"off" if a.no_check else "on"}')
    for i in range(int(120.0 / SCAN) + 1):
        t = i * SCAN
        ma = plant_ma(t)
        fb.scan(card(ma))
        state = (fb.fault, fb.hi_alarm)
        if state != last:
            print(f'  {t:6.1f} s  loop {ma:5.2f} mA  PV {fb.pv:6.3f} m  fault {"ON " if fb.fault else "off"}  '
                  f'high alarm {"ON" if fb.hi_alarm else "off"}')
            last = state
        rows.append((round(t, 1), round(ma, 3), round(fb.pv, 4), int(fb.fault), int(fb.hi_alarm)))
    lo = min(r[2] for r in rows)
    spike = max(r[2] for r in rows if 20.0 <= r[0] < 26.0)
    print(f'noise spike 20-21 s (true level 1.233 m): PV peaked at {spike:.3f} m')
    print(f'lowest PV the block reported: {lo:.3f} m; PV at 60 s (true level 1.700 m): '
          f'{next(r[2] for r in rows if r[0] == 60.0):.3f} m')
    with open('scan.csv', 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['seconds', 'loop_ma', 'pv_m', 'fault', 'high_alarm'])
        w.writerows(rows)
    print('wrote scan.csv')


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
sub = ap.add_subparsers(dest='cmd', required=True)
t = sub.add_parser('table')
t.add_argument('--full-scale', type=float, default=27648.0)
r = sub.add_parser('run')
r.add_argument('--filter', type=float, default=2.0)
r.add_argument('--hi-delay', type=float, default=5.0)
r.add_argument('--fault-delay', type=float, default=2.0)
r.add_argument('--full-scale', type=float, default=27648.0)
r.add_argument('--no-check', action='store_true')
a = ap.parse_args()
table(a) if a.cmd == 'table' else run(a)
