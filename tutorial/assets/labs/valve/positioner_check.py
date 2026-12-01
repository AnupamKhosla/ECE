"""positioner_check.py: a simulated control valve with a smart positioner, for practising set-up checks (lesson P236).

Standard-library Python 3 only. A minute of valve time takes a fraction of a second.

The valve: air-to-open (fails shut), spring range 20-100 kPa, 140 kPa supply. The positioner takes 4-20 mA, turns
it into a travel setpoint (linear, or equal-percentage 1:50 if --curve eq), compares it with its own travel sensor on
the stem, and drives the actuator pressure with proportional plus integral action and a 0.25 % deadband. Below the
cut-off (default 1 % of signal) it vents the actuator fully for tight shut-off, and above 100 % minus the cut-off it
applies full supply so the valve opens fully. The stem sticks until the spring and air force differ by more than
the static friction, then slides with the smaller sliding friction; the spring's preload holds it on its seat.

  python3 positioner_check.py stroke [--fault F] [--cutoff 1] [--curve linear|eq]
        5-point stroke test, 4-8-12-16-20 mA up and back down, 25 s at each point; travel read on the yoke scale,
        beside what the positioner's own display shows on the way up
  python3 positioner_check.py step [--fault F]
        steps of 1, 2, 5 and 10 % up from 50 %: dead time, T86 (time to 86.5 % of the step) and overshoot

Faults (F):
  none     set up right
  linkage  the travel sensor's arm has slipped on the stem: the positioner reads 4 % more than the stem's travel
  span     a new actuator with 5 % longer stroke, not re-calibrated: the positioner's span is 5 % short
  packing  gland packing over-tightened: static friction 4x and sliding friction 3x normal
  supply   supply pressure 90 kPa instead of 140 kPa
"""
import argparse

DT = 0.01
SPRING_LO, SPRING_HI = 20.0, 100.0
VOL_TAU = 0.6          # s, actuator filling and venting
KP, KI = 3.0, 6.0      # kPa per % and kPa per %-second
DEADBAND = 0.25        # % of travel
FAULTS = ('none', 'linkage', 'span', 'packing', 'supply')


class Valve:
    def __init__(self, fault, cutoff=1.0, curve='linear'):
        self.fault, self.cutoff, self.curve = fault, cutoff, curve
        self.supply = 90.0 if fault == 'supply' else 140.0
        self.fs, self.fk = (1.2, 0.36) if fault == 'packing' else (0.3, 0.12)   # % travel equivalent
        self.x = 0.0                      # stem travel, % (what the yoke scale shows)
        self.p = 0.0                      # actuator pressure, kPa
        self.integ = 0.0

    def sensed(self):
        if self.fault == 'linkage':
            return self.x + 4.0
        if self.fault == 'span':
            return self.x * 1.05
        return self.x

    def target(self, ma):
        s = max(0.0, min(100.0, (ma - 4.0) / 16.0 * 100.0))
        if self.curve == 'eq':
            s = (50.0 ** (s / 100.0) - 1.0) / 49.0 * 100.0
        return s

    def step(self, ma):
        s = (ma - 4.0) / 16.0 * 100.0
        if s < self.cutoff:
            p_cmd = 0.0
            self.integ = 0.0
        elif s > 100.0 - self.cutoff:
            p_cmd = self.supply
            self.integ = self.supply
        else:
            e = self.target(ma) - self.sensed()
            if abs(e) > DEADBAND:
                self.integ += KI * e * DT
            self.integ = max(-20.0, min(self.supply + 20.0, self.integ))
            p_cmd = self.integ + KP * e
        p_cmd = max(0.0, min(self.supply, p_cmd))
        self.p += (p_cmd - self.p) * DT / VOL_TAU
        xf = (self.p - SPRING_LO) / (SPRING_HI - SPRING_LO) * 100.0     # beyond 0-100 % the seat or the stop holds it
        if xf - self.x > self.fs:
            self.x = xf - self.fk
        elif self.x - xf > self.fs:
            self.x = xf + self.fk
        self.x = max(0.0, min(100.0, self.x))


