"""Numerical checks for GPC V, Pass 2. Run with python3 -B check_pass2.py.

The customer calculation iterates supply and the seller's decision on
logarithmic grids. No impact power enters the iteration. The checks use
synthetic distributions and are separate from the proofs.
"""
from fractions import Fraction as F
from math import sqrt
import numpy as np


def opening_and_access():
    # Integrate the minimum on the two sides of l^2 = p-l/2.
    p = 1e-9
    split = 4*p / (1 + sqrt(1+16*p))
    depth = split**3/3 + (2*p-split)**2/4
    assert abs(depth/p**3 - 8/3) < 1e-7
    # Solve the residual pro rata quota by bisection, independently of q_theta.
    kappa = 0.6
    for theta in (1., .5, .1, .01, 1e-5, 1e-8):
        lo, hi = 0., kappa
        for _ in range(110):
            ell = (lo+hi)/2
            residual = (1+theta)/2 * (ell - ell**2/(2*kappa))
            if residual < theta*kappa/4:
                lo = ell
            else:
                hi = ell
        q = ell**2/(2*kappa)
        root = sqrt(1+theta)
        theory = kappa/2 * (theta/(root*(1+root)))**2
        assert abs(q/theory-1) < 1e-12
    assert abs(8*q/(kappa*theta**2)-1) < 2e-8
    print("Opening cubic volume and six residual quotas agree.")


def customer(kind, n):
    # Uniform L and Q, a=b=1, omega=1/2. On this band the pro rata
    # allocation for large tasks never enters customer supply.
    pmax, qmax, d = 1/32, 1e-5, 1/16
    edges = np.r_[0., np.geomspace(1e-90, 1., n)]
    l = (edges[1:]+edges[:-1])/2
    mass = np.diff(edges)
    p = np.r_[0., np.geomspace(1e-64, pmax, n)]
    # Evaluate l/2 - h/4 without subtracting nearly equal terms.
    h, base = {"linear": (l, l/4),
               "quadratic": (l*l, l/2-l*l/4),
               "curved": (2*l/(1+l), l*l/(2*(1+l))),
               "critical": (2*l, np.zeros_like(l))}[kind]

    def supply(f):
        # Integrate h over exhausted sellers and p-f over active sellers.
        assert np.all(np.diff(f) >= 0) and np.all(np.diff(f+h) >= 0)
        entered = np.searchsorted(f, p, side='right')
        ended = np.searchsorted(f+h, p, side='right')
        sold = np.r_[0., np.cumsum(h*mass)]
        need = np.r_[0., np.cumsum(f*mass)]
        return (sold[ended] + p*(edges[entered]-edges[ended])
                - (need[entered]-need[ended]))

    f = l/2
    mu0, gamma = 1/8, mass[h > pmax].sum()
    assert (mu0 < 1/4-pmax/4 and 2*qmax < supply(f)[-1]
            and d*pmax/4 < .5*mu0*(mu0-d)*gamma)
    for step in range(1, 81):
        volume = supply(f)
        assert volume[-1] > qmax and volume.min() >= 0
        cdf = np.minimum(1., volume/qmax)
        prim = np.r_[0., np.cumsum((cdf[1:]+cdf[:-1])*np.diff(p)/2)]

        def integral(t):
            return np.interp(t, p, prim) + np.maximum(0., t-pmax)

        new = base + (integral(f+h)-integral(f))/4
        error = np.max(np.abs(new/f-1))
        f = new
        if error < 1e-9:
            break
    assert error < 1e-9, (kind, error)
    # A log secant well below the curvature crossover of the curved cap.
    at = np.array([1e-38, 1e-27])
    values = np.interp(at, p, supply(f))
    exponent = np.log(at[1]/at[0])/np.log(values[1]/values[0])
    return exponent, step


def compare_limits():
    expected = dict(linear=.5, quadratic=1/3, curved=2/3, critical=1/sqrt(2))
    for kind, power in expected.items():
        results = [customer(kind, n) for n in (18001, 36001)]
        print(f"{kind:10} " + " ".join(f"{x:.7f} ({k} iterations)" for x,k in results)
              + f"  limit {power:.7f}")
        assert all(abs(x-power) < .0015 for x, _ in results)


def price_experiments():
    alpha = omega = F(1,2)
    supply_orders = (1+alpha, 1+alpha, 1+alpha, 1)
    cost_orders = (1, alpha, alpha, alpha)
    assert tuple(a/b for a,b in zip(cost_orders, supply_orders)) == (
        F(2,3), F(1,3), F(1,3), F(1,2))
    assert 1/(1+omega*alpha) == F(4,5)
    print("Four price powers and the cube of the coefficient ratio agree.")


if __name__ == "__main__":
    opening_and_access()
    compare_limits()
    price_experiments()

