"""tank_pid.py: a simulated level loop (tank, control valve, level transmitter, PID) for practice.

Standard-library Python 3 only. Nothing runs in real time: an hour of plant time takes well under a second.

The plant (LIC-101 on a small process trainer):
  - a tank of 0.1 m2 cross-section, 0 to 2 m, level transmitter LT-101 calibrated 0-2 m = 4-20 mA, 2 s damping;
  - inflow through control valve LV-101: linear trim, 0-100 % = 0-2.0 L/s, actuator strokes at 5 %/s;
  - the inflow travels 8 s along a pipe before it reaches the tank (dead time);
  - outflow through a hand valve HV-102: q = k * sqrt(level), k = 1.0 L/s per sqrt(m) when "100 %" open.

Commands:
  python3 tank_pid.py bump  [--from 50] [--to 60]          open-loop step in manual; prints gain, dead time, lag
  python3 tank_pid.py steps [--from 70] [--size 1] [--stiction 0]   valve travel test in manual, one step a minute
  python3 tank_pid.py loop  --kc 2 --ti 120 [--td 0]        closed loop: setpoint step, then the outlet opens
                            [--action reverse|direct] [--stiction 0] [--hv 100] [--hv-step 130] [--minutes 30]
Each run also writes a CSV (bump.csv or loop.csv) with one row per second.
"""
import argparse, csv, math

DT = 0.1             # simulation step, s
AREA = 0.1           # tank cross-section, m2
SPAN = 2.0           # transmitter range, m (0-2 m = 0-100 %)
Q_MAX = 2.0          # valve flow at 100 %, L/s
K_OUT = 1.0          # outlet flow coefficient at HV-102 = 100 %, L/s per sqrt(m)
DEAD = 8.0           # pipe transport delay, s
LT_LAG = 2.0         # transmitter damping, s
STROKE = 5.0         # actuator speed, % per s
SAMPLE = 0.5         # controller scan, s


class Plant:
    def __init__(self, level, valve, hv):
        self.level, self.valve, self.hv = level, valve, hv     # m, %, % of the nominal outlet
        self.pv = level / SPAN * 100.0                          # transmitter output, %
        self.pipe = [valve * Q_MAX / 100.0] * int(round(DEAD / DT))
        self.stem = valve                                       # actual valve position, %
        self.stiction = 0.0                                     # % the signal must move before the stem breaks free
        self.moving = False

    def step(self, signal):
        # actuator: follows the signal at STROKE %/s. With stiction the stem sticks; once the signal is more than
        # the stiction band away, it breaks free, slips all the way to the signal and sticks again (stick-slip).
        gap = signal - self.stem
        if self.stiction and not self.moving and abs(gap) > self.stiction:
            self.moving = True
        if self.stiction == 0.0 or self.moving:
            move = max(-STROKE * DT, min(STROKE * DT, gap))
            self.stem = max(0.0, min(100.0, self.stem + move))
            if self.stiction and abs(signal - self.stem) < 1e-6:
                self.moving = False
        q_in_now = self.stem * Q_MAX / 100.0
        self.pipe.append(q_in_now)
        q_in = self.pipe.pop(0)                                  # what reaches the tank DEAD seconds later
        q_out = K_OUT * self.hv / 100.0 * math.sqrt(max(self.level, 0.0))
        self.level = max(0.0, min(SPAN, self.level + (q_in - q_out) / 1000.0 / AREA * DT))
        target = self.level / SPAN * 100.0
        self.pv += (target - self.pv) * DT / LT_LAG
        return self.pv


def steady_level(valve, hv):
    q = valve * Q_MAX / 100.0
    return min(SPAN, (q / (K_OUT * hv / 100.0)) ** 2)


