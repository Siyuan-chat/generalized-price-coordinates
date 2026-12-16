"""Arithmetic diagnostics for GPC V, revision 1. Run with python3 -B check_r1.py."""
from fractions import Fraction as F
from math import exp, log, sqrt


def band(a, b, omega, xi, d, p, q, mu0):
    """Exact bounds for F(l)=2l-l^2, h(l)=xi*l, uniform order sizes in (0,q)."""
    kappa, tau = F(a, a + b), b * omega / (a + b)
    assert 0 < omega <= F(1, 2) and 0 < p < d and p < xi
    mu = kappa / 3 - tau * p
    assert d < mu0 <= mu and 0 < tau < F(1, 2)

    # Integrate (p-tL)_+ against the task density 2(1-l).
    def positive_part(t):
        upper = min(1, p / t)
        return 2*p*upper - (p+t)*upper**2 + 2*t*upper**3/3

    capacity = positive_part(kappa) - positive_part(kappa + xi)
    gamma = (1 - p / xi)**2
    assert 0 < 2*q < capacity and gamma > 0
    price = tau / (1 - tau)
    cutoff = d*tau*p / ((1-2*tau)*mu0*(mu0-d)*gamma)
    assert cutoff == d*price*p / (mu0**2*(1-price)*(1-d/mu0)*gamma)
    assert 0 < cutoff < 1
    print(f"a={a} b={b} omega={omega} xi={xi} d={d} p={p} Q={q} mu0={mu0}")
    print(f"  capacity={capacity} target_bound={mu} contractions={price},{cutoff}")

    k = kappa - tau*xi
    assert 0 < xi < F(a, b)/omega and k > 0
    # Leading supply is the difference of two positive parts.
    depth = 1/k - 1/(k+xi)
    low, high = 3*d/kappa, 3*(d + tau*q/2)/kappa
    print(f"  k={k} squared_price_coefficient={1/depth} FIFO_interval=[{low},{high}]")
    return capacity, mu, price, cutoff, k, 1/depth, low, high


def elasticity():
    """Invert the two-term volume by bisection, then difference log prices."""
    w, K = 0.007, 1.6
    p_star, q_star = 2*w/K, 4*w*w/K
    def volume(p):
        return w*p + K*p*p/2
    assert abs(volume(p_star)/q_star - 1) < 1e-14

    def inverse(q):
        lo, hi = 0.0, q/w
        for _ in range(80):
            mid = (lo+hi)/2
            if volume(mid) < q:
                lo = mid
            else:
                hi = mid
        return (lo+hi)/2

    step = 1e-5
    errors = []
    for i in range(-60, 61):
        x = 10**(i/15)
        q = x*q_star
        slope = log(inverse(q*exp(step))/inverse(q*exp(-step)))/(2*step)
        errors.append(abs(slope - (1 + 1/sqrt(1+8*x))/2))
        if i == 0:
            assert abs(slope - 2/3) < 1e-9
    assert max(errors) < 1e-9
    print(f"Elasticity at {len(errors)} grid points, max absolute error {max(errors):.2e}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with Python assertions enabled.")
    # The capacity and gamma bounds here also suffice for h(l)=1.
    example = band(1, 1, F(1, 2), 1, F(1, 16), F(1, 32), F(1, 2000), F(1, 12))
    assert example == (F(35, 27648), F(61, 384), F(1, 3), F(576, 961),
                       F(1, 4), F(5, 16), F(3, 8), F(3, 8) + F(3, 8000))
    band(2, 3, F(1, 3), F(3, 2), F(1, 20), F(1, 40), F(1, 2500), F(1, 10))
    elasticity()
