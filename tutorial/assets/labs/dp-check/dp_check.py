"""dp_check.py: check a differential-pressure (DP) flow loop and a closed-tank DP level loop, and see what common
faults do to the reading. Standard-library Python 3 only.

  python3 dp_check.py flow  [--dp-max 25] [--q-max 40]
        An orifice-plate flow loop: DP transmitter 0-dp_max kPa = 4-20 mA, flow 0-q_max m3/h. Prints the reading
        at six true flows for the correct set-up (square root taken once, in the PLC) and three faults.

  python3 dp_check.py level [--span 2.0] [--sg 0.9] [--below 0.5] [--top 2.5] [--leg-sg 1.0]
                            [--leg-loss 0.2] [--true-sg 1.0]
        A closed tank, DP transmitter mounted `below` m under the lower tapping, upper tapping `top` m above the
        lower one, wet reference leg on the low side. Prints LRV and URV, the mA at five levels, and what a partly
        drained wet leg and a change of liquid density do to the reading.

g = 9.81 m/s2 and water = 1000 kg/m3, so 1 m of water = 9.81 kPa.
"""
import argparse, math

G = 9.81  # kPa per metre of water (SG 1.0)


def ma(frac):
    return 4.0 + 16.0 * frac


def flow(a):
    print(f'DP transmitter 0-{a.dp_max:g} kPa = 4-20 mA (linear in DP); flow range 0-{a.q_max:g} m3/h')
    print('flow = q_max x sqrt(DP / dp_max): the square root must be taken exactly once\n')
    head = f'{"true flow":>10} {"DP kPa":>7} {"mA":>6} | {"root once":>9} {"root twice":>10} {"no root":>8} {"equaliser open":>14}'
    print(head)
    print('-' * len(head))
    for pct in (0, 10, 25, 50, 75, 100):
        q = a.q_max * pct / 100.0
        dp_frac = (pct / 100.0) ** 2
        once = a.q_max * math.sqrt(dp_frac)
        twice = a.q_max * math.sqrt(math.sqrt(dp_frac))
        none = a.q_max * dp_frac
        print(f'{q:7.1f} m3/h {dp_frac * a.dp_max:7.2f} {ma(dp_frac):6.2f} | {once:9.1f} {twice:10.1f} {none:8.1f} {0.0:14.1f}')
    print('\nroot once      = correct: transmitter linear, PLC takes the square root (or the other way round, not both)')
    print('root twice     = transmitter set to square-root output AND the PLC takes the root again: reads high')
    print('no root        = nobody takes the root: reads low except at 0 and 100 %')
    print('equaliser open = the manifold\'s equalising valve left open: both sides see the same pressure, DP = 0')


def level(a):
    rho, leg = a.sg, a.leg_sg
    leg_h = a.top + a.below                          # wet leg runs from the upper tapping down to the transmitter

    def dp(h, sg=rho, leg_height=leg_h):
        return G * (sg * (h + a.below) - leg * leg_height)

    lrv, urv = dp(0.0), dp(a.span)
    print(f'closed tank: liquid SG {rho}, range 0-{a.span:g} m above the lower tapping')
    print(f'transmitter {a.below:g} m below the lower tapping; upper tapping {a.top:g} m above it')
    print(f'wet leg: {leg_h:g} m of fill liquid, SG {leg}, on the low-pressure side\n')
    print(f'DP = 9.81 x ({rho} x (level + {a.below:g}) - {leg} x {leg_h:g})  kPa')
    print(f'LRV (level 0) = {lrv:.2f} kPa    URV (level {a.span:g} m) = {urv:.2f} kPa    span = {urv - lrv:.2f} kPa\n')
    for h in (0.0, 0.25 * a.span, 0.5 * a.span, 0.75 * a.span, a.span):
        d = dp(h)
        print(f'  level {h:4.2f} m  DP {d:7.2f} kPa  {ma((d - lrv) / (urv - lrv)):6.2f} mA')

    def shown(d):
        return (d - lrv) / (urv - lrv) * a.span

    true_h = 0.5 * a.span
    d_drain = dp(true_h, leg_height=leg_h - a.leg_loss)
    print(f'\nfault: wet leg {a.leg_loss:g} m short of fill, true level {true_h:g} m:'
          f' DP {d_drain:.2f} kPa, shows {shown(d_drain):.3f} m ({(shown(d_drain) - true_h) / a.span * 100:+.1f} % of span)')
    d_sg = dp(true_h, sg=a.true_sg)
    print(f'fault: liquid is now SG {a.true_sg} (calibrated for {rho}), true level {true_h:g} m:'
          f' DP {d_sg:.2f} kPa, shows {shown(d_sg):.3f} m ({(shown(d_sg) - true_h) / a.span * 100:+.1f} % of span)')
    d_full = dp(a.span, sg=a.true_sg)
    print(f'       and at a true {a.span:g} m it shows {shown(d_full):.3f} m'
          f' ({(shown(d_full) - a.span) / a.span * 100:+.1f} % of span)')


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
sub = ap.add_subparsers(dest='cmd', required=True)
f = sub.add_parser('flow')
f.add_argument('--dp-max', type=float, default=25.0)
f.add_argument('--q-max', type=float, default=40.0)
l = sub.add_parser('level')
l.add_argument('--span', type=float, default=2.0)
l.add_argument('--sg', type=float, default=0.9)
l.add_argument('--below', type=float, default=0.5)
l.add_argument('--top', type=float, default=2.5)
l.add_argument('--leg-sg', type=float, default=1.0)
l.add_argument('--leg-loss', type=float, default=0.2)
l.add_argument('--true-sg', type=float, default=1.0)
a = ap.parse_args()
flow(a) if a.cmd == 'flow' else level(a)