class PID:
    """ISA standard form, error = SP - PV for reverse action. Output 0-100 %, integral held at the limits."""

    def __init__(self, kc, ti, td, action, out):
        self.kc, self.ti, self.td, self.action = kc, ti, td, action
        self.out, self.integral, self.last_pv = out, out, None

    def update(self, sp, pv):
        e = (sp - pv) if self.action == 'reverse' else (pv - sp)
        p = self.kc * e
        d = 0.0
        if self.td and self.last_pv is not None:                 # derivative on PV, so a setpoint step gives no kick
            slope = (pv - self.last_pv) / SAMPLE
            d = -self.kc * self.td * slope if self.action == 'reverse' else self.kc * self.td * slope
        self.last_pv = pv
        trial = self.integral + (self.kc * e * SAMPLE / self.ti if self.ti else 0.0)
        out = trial + p + d
        if 0.0 <= out <= 100.0 or (out > 100.0 and trial < self.integral) or (out < 0.0 and trial > self.integral):
            self.integral = trial                                 # anti-windup: stop integrating into a limit
        self.out = max(0.0, min(100.0, self.integral + p + d))
        return self.out


def bump(a):
    level = steady_level(a.start, 100.0)
    plant = Plant(level, a.start, 100.0)
    rows, t, op = [], 0.0, a.start
    for i in range(int(1800 / DT) + 1):
        t = i * DT
        if t >= 30.0:
            op = a.to
        pv = plant.step(op)
        if i % int(1 / DT) == 0:
            rows.append((round(t), op, round(plant.stem, 2), round(pv, 3), round(plant.level, 4)))
    with open('bump.csv', 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['seconds', 'output_pct', 'valve_pct', 'level_pct', 'level_m'])
        w.writerows(rows)
    pv0, pv1 = rows[0][3], rows[-1][3]
    change = pv1 - pv0
    def first_time(frac):
        return next(r[0] for r in rows if r[0] >= 30 and (r[3] - pv0) >= frac * change) - 30
    t28, t63 = first_time(0.283), first_time(0.632)
    tau = 1.5 * (t63 - t28)
    theta = t63 - tau
    gain = change / (a.to - a.start)
    print(f'output step {a.start:.0f} -> {a.to:.0f} % at 30 s')
    print(f'level {pv0:.1f} % -> {pv1:.1f} % after 30 minutes ({rows[0][4]:.3f} m -> {rows[-1][4]:.3f} m)')
    for r in rows:
        if r[0] in (0, 30, 35, 40, 45, 60, 90, 120, 180, 240, 300, 420, 600, 900, 1200, 1800):
            print(f'  {r[0]:5d} s  output {r[1]:5.1f} %  valve {r[2]:5.1f} %  level {r[3]:6.2f} %')
    print(f'28.3 % of the change at {t28} s, 63.2 % at {t63} s after the step')
    print(f'process gain Kp = {gain:.2f} %/%   time constant tau = {tau:.0f} s   dead time theta = {theta:.0f} s')
    lam = max(tau, 3 * theta)
    print(f'lambda tuning with lambda = {lam:.0f} s: Kc = {tau / (gain * (lam + theta)):.2f}, Ti = {tau:.0f} s')
    print('wrote bump.csv')


def steps(a):
    """Valve travel test in manual: small output steps, one a minute, and where the stem actually is."""
    plant = Plant(steady_level(a.start, 100.0), a.start, 100.0)
    plant.stiction = a.stiction
    out, rows = a.start, []
    for k in range(a.count + 1):
        out = a.start + k * a.size
        for _ in range(int(60 / DT)):
            plant.step(out)
        rows.append((k * 60 + 60, out, round(plant.stem, 2)))
    print(f'manual output steps of {a.size} % every 60 s, valve stiction {a.stiction} %')
    for k, (t, o, s) in enumerate(rows):
        state = 'start' if k == 0 else ('moved' if abs(s - rows[k - 1][2]) > 0.01 else 'stuck')
        print(f'  {t:4d} s  output {o:5.1f} %  valve position {s:5.2f} %  {state}')


