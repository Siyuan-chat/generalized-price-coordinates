"""Checks for GPC V Pass 4. Run with Python and SymPy, assertions enabled.

These checks cover algebra and specific boundary examples. The sign arguments,
existence, probability limits and quantifiers are proved in the paper.
"""
from fractions import Fraction as Q
from math import exp, log1p, sqrt
from pathlib import Path
import re
import sympy as sp


def curvature():
    # Work in log z. w=z^2 and a=z F'/F, from the Gaussian ODE.
    a, d, w = sp.symbols("a d w", positive=True)
    nu = 1/d - 1
    da = a*(1-a)+w*(d-a)

    def dot(expr):
        return sp.diff(expr, a)*da + sp.diff(expr, w)*2*w

    # t=y^nu and U=z/y. Calculate t^2 U''/U via its log derivative.
    slope = (1-a)/(nu*a)
    curvature_ratio = slope**2 - slope + dot(slope)/(nu*a)
    h = w*(a-d)-a**2*(1-a)/d
    assert sp.factor(nu**2*a**3*curvature_ratio-h) == 0
    w_star, = sp.solve(h, w)
    at_zero = sp.factor(dot(h).subs(w, w_star))
    assert sp.factor(at_zero - a**3*(1-a)*(1+3*d-2*a)/d**2) == 0
    # Generate the Taylor coefficients from the differential equation.
    # F(z)/F'(0)=z * f(w), f(0)=1.
    f = 1
    coeff = sp.Integer(1)
    for m in (1, 3, 5):
        coeff *= (d-m)/((m+1)*(m+2))
        f += coeff*w**((m+1)//2)
    elast = 1 + 2*w*sp.diff(f,w)/f
    leading = sp.series(h.subs(a,elast), w, 0, 2).removeO().coeff(w,1)
    assert sp.factor(leading-(1-d)*(1-1/(3*d))) == 0
    boundary = sp.series(h.subs(a,elast).subs(d,sp.Rational(1,3)),w,0,3).removeO()
    assert boundary == 8*w**2/45
    print("M.1: both rational identities exact. H at delta=1/3 starts with 8 z^4/45.")


def unresolved_book():
    # Full restoration, uniform L, b=1, kappa=1/2, d=1/8. For x<d the
    # event X_i<=x is exactly L_i<=2x under protected pro rata.
    # r=N^2, k=2N and chi=N^(-4), so L_{r,k}>=3/4 by Chebyshev.
    # The probability below is BEFORE the common eligibility test.
    # Its complement due to ineligibility is exponentially small.
    probs = []
    for n in (2**12, 2**16, 2**20, 2**24):
        sigma = n**(-3)
        assert 2*n/sqrt(n*n)==2 and n*n*sigma == 1/n
        assert (n*n+3*n)*n**(-4) <= 2**(-12)
        # If X_min > h, then J/sqrt(sigma) > 10 from the spread alone.
        h = (40/3)*sqrt(sigma)
        assert 0 < h < 1/8
        probs.append(exp(n*log1p(-2*h)))
    assert all(x<y for x,y in zip(probs, probs[1:])) and probs[-1]>.99
    print("8.2: probabilities of the minimum-gap event at 2^12,...,2^24:",
          ", ".join(f"{v:.6f}" for v in probs))


def serial():
    # Exact sign test for square-root response, epsilon=1, K=1.
    # Compare sqrt(2-alpha) to (1+sqrt(3))/2 by squaring twice.
    for alpha, wins in [(Q(1,16),True), (Q(1),False)]:
        assert (1-alpha>0 and 4*(1-alpha)**2>3) == wins
    print("7.1: selling 1/16 of the customer size wins in mean after two buys. A whole lot loses.")


def common_duration():
    # Concrete admissible two-regime sequence in Section 8.3.
    for t in (Q(1,2**14), Q(1,2**13)):
        for n in (2**60,2**64,2**68):
            m = int(n*t)
            for k in (1,int(n**.75)):
                r = m-k
                assert r>0 and Q(r+k,n) <= Q(1,2**12)
                assert n*max(k,sqrt(r)) > 100
                assert (k/sqrt(r)<.01) == (k==1)
    print("8.3: one common daily grid realizes both size regimes.")


def table():
    # Compare the printed digits to archived grid calculations, independently
    # of the manuscript labels. Archived output has already been rounded once.
    here = Path(__file__).resolve().parent
    rows = []
    for line in (here/'research'/'checks-gh.txt').read_text().splitlines():
        if re.match(r'^\s*0\.\d\d\s+',line):
            rows.append([float(v) for v in line.split()])
    source = (here/'GPC_V_Price_Impact.tex').read_text()
    body = source.split(r'$|w_{32768}-w_{8192}|$')[1].split(r'\bottomrule')[0]
    data = []
    for line in body.splitlines():
        if '&' not in line:
            continue
        cells = [s.strip().strip('$') for s in line.strip().rstrip('\\').split('&')]
        cells[-1] = re.sub(r'\\cdot10\^\{(-\d+)\}',r'e\1',cells[-1])
        data.append([float(s) for s in cells])
    assert len(rows)==len(data)==8
    for src, out in zip(rows,data):
        assert src[0]==out[0] and max(abs(x-y) for x,y in zip(src[1:4],out[1:4]))<=5.01e-6
        assert abs(src[5]-out[4]) <= (0 if src[5]==0 else out[4]*.025)
    print("Table 5: eight rows match the archived multiplier, threshold, zero mass and grid changes.")


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Please run with assertions enabled.')
    curvature()
    unresolved_book()
    serial()
    common_duration()
    table()