def settle(v, ma, seconds):
    xs, ss = [], []
    n = int(seconds / DT)
    for i in range(n):
        v.step(ma)
        if i >= n - int(5 / DT):
            xs.append(v.x)
            ss.append(v.sensed())
    return sum(xs) / len(xs), min(xs), max(xs), sum(ss) / len(ss)


def stroke(a):
    v = Valve(a.fault, a.cutoff, a.curve)
    settle(v, 4.0, 10)
    points = [4.0, 8.0, 12.0, 16.0, 20.0]
    up, down = {}, {}
    for ma in points:
        up[ma] = settle(v, ma, 25)
    for ma in reversed(points):
        down[ma] = settle(v, ma, 25)
    print(f'stroke test, fault: {a.fault}, curve {a.curve}, cut-off {a.cutoff:g} %, supply {v.supply:g} kPa')
    print('   mA   expected   positioner shows   up (yoke)   down (yoke)   worst error   up-down   hunting')
    worst_err = worst_hys = worst_hunt = 0.0
    for ma in points:
        sig = (ma - 4) / 16 * 100
        exp = 0.0 if sig < a.cutoff else 100.0 if sig > 100 - a.cutoff else Valve('none', a.cutoff, a.curve).target(ma)
        u, d = up[ma], down[ma]
        err = max(u[0] - exp, d[0] - exp, key=abs)
        hys = u[0] - d[0]
        hunt = max(u[2] - u[1], d[2] - d[1])
        worst_err = max(worst_err, abs(err), key=abs)
        worst_hys = max(worst_hys, abs(hys))
        worst_hunt = max(worst_hunt, hunt)
        print(f'  {ma:4.0f}   {exp:7.2f} %   {u[3]:13.2f} %   {u[0]:7.2f} %   {d[0]:9.2f} %   {err:+9.2f} %   {hys:+6.2f} %   '
              f'{hunt:5.2f} %')
    ok = lambda c: 'pass' if c else 'FAIL'
    print(f'worst error {worst_err:.2f} % (limit 1.0): {ok(worst_err <= 1.0)}; '
          f'worst up-down difference {worst_hys:.2f} % (limit 1.0): {ok(worst_hys <= 1.0)}; '
          f'worst hunting {worst_hunt:.2f} % (limit 0.5): {ok(worst_hunt <= 0.5)}')


def step(a):
    print(f'step test from 50 %, fault: {a.fault}')
    print('   step   dead time   T86      overshoot   settles at')
    for size in (1.0, 2.0, 5.0, 10.0):
        v = Valve(a.fault)
        ma0 = 4.0 + 16.0 * 0.50
        settle(v, ma0, 30)
        x0 = v.x
        ma1 = 4.0 + 16.0 * (0.50 + size / 100.0)
        xs = []
        for i in range(int(30 / DT)):
            v.step(ma1)
            xs.append(v.x)
        final = sum(xs[-int(5 / DT):]) / int(5 / DT)
        change = final - x0
        dead = next((i * DT for i, x in enumerate(xs) if x - x0 > 0.1), None)
        t86 = next((i * DT for i, x in enumerate(xs) if x - x0 >= 0.865 * size), None)
        over = max(0.0, (max(xs) - x0 - size) / size * 100.0)
        f = lambda t: f'{t:6.2f} s' if t is not None else '  never '
        print(f'  {size:4.0f} %   {f(dead)}   {f(t86)}   {over:6.0f} %    {change:+.2f} % travel')


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
sub = ap.add_subparsers(dest='cmd', required=True)
s = sub.add_parser('stroke')
s.add_argument('--fault', choices=FAULTS, default='none')
s.add_argument('--cutoff', type=float, default=1.0)
s.add_argument('--curve', choices=['linear', 'eq'], default='linear')
t = sub.add_parser('step')
t.add_argument('--fault', choices=FAULTS, default='none')
a = ap.parse_args()
stroke(a) if a.cmd == 'stroke' else step(a)
