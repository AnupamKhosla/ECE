"""ratio_split.py: ratio control and split-range control on two small simulated plants (lesson P234).

Standard-library Python 3 only. Nothing runs in real time: a 45-minute batch takes about a second.

RATIO: a blend. Stream A (the "wild" flow, set by the process upstream) is measured by FT-201, 0-40 m3/h. Stream B
is dosed in at a ratio R = B / A (default 0.25) by flow loop FIC-202: FT-202 is 0-12 m3/h, valve FV-202 passes
0-10 m3/h, strokes at 5 %/s, and both transmitters have 1 s damping. The ratio station FY-202 turns FT-201's reading
into FIC-202's setpoint. A runs at 20 m3/h, steps to 30 at 60 s, ramps to 38 from 180 to 240 s and drops to 25 at 360 s.

  python3 ratio_split.py ratio [--ratio 0.25] [--station eng|percent] [--wild dp] [--b-max 10] [--kc 0.4 --ti 1.5]
        --station eng      setpoint in % of FT-202 = R x A (m3/h) / 12 x 100   (spans taken into account)
        --station percent  setpoint in % of FT-202 = R x FT-201's reading in % (the common scaling mistake)
        --wild dp          FT-201 is a DP meter whose square root is not extracted anywhere (its % is DP, not flow)
        --b-max            FV-202's capacity in m3/h (lower it to see the valve run out of capacity)

SPLIT: a 100 L jacketed vessel held at 50 C by TIC-301. One controller output drives two valves: cooling water
TV-301B (open at 0 %, shut at the split point) and hot water TV-301A (shut at the split point, open at 100 %).
Hot water at 85 C gives 0.5 kW/K x (85 - T) at full opening, cooling water at 15 C gives 0.86 kW/K x (T - 15); the
vessel loses 0.05 kW/K to a 20 C room. Heat reaches the vessel through 10 s of pipe and a 20 s jacket lag; TT-301
(0-100 C) has 5 s damping; the valves stroke at 5 %/s. A reaction gives off 12 kW from 300 s to 1500 s.

  python3 ratio_split.py split [--split 50] [--gap 0] [--kc 17 --ti 280] [--minutes 45]
        --split   controller output (%) where one valve finishes closing and the other starts to open
        --gap     % of output with neither valve open (negative = overlap: both open together)
Each run writes ratio.csv or split.csv.
"""
import argparse, csv

DT = 0.1


def clamp(x, lo=0.0, hi=100.0):
    return max(lo, min(hi, x))


class PI:
    """PI, ISA form, output 0-100 %, integral held at the limits. Reverse acting: output rises when PV < SP."""

    def __init__(self, kc, ti, out, scan):
        self.kc, self.ti, self.scan = kc, ti, scan
        self.out = self.integral = out

    def update(self, sp, pv):
        e = sp - pv
        trial = self.integral + self.kc * e * self.scan / self.ti
        out = trial + self.kc * e
        if 0.0 <= out <= 100.0 or (out > 100.0 and trial < self.integral) or (out < 0.0 and trial > self.integral):
            self.integral = trial
        self.out = clamp(self.integral + self.kc * e)
        return self.out


def stroke(pos, target, rate=5.0):
    return clamp(pos + clamp(target - pos, -rate * DT, rate * DT))


# ---------------------------------------------------------------- ratio
SPAN_A, SPAN_B = 40.0, 12.0


def wild(t):
    if t < 60:
        return 20.0
    if t < 180:
        return 30.0
    if t < 240:
        return 30.0 + 8.0 * (t - 180) / 60.0
    if t < 360:
        return 38.0
    return 25.0


