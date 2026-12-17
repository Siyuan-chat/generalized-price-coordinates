"""Stable Exponents of Market Impact, Pass 6.

Adapted from the independent Pass 5 referee calculations. Added assertions
for the transition, the price comparison at the origin and the seeded run.

Run with Python 3, NumPy and SciPy. Uses no external inputs, no network and
no original simulation code. The last experiment is deliberately OUTSIDE
the common-weight family in Theorem 4.2. It tests a proposed generalization,
not the theorem. Floating-point simulations are illustrative only.
"""
from math import sqrt, gamma, pi
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import hyp1f1


def crossover():
    print("x=q/q_beta, ratio to inner linear estimate, local elasticity")
    for x in (0.01, 0.5, 1.0, 2.0, 100.0):
        u = sqrt(1 + 8*x)
        ratio = 2/(1+u)
        elasticity = (1+1/u)/2
        # In transition units, volume equals (y+y^2)/2.
        y = ratio*2*x
        assert abs((y+y*y)/2-x) < 1e-12
        assert abs((1+y)/(1+2*y)-elasticity) < 1e-14
        if x == .5:
            assert abs(ratio-(sqrt(5)-1)/2) < 1e-14
            assert abs(elasticity-.723606797749979) < 1e-14
        if x == 1:
            assert ratio == .5 and abs(elasticity-2/3) < 1e-14
        print(f"{x:g} {2/(1+u):.9f} {(1+1/u)/2:.9f}")


def interval_match(delta):
    """Evaluate the Gaussian profile by a different formula.

    Build H(y) from the paper, integrate directly in y, and
    recover prices at given volumes. No Taylor truncation or trapezoid sum.
    """
    b0 = 2**((1+delta)/2)*gamma(1+delta/2)/sqrt(pi)
    def F(z):
        return b0*z*hyp1f1((1-delta)/2, 1.5, -z*z/2)
    def slope(z):
        return b0*hyp1f1((1-delta)/2, 0.5, -z*z/2)
    z0, z1, k = 0.3, 1.8, 0.5
    c1 = 0.35/F(z1)
    c2 = 0.8*c1*slope(z1)
    u, v = c1*F(z0), c1*F(z1)
    A, B = c2*z0/u, c2/(c1*slope(z0))
    w = A/2
    knot = u*(B-A)/(B-w)
    assert 0 < knot < u < v < k and 0 < w < A < B < 0.8
    def H(y):
        if y <= knot:
            return w+(A-w)*y/knot
        if y <= u:
            return A+(B-A)*(y-knot)/(u-knot)
        if y <= v:
            z = brentq(lambda x: c1*F(x)-y, 0, z1+0.01, xtol=5e-15)
            return c2/(c1*slope(z))
        return 0.8+0.2*(y-v)/(k-v)
    def volume(y):
        return quad(H, 0., y, points=[t for t in (knot, u, v) if t < y],
                    epsabs=3e-14, epsrel=2e-13)[0]
    # The first FIFO segment has a positive quadratic volume coefficient.
    # Rescale the Gaussian inverse here only, so its slope at zero is also w.
    if delta == .5:
        assert 0 < b0 < 1
    coefficient = (A-w)/(2*knot)
    assert coefficient > 0
    for z in (1e-4, 5e-5):
        y = c1*F(z)
        assert 0 < y < knot
        fifo2 = (volume(y)-w*y)/(y*y)
        gaussian3 = (w*c1*b0*z-w*y)/y**3
        assert abs(fifo2-coefficient) < 1e-8
        assert abs(gaussian3-w*(1-delta)/(6*(c1*b0)**2)) < 1e-5
    d = k-volume(k)
    mu = d/(1-w)
    assert 0 < d < mu < k
    errors = []
    for z in np.linspace(z0, z1, 33):
        p = brentq(lambda y: volume(y)-c2*z, 0, k, xtol=1e-14)
        errors.append(abs(p-c1*F(z)))
    assert max(errors) < 5e-12
    print(f"delta={delta:.6f} w={w:.10f} d={d:.10f} mu={mu:.10f}"
          f" max price error={max(errors):.3g}")
    return max(errors)


def allocate(target, cap, quota):
    """Solve sum(min(target_i, ell*cap_i))=quota by removing saturated sellers."""
    if target.sum() <= quota:
        return target.copy()
    solve_t, solve_c = target, cap
    residual = quota
    while True:
        ell = residual/solve_c.sum()
        saturated = solve_t < ell*solve_c
        if not saturated.any():
            break
        residual -= solve_t[saturated].sum()
        solve_t = solve_t[~saturated]
        solve_c = solve_c[~saturated]
    ans = np.minimum(target, ell*cap)
    assert abs(ans.mean()-quota/len(target)) < 1e-12
    return ans


def transfer(m, seed=20261217):
    """Three coupled runs. The order is q=1/N per seller.

    The two adaptive runs differ only in the initial shortage. The control
    uses ordinary pro rata even away from the all-reset stationary law.
    """
    N = 2**m
    rng = np.random.default_rng(seed+m)
    states = [np.zeros(N), np.ones(N), np.ones(N)]
    for j in range(m):
        L = rng.random(N)
        for i, previous in enumerate(states):
            Z = np.maximum(previous-0.14, 0.)
            h = 1.+2.*min(1., Z.mean()/0.002) if i < 2 else 1.
            capacity = 1.-Z
            weighted = capacity.copy()
            weighted[:N//2] *= h
            target = np.maximum((L-Z)*0.5, 0.)
            fill = allocate(target, weighted, N/10)
            assert np.all((fill >= 0) & (fill <= target))
            assert np.all(fill >= np.minimum(target, .05*capacity)-1e-14)
            states[i] = Z+fill
            if j == m-1:
                X = states[i]
                s = 1/sqrt(N)
                p = brentq(lambda y: np.maximum(y-X, 0.).sum()-1., 0, 1)
                # Regression test of this seed only. No limiting value is assumed.
                if m == 20 and seed == 20261217:
                    assert h == (3. if i == 1 else 1.)
                    ratio = (p-X.min())/s
                    if i == 1:
                        assert ratio > 1.1
                        assert np.maximum(1.15*s-X, 0.).sum() < 1
                    else:
                        assert .95 < ratio < 1.05
                print(f"{N:7d} {['adaptive_0', 'adaptive_1', 'ordinary_1'][i]:11s} "
                      f"{h:.3f} {np.mean(Z==0):.6f} {(p-X.min())/s:.6f} "
                      f"{np.maximum(1.15*s-X,0.).sum():.6f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are active.")
    crossover()
    print("Interval replication, 33 prices per exponent")
    print("Overall max error:", max(interval_match(d) for d in (.25, 1/3, .5, .8)))
    print("N, rule_initial, h, reset fraction, I_N/s, D_N(1.15s)/q")
    for m in [14, 16, 18, 20]:
        transfer(m)
