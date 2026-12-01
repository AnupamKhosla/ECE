"""tc_check.py: check a type K thermocouple and a Pt100 on the bench (lesson P232).

Standard-library Python 3 only. Thermocouple voltages use the NIST ITS-90 reference functions for types K and J
(NIST SRD 60, https://its90.nist.gov/downloadFiles/type_k.tab.txt and type_j.tab.txt), inverted numerically, so the
temperatures agree with the NIST tables. The Pt100 uses the IEC 60751 Callendar-Van Dusen equation with
A = 3.9083e-3, B = -5.775e-7 and, below 0 C, C = -4.183e-12.

  python3 tc_check.py expect --hot 0 --cj 23
        What the meter should read across a type K probe (mV) and across a Pt100 (ohms) at a known temperature.
  python3 tc_check.py k --mv -0.9 --cj 23
        Probe temperature from the millivolts across a type K probe and the cold-junction (meter-lead) temperature.
  python3 tc_check.py pt100 --ohms 123.24 [--lead-ohms 0.4]
        Temperature from a Pt100's resistance; --lead-ohms is the total resistance of the two leads (2-wire).
  python3 tc_check.py faults --hot 60 --cj 23 [--box 35] [--lead-ohms 0.4]
        What an instrument with cold-junction compensation would show for the common wiring and set-up faults.
"""
import argparse, math

K_LOW = [0.0, 0.394501280250e-01, 0.236223735980e-04, -0.328589067840e-06, -0.499048287770e-08,
         -0.675090591730e-10, -0.574103274280e-12, -0.310888728940e-14, -0.104516093650e-16,
         -0.198892668780e-19, -0.163226974860e-22]                                   # -270 to 0 C
K_HIGH = [-0.176004136860e-01, 0.389212049750e-01, 0.185587700320e-04, -0.994575928740e-07,
          0.318409457190e-09, -0.560728448890e-12, 0.560750590590e-15, -0.320207200030e-18,
          0.971511471520e-22, -0.121047212750e-25]                                  # 0 to 1372 C
K_EXP = (0.118597600000e+00, -0.118343200000e-03, 0.126968600000e+03)
J_LOW = [0.0, 0.503811878150e-01, 0.304758369300e-04, -0.856810657200e-07, 0.132281952950e-09,
         -0.170529583370e-12, 0.209480906970e-15, -0.125383953360e-18, 0.156317256970e-22]  # -210 to 760 C
A, B, C = 3.9083e-3, -5.775e-7, -4.183e-12


def poly(c, t):
    return sum(ci * t ** i for i, ci in enumerate(c))


def emf_k(t):
    """Type K emf in mV with the reference junction at 0 C (valid -270 to 1372 C)."""
    if t < 0:
        return poly(K_LOW, t)
    a0, a1, a2 = K_EXP
    return poly(K_HIGH, t) + a0 * math.exp(a1 * (t - a2) ** 2)


def emf_j(t):
    """Type J emf in mV, -210 to 760 C."""
    return poly(J_LOW, t)


def invert(f, mv, lo, hi):
    """Temperature whose emf is mv, by bisection on the reference function (to 0.0001 C)."""
    if not f(lo) <= mv <= f(hi):
        return float('nan')
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < mv else (lo, mid)
    return (lo + hi) / 2


def t_k(mv):
    return invert(emf_k, mv, -270.0, 1372.0)


def t_j(mv):
    return invert(emf_j, mv, -210.0, 760.0)


def r_pt100(t):
    return 100.0 * (1 + A * t + B * t * t + (C * (t - 100) * t ** 3 if t < 0 else 0.0))


def t_pt100(r):
    return invert(r_pt100, r, -200.0, 850.0)


def expect(a):
    mv = emf_k(a.hot) - emf_k(a.cj)
    print(f'probe at {a.hot:g} C, meter leads (cold junction) at {a.cj:g} C')
    print(f'  type K: {mv:+.3f} mV across the probe (NIST: {emf_k(a.hot):.3f} mV at {a.hot:g} C, '
          f'{emf_k(a.cj):.3f} mV at {a.cj:g} C)')
    print(f'  Pt100:  {r_pt100(a.hot):.2f} ohm at {a.hot:g} C')
    slope = (emf_k(a.hot + 0.5) - emf_k(a.hot - 0.5)) * 1000
    print(f'  resolution: type K changes {slope:.1f} uV per C here, so 0.1 mV on the meter is {100 / slope:.1f} C '
          f'and 0.01 mV is {10 / slope:.2f} C; a Pt100 changes {r_pt100(a.hot + 0.5) - r_pt100(a.hot - 0.5):.3f} ohm '
          f'per C, so 0.1 ohm is {0.1 / (r_pt100(a.hot + 0.5) - r_pt100(a.hot - 0.5)):.2f} C')


def k(a):
    total = a.mv + emf_k(a.cj)
    print(f'{a.mv:+.3f} mV measured + {emf_k(a.cj):.3f} mV for the cold junction at {a.cj:g} C = {total:.3f} mV '
          f'from 0 C -> {t_k(total):.2f} C')
    print(f'without cold-junction compensation: {t_k(a.mv):.2f} C')


def pt100(a):
    t = t_pt100(a.ohms - a.lead_ohms)
    print(f'{a.ohms:.2f} ohm' + (f' - {a.lead_ohms:.2f} ohm of leads' if a.lead_ohms else '') + f' -> {t:.2f} C')
    if a.lead_ohms:
        print(f'leads not subtracted: {t_pt100(a.ohms):.2f} C')


def faults(a):
    eh, ec, eb = emf_k(a.hot), emf_k(a.cj), emf_k(a.box)
    rows = [
        ('correct wiring and set-up', t_k(eh - ec + ec)),
        ('no cold-junction compensation', t_k(eh - ec)),
        ('leads reversed at the terminals', t_k(-(eh - ec) + ec)),
        (f'copper cable from a box at {a.box:g} C', t_k(eh - eb + ec)),
        ('input set to type J', t_j(eh - ec + emf_j(a.cj))),
        (f'Pt100 on 2 wires, {a.lead_ohms:g} ohm of leads', t_pt100(r_pt100(a.hot) + a.lead_ohms)),
    ]
    print(f'probe at {a.hot:g} C; instrument terminals (cold junction) at {a.cj:g} C')
    for name, t in rows:
        if math.isnan(t):
            print(f'  {name:<40} shows under range (beyond the thermocouple table)')
        else:
            print(f'  {name:<40} shows {t:8.2f} C  ({t - a.hot:+.2f} C)')


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
sub = ap.add_subparsers(dest='cmd', required=True)
e = sub.add_parser('expect'); e.add_argument('--hot', type=float, required=True); e.add_argument('--cj', type=float, default=23)
kk = sub.add_parser('k'); kk.add_argument('--mv', type=float, required=True); kk.add_argument('--cj', type=float, required=True)
p = sub.add_parser('pt100'); p.add_argument('--ohms', type=float, required=True); p.add_argument('--lead-ohms', type=float, default=0.0)
f = sub.add_parser('faults'); f.add_argument('--hot', type=float, default=60); f.add_argument('--cj', type=float, default=23)
f.add_argument('--box', type=float, default=35); f.add_argument('--lead-ohms', type=float, default=0.4)
a = ap.parse_args()
{'expect': expect, 'k': k, 'pt100': pt100, 'faults': faults}[a.cmd](a)