def ratio(a):
    end, scan = 480.0, 0.2
    A0 = wild(0)
    ft_a = A0 / SPAN_A * 100.0
    sig_a = (ft_a / 100.0) ** 2 * 100.0 if a.wild == 'dp' else ft_a

    def setpoint(sig):
        if a.station == 'percent':
            return clamp(a.ratio * sig)
        return clamp(a.ratio * (sig / 100.0 * SPAN_A) / SPAN_B * 100.0)

    sp = setpoint(sig_a)
    valve = clamp(sp / 100.0 * SPAN_B / a.b_max * 100.0)
    B = valve / 100.0 * a.b_max
    ft_b = B / SPAN_B * 100.0
    fic = PI(a.kc, a.ti, valve, scan)
    rows, vol_a, vol_b, off_vol, off_time = [], 0.0, 0.0, 0.0, 0.0
    for i in range(int(end / DT) + 1):
        t = i * DT
        A = wild(t)
        ft_a += (A / SPAN_A * 100.0 - ft_a) * DT / 1.0
        sig_a = (ft_a / 100.0) ** 2 * 100.0 if a.wild == 'dp' else ft_a
        if i % int(round(scan / DT)) == 0:
            sp = setpoint(sig_a)
            out = fic.update(sp, ft_b)
        valve = stroke(valve, out)
        B = valve / 100.0 * a.b_max
        ft_b += (B / SPAN_B * 100.0 - ft_b) * DT / 1.0
        vol_a += A * DT / 3600.0
        vol_b += B * DT / 3600.0
        off_vol += abs(B - a.ratio * A) * DT / 3600.0
        if abs(B / A - a.ratio) > 0.02 * a.ratio:
            off_time += DT
        if i % int(1 / DT) == 0:
            rows.append((round(t), round(A, 2), round(sig_a, 2), round(sp, 2), round(sp / 100.0 * SPAN_B, 3),
                         round(valve, 2), round(B, 3), round(B / A, 4)))
    with open('ratio.csv', 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['seconds', 'A_m3h', 'FT201_signal_pct', 'FIC202_sp_pct', 'FIC202_sp_m3h', 'FV202_pct', 'B_m3h',
                    'ratio'])
        w.writerows(rows)
    print(f'ratio {a.ratio:g}, station {a.station}, FT-201 ' + ('DP, no square root' if a.wild == 'dp' else 'linear')
          + f', FV-202 capacity {a.b_max:g} m3/h, FIC-202 Kc {a.kc:g} Ti {a.ti:g} s')
    for r in rows:
        if r[0] in (50, 60, 62, 65, 70, 90, 239, 300, 359, 362, 365, 370, 400):
            print(f'  {r[0]:4d} s  A {r[1]:6.2f}  FT-201 {r[2]:6.2f} %  SP {r[3]:6.2f} % = {r[4]:6.3f} m3/h  '
                  f'FV-202 {r[5]:6.2f} %  B {r[6]:6.3f}  B/A {r[7]:.4f}')
    print(f'over {end:.0f} s: A {vol_a * 1000:.0f} L, B {vol_b * 1000:.0f} L, blend ratio {vol_b / vol_a:.4f}; '
          f'B off the ratio by {off_vol * 1000:.1f} L in all; more than 2 % off for {off_time:.1f} s')
    print('wrote ratio.csv')


# ---------------------------------------------------------------- split range
C_VESSEL, UA_LOSS, T_ROOM = 418.0, 0.05, 20.0
UA_HOT, T_HOT, UA_COLD, T_COLD = 0.5, 85.0, 0.86, 15.0
DEAD, JACKET, TT_LAG, Q_RX = 10.0, 20.0, 5.0, 12.0


def split_valves(u, s, g):
    lo, hi = s - g / 2.0, s + g / 2.0
    cool = clamp((lo - u) / lo * 100.0) if lo > 0 else 0.0
    heat = clamp((u - hi) / (100.0 - hi) * 100.0) if hi < 100 else 0.0
    return cool, heat


