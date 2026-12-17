"""Checks for Stable Exponents of Market Impact, Pass 5.
Adapted from the independent referee checks of commit 66be13c.
Additional tests cover the path slope, quadratic task law and interval replication.
Run with Python 3 (standard library only), without -O. No input files needed.
The cash-law inequalities below use integers with outward rounding.
The profile and counterexample checks are illustrative floating-point checks.
"""
from math import sqrt, gamma, pi, fsum
from fractions import Fraction as Fr
from itertools import product

def ceildiv(a,b):
    return -((-a)//b)

def flow_interval(lam, n=100001, places=35):
    """Enclose the myopic E[f] at a rational cap lam using odd moments.
    W=1-Z.  Given Z, P(L>Z)=W^2 and (L-Z)/W conditional on L>Z
    again has density 2*(1-l). For Y=min(lam,L/2) this gives
    M_j=E[W^j]=1-(1-E[(1-Y)^j])*M_{j+2}.  Flow=1-M_1.
    """
    assert n%2 == 1 and 0 < lam < Fr(1,2)
    B=10**places
    t=int((1-lam)*B)
    assert Fr(t,B)==1-lam
    h=(1-2*lam)**2
    hB=int(B*h)
    assert Fr(hB,B)==h
    low=[B]; high=[B]
    for j in range(n):
        low.append(low[-1]*t//B)
        high.append(ceildiv(high[-1]*t,B))
    mlo,mhi=B//2,B
    for j in range(n-2,0,-2):
        # E[(1-Y)^j] = int_0^lam (1-x)^j 4(1-2x)dx + h(1-lam)^j
        elo=(8*(B-high[j+2])//(j+2)-ceildiv(4*(B-low[j+1]),j+1)
             +hB*low[j]//B)
        ehi=(ceildiv(8*(B-low[j+2]),j+2)-4*(B-high[j+1])//(j+1)
             +ceildiv(hB*high[j],B))
        assert 0<=elo<=ehi<=B
        mlo,mhi=B-ceildiv((B-elo)*mhi,B), B-(B-ehi)*mlo//B
    return Fr(B-mhi,B),Fr(B-mlo,B)

def marginal(lam):
    u=1-2*lam
    return ((1-u**3)/6+lam*u**3/3)/2

def cash_test():
    lo,hi=Fr("0.08922248253"),Fr("0.08922248254")
    for x in (lo,hi):
        lower,upper=[v-Fr(1,16) for v in flow_interval(x)]
        assert (upper < -Fr("1.55e-12") if x==lo else lower > Fr("2.04e-12"))
        print(f"lambda={float(x):.11f}: flow minus quota in [{float(lower):.12g}, {float(upper):.12g}] (display rounded)")
    # The derivative of marginal on this bracket is (2/3)*(1-2x)^3.
    assert hi<Fr(1,5)
    assert Fr("0.045369907160") < marginal(lo) < marginal(hi) < Fr("0.045369907164")
    assert Fr("0.00411685695") < 2*marginal(lo)**2 < 2*marginal(hi)**2 < Fr("0.00411685705")
    print("A0 is strictly between 0.045369907160 and 0.045369907164.")
    print(f"Leading coefficient of q_beta/beta^2 is approximately {2*float(marginal(lo))**2:.10f}")

def gaussian(z,delta=0.5):
    # Taylor solution of F''+zF'=delta F at modest |z|.
    a=2**((1+delta)/2)*gamma(1+delta/2)/sqrt(pi)
    terms=[z*a]
    for j in range(1,181,2):
        terms.append(terms[-1]*z*z*(delta-j)/((j+1)*(j+2)))
    return fsum(terms)

def profile_test():
    q1,q2,q3=.25,2.,4.
    y1,y2,y3=map(gaussian,(q1,q2,q3))
    d2=(q3/y3-q1/y1)/(y3-y1)
    d1=q1/y1-d2*y1
    mix=2*q2/(d1+sqrt(d1*d1+4*q2*d2))
    chord=(q3/y3-q2/y2)/(y3-y2)-(q2/y2-q1/y1)/(y2-y1)
    assert abs(y2-1.344160558)<1e-9 and abs(mix-1.213595119)<1e-9
    assert d1>0 and d2>0 and y2>mix and chord>0
    print(f"Fig. 6: d1={d1:.9f}, d2={d2:.9f}, Gaussian={y2:.9f}, supply={mix:.9f}, chord={chord:.9f}")
    # Static FIFO with no background, F(l)=(l+l^2)/2.
    def qty(y): return y/2+y*y/4+y**3/3
    x,y,z=map(Fr,('0.01','0.10','0.20'))
    c=(qty(z)/z-qty(y)/y)/(z-y)-(qty(y)/y-qty(x)/x)/(y-x)
    assert c==(z-x)/3>0
    print("Static FIFO chord:",c)
    # Three observations can coincide below 1/3.
    q=[1.,2.,4.]
    def err(s):
        ys=[gaussian(s*i,.25) for i in q]
        t=[i**3 for i in ys]
        v=[a/b for a,b in zip(q,ys)]
        slope=(v[2]-v[0])/(t[2]-t[0])
        return v[1]-v[0]-slope*(t[1]-t[0]),v[0]-slope*t[0],slope
    l,h=.1,.95
    assert err(l)[0]*err(h)[0]<0
    for _ in range(50):
        m=(l+h)/2
        if err(m)[0]*err(l)[0]>0: l=m
        else: h=m
    e,a,b=err(m)
    assert abs(e)<1e-12 and a>0 and b>0
    print(f"delta=1/4, q=1,2,4: s={m:.9f}, coefficients {a:.9f}, {b:.9f}, residual {e:.2g}")

def simultaneous_signs():
    # Normalize u=1, y=1, s=2. A fixed orientation is active only when B=+1.
    outcomes=[(B,Z,B*Z) for B,Z in product((-1,1),repeat=2)]
    assert len({(z1,z2) for B,z1,z2 in outcomes})==4
    for b in [-1,1]:
        assert all(sum(o[i] for o in outcomes if o[0]==b)==0 for i in [1,2])
    gains=[2-2*z1+2*z2 if B==1 else 0 for B,z1,z2 in outcomes]
    assert min(gains)==0 and max(gains)>0
    print("N.1, weak reading, gains in four equiprobable states:", gains)

def quadratic_tasks():
    """Enclose volumes with rational bounds, F(l)=l^2, a=b=1, P(R=0)=1/2.

    The marginal operator at g(p)=p has value beta/6 at zero. Monotone
    iteration and the beta/2 contraction put g(0) between beta/6 and
    beta/(6*(1-beta/2)). Use 1-beta/2 <= g' <= 1. Reset supply is
    A(t)=(t+g(t))^2/2. The remaining CDF contribution is <= A(t)*H(t).
    """
    def volume(p, beta):
        m, r = beta/6, beta/2
        def integrate(a, b):
            return ((a+b*p)**3-a**3)/(6*b)
        top = m/(1-r)
        cap = (2*p+top)**2/2
        assert 2*p+top < 1
        return integrate(m,2-r), integrate(top,2)/(1-cap)
    for k in (16, 24, 32):
        beta = Fr(1, 2**(2*k))
        for s in [Fr(1,4), Fr(1), Fr(3)]:
            p = beta*s
            leading = beta**3*((2*s+Fr(1,6))**3-Fr(1,6)**3)/12
            lo,hi = volume(p,beta)
            assert lo <= leading <= hi and (hi-lo)/leading < 10*beta
        p = Fr(1,2**k)
        lo,hi = volume(p,beta)
        outer = 2*p**3/3
        assert outer <= lo <= hi < outer*(1+p)
    print("6.2: rational bounds for quadratic tasks, inner and outer volumes passed.")


def fifo_replication():
    """H.1 checks. Integrate the constructed H along y=c1 F_delta(z).

    On the smooth part the H values come from the derivative series.
    A trapezoidal sum in y independently estimates the integral. The
    first two line segments are integrated exactly up to rounding.
    """
    def slope(z, d):
        terms = [2**((1+d)/2)*gamma(1+d/2)/sqrt(pi)]
        for j in range(1,83,2):
            terms.append(terms[-1]*z*z*(d-j)/(j*(j+1)))
        return fsum(terms)
    kappa, z0, z1, n = .5, .3, 1.8, 1024
    errors = []
    for d in (.25,1/3,.5,.8):
        c1 = .35/gaussian(z1,d)
        c2 = .8*c1*slope(z1,d)
        u, v = c1*gaussian(z0,d), .35
        A, B = c2*z0/u, c2/(c1*slope(z0,d))
        w = A/2
        knot = u*(B-A)/(B-w)
        assert 0 < knot < u < v < kappa and 0 < w < A < B < .8
        D = (knot*(w+A)+(u-knot)*(A+B))/2
        assert abs(D-c2*z0) < 1e-14
        y, H = u, B
        for i in range(1,n+1):
            z = z0+(z1-z0)*i/n
            yy = c1*gaussian(z,d)
            HH = c2/(c1*slope(z,d))
            assert y < yy and H < HH < 1
            D += (yy-y)*(HH+H)/2
            errors.append(abs(D-c2*z))
            y, H = yy, HH
        # Integral of 1-H over [0,kappa] equals the required quota.
        quota = v-D+(kappa-v)*(1-H)/2
        assert 0 < quota < (1-w)*kappa
    assert max(errors) < 1e-7
    print(f"H.1: 4 FIFO replications, largest absolute volume error {max(errors):.3g}.")


def early_round_and_scales():
    kappa, d, r, prob = Fr(1,2), Fr(1,50), Fr(9,10), Fr(999,1000)
    assert (1-prob*r)*kappa/2 > d
    assert ((1-r**2)**2 + 1-prob**2)*kappa/2 < Fr(1,100)
    # Choose beta=q^(1/4). In crossover units b=B0=K0=1 the root
    # and the log-ratio along the path differ from the partial elasticity.
    from math import log
    q = 2.**-120
    w = q**.25
    price = 2*q/(w+sqrt(w*w+2*q))
    elasticity = q/(price*(w+price))
    assert abs(elasticity-1)<1e-12 and abs(log(price)/log(q)-.75)<1e-12
    print("Early slack and the distinct partial and path slopes passed.")


if __name__=="__main__":
    if not __debug__: raise RuntimeError("Run with assertions enabled.")
    cash_test()
    profile_test()
    simultaneous_signs()
    early_round_and_scales()
    quadratic_tasks()
    fifo_replication()