def loop(a):
    sp0 = 50.0
    valve0 = K_OUT * a.hv / 100.0 * math.sqrt(sp0 / 100.0 * SPAN) / Q_MAX * 100.0
    plant = Plant(sp0 / 100.0 * SPAN, valve0, a.hv)
    plant.stiction = a.stiction
    pid = PID(a.kc, a.ti, a.td, a.action, valve0)
    rows, sp, op, pv = [], sp0, valve0, plant.pv
    sp_step, load_step, end = 60.0, 60.0 + a.minutes * 60.0 / 2.0, a.minutes * 60.0
    iae = 0.0
    for i in range(int(end / DT) + 1):
        t = i * DT
        sp = 60.0 if t >= sp_step else sp0
        plant.hv = a.hv_step if t >= load_step else a.hv
        if i % int(SAMPLE / DT) == 0:
            op = pid.update(sp, pv)
        pv = plant.step(op)
        iae += abs(sp - pv) * DT
        if i % int(1 / DT) == 0:
            rows.append((round(t), sp, round(op, 2), round(plant.stem, 2), round(pv, 3), plant.hv))
    with open('loop.csv', 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['seconds', 'setpoint_pct', 'output_pct', 'valve_pct', 'level_pct', 'outlet_pct'])
        w.writerows(rows)
    def window(t0, t1):
        return [r for r in rows if t0 <= r[0] < t1]
    first = window(sp_step, load_step)
    peak = max(r[4] for r in first)
    settle = next((r[0] - sp_step for r in first if all(abs(x[4] - 60.0) <= 1.0 for x in first if x[0] >= r[0])), None)
    second = window(load_step, end + 1)
    dip = min(r[4] for r in second)
    tail = window(end - 300, end + 1)
    pv_lo, pv_hi = min(r[4] for r in tail), max(r[4] for r in tail)
    op_lo, op_hi = min(r[2] for r in tail), max(r[2] for r in tail)
    print(f'Kc {a.kc}  Ti {a.ti or "off"} s  Td {a.td or "off"} s  action {a.action}  stiction {a.stiction} %')
    print(f'setpoint 50 -> 60 % at {sp_step:.0f} s: peak {peak:.1f} %, overshoot {max(0.0, peak - 60.0):.1f} %, '
          + (f'within 1 % of setpoint from {settle} s after the step' if settle is not None else 'never settles within 1 %'))
    print(f'outlet HV-102 {a.hv:.0f} -> {a.hv_step:.0f} % at {load_step:.0f} s: level dips to {dip:.1f} %')
    print(f'last 5 minutes: level {pv_lo:.1f} to {pv_hi:.1f} %, controller output {op_lo:.1f} to {op_hi:.1f} %')
    print(f'IAE (area between setpoint and level) {iae / 60.0:.0f} %-minutes')
    print('wrote loop.csv')


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
sub = ap.add_subparsers(dest='cmd', required=True)
b = sub.add_parser('bump')
b.add_argument('--from', dest='start', type=float, default=50.0)
b.add_argument('--to', type=float, default=60.0)
s = sub.add_parser('steps')
s.add_argument('--from', dest='start', type=float, default=70.0)
s.add_argument('--size', type=float, default=1.0)
s.add_argument('--count', type=int, default=6)
s.add_argument('--stiction', type=float, default=0.0)
l = sub.add_parser('loop')
l.add_argument('--kc', type=float, required=True)
l.add_argument('--ti', type=float, default=0.0, help='integral time in seconds; 0 = P only')
l.add_argument('--td', type=float, default=0.0)
l.add_argument('--action', choices=['reverse', 'direct'], default='reverse')
l.add_argument('--stiction', type=float, default=0.0, help='valve dead band in %%; 0 = a healthy valve')
l.add_argument('--hv', type=float, default=100.0)
l.add_argument('--hv-step', type=float, default=130.0)
l.add_argument('--minutes', type=float, default=30.0)
a = ap.parse_args()
{'bump': bump, 'steps': steps, 'loop': loop}[a.cmd](a)