def split(a):
    end, scan, sp = a.minutes * 60.0, 0.5, 50.0
    T = 50.0
    # start steady: the heating that balances the room loss, and the output that gives it
    heat0 = UA_LOSS * (T - T_ROOM) / (UA_HOT * (T_HOT - T)) * 100.0
    u0 = (a.split + a.gap / 2.0) + heat0 / 100.0 * (100.0 - a.split - a.gap / 2.0)
    if a.gap < 0:      # with an overlap the cooling valve is still open at u0: find the balancing output instead
        lo_u, hi_u = 0.0, 100.0
        for _ in range(60):
            m = (lo_u + hi_u) / 2
            c, h = split_valves(m, a.split, a.gap)
            q = h / 100 * UA_HOT * (T_HOT - T) - c / 100 * UA_COLD * (T - T_COLD) - UA_LOSS * (T - T_ROOM)
            lo_u, hi_u = (m, hi_u) if q < 0 else (lo_u, m)
        u0 = (lo_u + hi_u) / 2
    cool, heat = split_valves(u0, a.split, a.gap)
    q0 = heat / 100 * UA_HOT * (T_HOT - T) - cool / 100 * UA_COLD * (T - T_COLD)
    pipe = [(heat, cool)] * int(round(DEAD / DT))
    q_jacket, tt = q0, T
    tic = PI(a.kc, a.ti, u0, scan)
    u = u0
    rows, fought, heat_kwh, cool_kwh, iae, reversals = [], 0.0, 0.0, 0.0, 0.0, 0
    last_dir, last_u = 0, u0
    for i in range(int(end / DT) + 1):
        t = i * DT
        if i % int(round(scan / DT)) == 0:
            u = tic.update(sp, tt)
            d = (u > last_u + 0.05) - (u < last_u - 0.05)
            if d and last_dir and d != last_dir:
                reversals += 1
            if d:
                last_dir, last_u = d, u
        c_t, h_t = split_valves(u, a.split, a.gap)
        cool, heat = stroke(cool, c_t), stroke(heat, h_t)
        pipe.append((heat, cool))
        h_in, c_in = pipe.pop(0)
        qh = h_in / 100 * UA_HOT * (T_HOT - T)
        qc = c_in / 100 * UA_COLD * (T - T_COLD)
        q_jacket += (qh - qc - q_jacket) * DT / JACKET
        q_rx = Q_RX if 300.0 <= t < 1500.0 else 0.0
        T += (q_jacket + q_rx - UA_LOSS * (T - T_ROOM)) / C_VESSEL * DT
        tt += (T - tt) * DT / TT_LAG
        fought += min(qh, qc) * DT / 3600.0
        heat_kwh += qh * DT / 3600.0
        cool_kwh += qc * DT / 3600.0
        iae += abs(tt - sp) * DT / 60.0
        if i % int(1 / DT) == 0:
            rows.append((round(t), round(tt, 3), round(u, 2), round(heat, 2), round(cool, 2), round(qh, 2),
                         round(qc, 2), q_rx))
    with open('split.csv', 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['seconds', 'TT301_C', 'TIC301_out_pct', 'TV301A_hot_pct', 'TV301B_cool_pct', 'heat_kW',
                    'cool_kW', 'reaction_kW'])
        w.writerows(rows)
    lo, hi = a.split - a.gap / 2.0, a.split + a.gap / 2.0
    zone = (f'gap: neither valve open from {lo:g} to {hi:g} %' if a.gap > 0 else
            f'overlap: both valves open from {hi:g} to {lo:g} %' if a.gap < 0 else 'no gap, no overlap')
    print(f'split at {a.split:g} %, {zone}; TIC-301 Kc {a.kc:g} Ti {a.ti:g} s; start output {u0:.1f} %')

    def window(t0, t1, what):
        win = [r for r in rows if t0 <= r[0] < t1]
        worst = max(win, key=lambda r: abs(r[1] - sp))
        settle = next((r[0] - t0 for r in win if all(abs(x[1] - sp) <= 0.5 for x in win if x[0] >= r[0])), None)
        back = f'back within 0.5 C after {settle:.0f} s' if settle is not None else 'not back within 0.5 C'
        side = 1 if worst[1] > sp else -1
        over = max([0.0] + [-side * (r[1] - sp) for r in win if r[0] > worst[0]])
        crossings, state = 0, side
        for r in win:
            if (r[1] - sp) * state < -0.05:
                crossings, state = crossings + 1, -state
        tail = [r for r in win if r[0] >= t1 - 300]
        print(f'  {what}: worst {worst[1]:.2f} C ({worst[1] - sp:+.2f}) at {worst[0]} s, {back}; overshoots the '
              f'other way by {over:.2f} C, crosses the setpoint {crossings} times; last 5 min '
              f'{min(r[1] for r in tail):.2f} to {max(r[1] for r in tail):.2f} C, output '
              f'{min(r[2] for r in tail):.1f} to {max(r[2] for r in tail):.1f} %')

    window(300, 1500, 'reaction starts at 300 s (needs cooling)')
    window(1500, end + 1, 'reaction stops at 1500 s (needs heating)')
    print(f'  heating {heat_kwh:.2f} kWh, cooling {cool_kwh:.2f} kWh, heating and cooling at once {fought:.2f} kWh; '
          f'output reversed direction {reversals} times; IAE {iae:.1f} C-minutes')
    print('wrote split.csv')


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
sub = ap.add_subparsers(dest='cmd', required=True)
r = sub.add_parser('ratio')
r.add_argument('--ratio', type=float, default=0.25)
r.add_argument('--station', choices=['eng', 'percent'], default='eng')
r.add_argument('--wild', choices=['linear', 'dp'], default='linear')
r.add_argument('--b-max', type=float, default=10.0)
r.add_argument('--kc', type=float, default=0.4)
r.add_argument('--ti', type=float, default=1.5)
s = sub.add_parser('split')
s.add_argument('--split', type=float, default=50.0)
s.add_argument('--gap', type=float, default=0.0)
s.add_argument('--kc', type=float, default=17.0)
s.add_argument('--ti', type=float, default=280.0)
s.add_argument('--minutes', type=float, default=45.0)
a = ap.parse_args()
ratio(a) if a.cmd == 'ratio' else split(a)
