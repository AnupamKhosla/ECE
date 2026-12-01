"""tank_cascade.py: the P227 tank with a flow loop added, for practising cascade and feedforward control.

Standard-library Python 3 only. Nothing runs in real time: half an hour of plant time takes about a second.

The plant is P227's tank (0.1 m2, 0-2 m, LT-101 0-2 m = 0-100 % with 2 s damping, 8 s of pipe between the valve and
the tank, outlet HV-102 with q = k * sqrt(level)) plus:
  - a supply pressure upstream of LV-101: flow through the valve = position x 2.0 L/s x supply factor (1.0 = normal);
  - FT-100, a flow transmitter just after the valve, 0-2 L/s = 0-100 %, 1 s damping (it sees the flow before the pipe);
  - FT-102, a flow transmitter on the outlet, same range and damping.
LIC-101 runs every 0.5 s; FIC-100 every 0.2 s, as flow loops usually run faster.

Commands:
  python3 tank_cascade.py bump --loop flow             FIC-100 in manual: valve 50 -> 60 %, how FT-100 answers
  python3 tank_cascade.py bump --loop level            FIC-100 in auto: its setpoint 50 -> 60 %, how the level answers
         [--fc-kc 0.37 --fc-ti 1.2]
  python3 tank_cascade.py run --mode single|cascade|ff [--lc-kc 3.3 --lc-ti 128] [--fc-kc 0.37 --fc-ti 1.2]
         [--ff-gain 1.0] [--supply 0.8] [--hv-step 130] [--minutes 30]
        Level setpoint 50 % throughout. At 60 s the supply pressure falls (flow factor 1.0 -> 0.8); at half time the
        outlet opens (HV-102 100 -> 130 %).
        single  = LIC-101 drives the valve directly (P227)
        cascade = LIC-101's output is FIC-100's setpoint; FIC-100 drives the valve
        ff      = cascade, plus feedforward: FIC-100 setpoint = ff-gain x FT-100's outlet reading + (LIC-101 output - 50)
Each run writes a CSV (bump_flow.csv, bump_level.csv or cascade.csv).
"""
import argparse, csv, math

DT = 0.1
AREA, SPAN, Q_MAX, K_OUT = 0.1, 2.0, 2.0, 1.0
DEAD, LT_LAG, FT_LAG, STROKE = 8.0, 2.0, 1.0, 5.0
LC_SCAN, FC_SCAN = 0.5, 0.2


def clamp(x, lo=0.0, hi=100.0):
    return max(lo, min(hi, x))


class Plant:
    def __init__(self, level, valve, hv, supply=1.0):
        self.level, self.stem, self.hv, self.supply = level, valve, hv, supply
        q = valve * Q_MAX / 100.0 * supply
        self.pipe = [q] * int(round(DEAD / DT))
        self.lt = level / SPAN * 100.0
        self.ft_in = q / Q_MAX * 100.0
        self.ft_out = K_OUT * hv / 100.0 * math.sqrt(level) / Q_MAX * 100.0

    def step(self, signal):
        self.stem = clamp(self.stem + clamp(signal - self.stem, -STROKE * DT, STROKE * DT))
        q_valve = self.stem * Q_MAX / 100.0 * self.supply
        self.pipe.append(q_valve)
        q_in = self.pipe.pop(0)
        q_out = K_OUT * self.hv / 100.0 * math.sqrt(max(self.level, 0.0))
        self.level = clamp(self.level + (q_in - q_out) / 1000.0 / AREA * DT, 0.0, SPAN)
        self.lt += (self.level / SPAN * 100.0 - self.lt) * DT / LT_LAG
        self.ft_in += (q_valve / Q_MAX * 100.0 - self.ft_in) * DT / FT_LAG
        self.ft_out += (q_out / Q_MAX * 100.0 - self.ft_out) * DT / FT_LAG


class PID:
    """PI, ISA form, reverse acting, output 0-100 %, integral held at the limits (as in tank_pid.py)."""

    def __init__(self, kc, ti, out, scan):
        self.kc, self.ti, self.scan = kc, ti, scan
        self.out = self.integral = out

    def update(self, sp, pv):
        e = sp - pv
        trial = self.integral + (self.kc * e * self.scan / self.ti if self.ti else 0.0)
        out = trial + self.kc * e
        if 0.0 <= out <= 100.0 or (out > 100.0 and trial < self.integral) or (out < 0.0 and trial > self.integral):
            self.integral = trial
        self.out = clamp(self.integral + self.kc * e)
        return self.out


