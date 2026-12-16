"""Synthetic arithmetic checks for Sections 7 and 8. Run with assertions enabled.

Uses only Python, NumPy and SciPy. No external market observations.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, exp, gamma, pi, sqrt
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import hyp1f1


def clocks():
    # Compare the backward interval construction to actual finite calls
    # with positive own impact. Terminal quotes are for infinitesimal orders.
    mid, half, slope = Q(10), Q(1, 4), Q(2)
    size = Q(1, 100)
    for drift, valid in [(Q(1, 4), True), (Q(1, 2), True), (Q(3, 4), False)]:
        tomorrow = (mid + drift - 1, mid + drift + 1)
        lo = max(mid-half, sum(tomorrow)/2-half)
        hi = min(mid+half, sum(tomorrow)/2+half)
        assert (lo <= hi) == valid
        gains = [size*(p-half-slope*size-(mid+half+slope*size)) for p in tomorrow]
        assert (sum(gains) <= 0) == valid
        if valid:
            # Both terminal values remain in their respective spreads.
            shadow = [lo + p - mid - drift for p in tomorrow]
            assert sum(shadow)/2 == lo
            assert all(abs(x-p) <= half for x,p in zip(shadow,tomorrow))
        else:
            assert min(gains) < 0 < sum(gains)
    print("Calls with a spread: overlap, touching intervals and positive mean gain.")


def lattice():
    # Invert the three-seller volume curve exactly, including a gap at zero.
    grid = Q(1, 100)
    stocks = (Q(1, 40), Q(1, 8), Q(1, 4))

    @lru_cache(None)
    def price(n, strip=False):
        if n == 0:
            return Q(0)
        if n < 0:
            return -price(-n,strip)
        p = min((3*n*grid+sum(stocks[:i]))/i for i in (1,2,3))
        assert p <= 1 and sum(max(0,p-x) for x in stocks) == 3*n*grid
        return p - strip*stocks[0]

    @lru_cache(None)
    def probs(r):
        return [(2*i-r, Q(comb(r,i), 2**r)) for i in range(r+1)]

    count = 0
    for r in range(1,20):
        for k in range(1,11):
            mean = sum(w*(price(i+k)-price(i-k))/2 for i,w in probs(r))
            stripped = sum(w*(price(i+k,True)-price(i-k,True))/2 for i,w in probs(r))
            weight = sum(w*((abs(i)<k)+Q(abs(i)==k,2)) for i,w in probs(r))
            tel = sum(w*i*price(i+k-1-2*j) for i,w in probs(r+1)
                      for j in range(k))/(r+1)
            assert mean == tel == stripped + stocks[0]*weight
            assert mean == sum(w*price(i+k) for i,w in probs(r)) >= k*grid
            count += 1
    print(f"Exact spread weight, symmetry, cost bound and telescoping: {count} pairs.")


def response(d,z):
    c = 2**((1+d)/2)*gamma(1+d/2)/sqrt(pi)
    return c*z*hyp1f1((1-d)/2,1.5,-.5*z*z)


def direct(d,z):
    # Odd extension, split at the cusp instead of evaluating a special function.
    return quad(lambda u: u**d*(exp(-.5*(u-z)**2)-exp(-.5*(u+z)**2))
                /sqrt(2*pi), 0, np.inf, epsabs=1e-12, epsrel=1e-12)[0]


def shape():
    q = np.array([.25, 2., 4.])
    def slopes(d, z):
        y = response(d,z)
        t = y**(1/d-1)
        return np.diff(z/y)/np.diff(t)
    for d in (.25,1/3,.5,2/3,1/sqrt(2),.9):
        for z in (.25, 1., 2., 4., 7.):
            assert abs(direct(d,z)-response(d,z)) < 2e-12
        mesh = np.geomspace(.04,7.,160)
        ds = np.diff(slopes(d,mesh))
        if d >= 1/3:
            assert np.all(ds>0)
        else:
            assert np.sum(np.diff((ds>0).astype(int)) != 0) == 1
    # Positive coefficients for an exact three-point match below the cutoff.
    d = .25
    root = brentq(lambda s: np.diff(slopes(d,s*q))[0], .01, 30.)
    y = response(d,root*q)
    a,b = np.linalg.solve(np.column_stack((y,y**4))[[0,2]],q[[0,2]])
    err = max(abs(a*y+b*y**4-q))
    assert min(a,b)>0 and err < 1e-10
    print(f"Below 1/3, delta=1/4: scale {root:.9f}, coefficients {a:.8f}, {b:.8f}, error {err:.2g}")
    # Use direct quadrature for an independent check of Figure 6.
    y = np.array([direct(.5,z) for z in q])
    a,b = np.linalg.solve(np.column_stack((y,y*y))[[0,2]],q[[0,2]])
    fitted = 2*q/(a+np.sqrt(a*a+4*b*q))
    assert np.allclose(fitted[[0,2]],y[[0,2]],atol=1e-12,rtol=0)
    assert y[1]>fitted[1] and np.diff(np.diff(q/y)/np.diff(y))[0]>0
    print(f"At q=2, Gaussian {y[1]:.9f}, mixed supply {fitted[1]:.9f}")


def duration():
    for n in (50.,1e4,1e6):
        for z in (.1,1.,10.):
            rate = 2*z/(z+sqrt(z*z+4*n))
            assert abs(rate*sqrt(n/(1-rate))/z-1)<1e-12
    # Take two durations and change their unknown price multipliers.
    T = np.array([.02, .2])
    for d in (1/3, .5, 2/3):
        c = np.array([2.,3.])
        scale = np.sqrt(T)
        low,high = c/scale,c/scale**d
        gap = -np.log((low/high)[1]/(low/high)[0])/np.log(T[1]/T[0])
        assert abs(gap-(1-d)/2)<1e-12
    print("Participation inversion and duration-exponent restriction agree.")


if __name__ == '__main__':
    clocks()
    lattice()
    shape()
    duration()