def two_point(rows, t_step, col):
    v0, v1 = rows[0][col], rows[-1][col]
    change = v1 - v0
    def first(frac):
        return next(r[0] for r in rows if r[0] >= t_step and (r[col] - v0) >= frac * change) - t_step
    t28, t63 = first(0.283), first(0.632)
    tau = 1.5 * (t63 - t28)
    return change, t28, t63, tau, t63 - tau


def bump(a):
    plant = Plant(1.0, 50.0, 100.0)
    rows = []
    if a.loop == 'flow':
        end, t_step = 40.0, 5.0
        for i in range(int(end / DT) + 1):
            t = i * DT
            plant.step(60.0 if t >= t_step else 50.0)
            rows.append((round(t, 1), 60.0 if t >= t_step else 50.0, round(plant.stem, 2), round(plant.ft_in, 3)))
        name, head = 'bump_flow.csv', ['seconds', 'valve_signal_pct', 'valve_pct', 'flow_pct']
        change, t28, t63, tau, theta = two_point(rows, t_step, 3)
        print('FIC-100 in manual: valve signal 50 -> 60 % at 5 s')
        for r in rows:
            if r[0] in (5.0, 5.5, 6.0, 7.0, 8.0, 9.0, 10.0, 12.0, 15.0, 20.0, 40.0):
                print(f'  {r[0]:5.1f} s  valve {r[2]:5.1f} %  FT-100 {r[3]:6.2f} %')
    else:
        end, t_step = 1800.0, 30.0
        fic = PID(a.fc_kc, a.fc_ti, 50.0, FC_SCAN)
        valve = 50.0
        for i in range(int(end / DT) + 1):
            t = i * DT
            sp = 60.0 if t >= t_step else 50.0
            if i % int(round(FC_SCAN / DT)) == 0:
                valve = fic.update(sp, plant.ft_in)
            plant.step(valve)
            if i % int(1 / DT) == 0:
                rows.append((round(t), sp, round(plant.ft_in, 2), round(plant.lt, 3)))
        name, head = 'bump_level.csv', ['seconds', 'flow_sp_pct', 'flow_pct', 'level_pct']
        change, t28, t63, tau, theta = two_point(rows, t_step, 3)
        print(f'FIC-100 in auto (Kc {a.fc_kc}, Ti {a.fc_ti} s): its setpoint 50 -> 60 % at 30 s, LIC-101 in manual')
        for r in rows:
            if r[0] in (30, 40, 60, 120, 240, 600, 1800):
                print(f'  {r[0]:5d} s  flow {r[2]:6.2f} %  level {r[3]:6.2f} %')
    with open(name, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(head)
        w.writerows(rows)
    gain = change / 10.0
    print(f'28.3 % of the change at {t28:g} s, 63.2 % at {t63:g} s after the step')
    print(f'gain Kp = {gain:.2f} %/%   time constant tau = {tau:.1f} s   dead time theta = {theta:.1f} s')
    lam = max(tau, 3 * theta)
    print(f'cautious lambda tuning, lambda = {lam:.1f} s: Kc = {tau / (gain * (lam + theta)):.2f}, Ti = {tau:.1f} s')
    lam = 3 * theta
    print(f'SIMC, lambda = 3 x theta = {lam:.1f} s: Kc = {tau / (gain * (lam + theta)):.2f}, '
          f'Ti = {min(tau, 4 * (lam + theta)):.1f} s')
    print(f'wrote {name}')


def run(a):
    plant = Plant(1.0, 50.0, 100.0)
    lic = PID(a.lc_kc, a.lc_ti, 50.0, LC_SCAN)
    fic = PID(a.fc_kc, a.fc_ti, 50.0, FC_SCAN)
    end, t_supply = a.minutes * 60.0, 60.0
    t_load = end / 2.0
    valve, fsp, rows = 50.0, 50.0, []
    if a.mode == 'ff':      # start balanced: LIC-101's output set so the flow setpoint equals the flow in (bumpless)
        lic.out = lic.integral = clamp(100.0 - a.ff_gain * plant.ft_out)
    for i in range(int(end / DT) + 1):
        t = i * DT
        plant.supply = a.supply if t >= t_supply else 1.0
        plant.hv = a.hv_step if t >= t_load else 100.0
        if i % int(round(LC_SCAN / DT)) == 0:
            lic.update(50.0, plant.lt)
        if a.mode == 'single':
            valve = lic.out
        elif i % int(round(FC_SCAN / DT)) == 0:
            fsp = lic.out if a.mode == 'cascade' else clamp(a.ff_gain * plant.ft_out + lic.out - 50.0)
            valve = fic.update(fsp, plant.ft_in)
        plant.step(valve)
        if i % int(1 / DT) == 0:
            rows.append((round(t), round(lic.out, 2), round(fsp, 2) if a.mode != 'single' else '', round(valve, 2),
                         round(plant.ft_in, 2), round(plant.ft_out, 2), round(plant.lt, 3)))
    with open('cascade.csv', 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['seconds', 'lic_out_pct', 'flow_sp_pct', 'valve_pct', 'inflow_pct', 'outflow_pct', 'level_pct'])
        w.writerows(rows)

    def report(t0, t1, what):
        win = [r for r in rows if t0 <= r[0] < t1]
        worst = max(win, key=lambda r: abs(r[6] - 50.0))
        settle = next((r[0] - t0 for r in win if all(abs(x[6] - 50.0) <= 0.5 for x in win if x[0] >= r[0])), None)
        iae = sum(abs(r[6] - 50.0) for r in win) / 60.0
        back = ('stays within 0.5 %' if settle == 0 else f'back within 0.5 % after {settle:.0f} s' if settle is not None
                else 'not back within 0.5 %')
        print(f'{what}: level {worst[6]:.2f} % at worst ({worst[6] - 50.0:+.2f}), ' + back
              + f', IAE {iae:.1f} %-minutes')
        return win

    desc = {'single': f'single loop: LIC-101 Kc {a.lc_kc}, Ti {a.lc_ti} s drives the valve',
            'cascade': f'cascade: LIC-101 Kc {a.lc_kc}, Ti {a.lc_ti} s sets FIC-100 Kc {a.fc_kc}, Ti {a.fc_ti} s',
            'ff': f'cascade + feedforward (gain {a.ff_gain}): LIC-101 Kc {a.lc_kc}, Ti {a.lc_ti} s, FIC-100 Kc {a.fc_kc}, Ti {a.fc_ti} s'}
    print(desc[a.mode])
    report(t_supply, t_load, f'supply falls to {a.supply:g} at {t_supply:.0f} s')
    tail = report(t_load, end + 1, f'outlet opens to {a.hv_step:.0f} % at {t_load:.0f} s')
    last = [r for r in tail if r[0] >= end - 300]
    print(f'last 5 minutes: level {min(r[6] for r in last):.2f} to {max(r[6] for r in last):.2f} %, '
          f'valve {min(r[3] for r in last):.1f} to {max(r[3] for r in last):.1f} %, '
          f'LIC-101 output {min(r[1] for r in last):.1f} to {max(r[1] for r in last):.1f} %')
    print('wrote cascade.csv')


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
sub = ap.add_subparsers(dest='cmd', required=True)
b = sub.add_parser('bump')
b.add_argument('--loop', choices=['flow', 'level'], required=True)
b.add_argument('--fc-kc', type=float, default=0.37)
b.add_argument('--fc-ti', type=float, default=1.2)
r = sub.add_parser('run')
r.add_argument('--mode', choices=['single', 'cascade', 'ff'], required=True)
r.add_argument('--lc-kc', type=float, default=3.3)
r.add_argument('--lc-ti', type=float, default=128.0)
r.add_argument('--fc-kc', type=float, default=0.37)
r.add_argument('--fc-ti', type=float, default=1.2)
r.add_argument('--ff-gain', type=float, default=1.0)
r.add_argument('--supply', type=float, default=0.8)
r.add_argument('--hv-step', type=float, default=130.0)
r.add_argument('--minutes', type=float, default=30.0)
a = ap.parse_args()
bump(a) if a.cmd == 'bump' else run(a)
