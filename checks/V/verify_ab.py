"""Deterministic checks of GPC5 notes 14, 14b and 14c. Run with assertions enabled."""
import numpy as np
from itertools import product

assert __debug__
D = 1.0 / 8
EPS = 1e-10


def allocate(w, Q, r):
    """Actual clearing rule, including under-subscription, without equilibrium formulas."""
    if w.sum() <= Q:
        return w.copy()
    weights = w**r
    lo, hi = 0., 1.
    while np.minimum(w, hi * weights).sum() < Q:
        hi *= 2
    for _ in range(55):
        mid = (lo + hi) / 2
        if np.minimum(w, mid * weights).sum() < Q:
            lo = mid
        else:
            hi = mid
    return np.minimum(w, hi * weights)


def cap(t, Q):
    assert t.sum() > Q
    lo, hi = 0., 1.
    for _ in range(60):
        mid = (lo + hi) / 2
        if np.minimum(t, mid).sum() < Q:
            lo = mid
        else:
            hi = mid
    return hi


def price(f, R):
    """Direct second-market clearing, with per-account capacity."""
    if R == 0:
        return 0.
    lo, hi = 0., 1.
    assert np.mean(1 - f) > R
    for _ in range(58):
        p = (lo + hi) / 2
        y = np.clip(p - f, 0., 1 - f)
        if y.mean() < R:
            lo = p
        else:
            hi = p
    return hi


def stage_loss(f, L, a=1., b=1.):
    return .5 * (b * f**2 + a * np.maximum(L - f, 0.)**2)


def static_checks():
    tests = 0
    for n in [13, 27]:
        L = 1 - np.sqrt(1 - (np.arange(n) + .5) / n)
        a = np.where(np.arange(n) % 2, 1.2, .9)
        b = np.where(np.arange(n) % 3, .9, 1.1)
        t = a * L / (a + b)
        Q = n * D
        ell = cap(t, Q)
        for r in [1, 1.5, 2, 3]:
            w = np.minimum(1, t / ell)**(1 / r)
            f = allocate(w, Q, r)
            assert np.max(abs(f - np.minimum(t, ell))) < EPS
            assert abs(f.sum() - Q) < EPS
            base = stage_loss(f, L, a, b)
            for i, amount in product(range(n), np.linspace(0, 1, 41)):
                other = w.copy()
                other[i] = amount
                new = allocate(other, Q, r)
                assert stage_loss(new[i], L[i], a[i], b[i]) >= base[i] - EPS
                tests += 1
    print("static_deviations", tests)


def private_checks():
    # All three rivals choose a low or a high position independently.
    # Check best response envelopes, not a computed Bayesian Nash equilibrium.
    Q, n = 1.4, 4
    others = np.array(list(product([.04, .93], repeat=3))).sum(axis=1)
    tests = 0
    for L in [.002, .07, .27, .62, .85]:
        t = L / 2
        low, high = t, min(1., n * t / Q)
        w = np.unique(np.r_[np.linspace(0, 1, 201), low, high])
        f = w[:, None] * np.minimum(1, Q / (others[None, :] + w[:, None]))
        loss = stage_loss(f, L).mean(axis=1)
        assert low <= w[np.argmin(loss)] <= high
        assert np.all(loss[w < low] > loss[w == low][0])
        assert np.all(loss[w > high] > loss[w == high][0])
        tests += len(w)
    print("private_response_actions", tests)


def exact_power_baselines():
    print("N q surprise_over_sqrt_q fifo_over_q touching_over_cuberoot_q")
    for n in [512, 4096, 32768, 262144]:
        j = (np.arange(n) + .5) / n
        L = 1 - np.sqrt(1 - j)
        t = L / 2
        q = 1 / n
        ell = cap(t, n * D)
        f = np.minimum(t, ell)
        val = (price(f, q) - f.min()) / np.sqrt(q)
        # Interlace different sizes by a bit-reversal permutation.
        bits = int(np.log2(n))
        order = np.array([int(format(i, '0%db' % bits)[::-1], 2) for i in range(n)])
        a = t[order]
        fifo = np.clip(n * D - (np.cumsum(a) - a), 0., a)
        lin = price(fifo, q) / q
        # Gap of two independent uniforms with supports meeting at 1/2.
        Lc = np.where(j <= .5, np.sqrt(j / 2), 1 - np.sqrt((1 - j) / 2))
        fc = np.minimum(Lc / 2, cap(Lc / 2, n * D))
        cube = (price(fc, q) - fc.min()) / q**(1 / 3)
        # At q=1/N the displaced first ask in this example decays
        # as N^(-1/6) in cube-root units. Check the exact shift separately.
        assert abs(fc.min() - .25 / np.sqrt(n)) < EPS
        assert abs(cube + .25*n**(-1/6) - (3/8)**(1/3)) < .004
        print(n, "%.9g" % q, "%.7f %.7f %.7f" % (val, lin, cube))
    assert abs(val - 1 / np.sqrt(2)) < .005
    assert abs(lin - 4.) < .02
    assert abs(cube - (3 / 8)**(1 / 3)) < .04


def limit_curve(u, prob):
    # (D7) with a=b=1 and c0=2.
    y = u / 2
    for _ in range(100):
        lo, hi = np.zeros(len(u)), u / 2
        for _ in range(55):
            z = (lo + hi) / 2
            H = y - np.maximum(np.sqrt(y) - np.sqrt(z[:, None]), 0.)**2
            below = 2 * z + H @ prob < u
            lo, hi = np.where(below, z, lo), np.where(below, hi, z)
        change = np.max(abs(y - hi))
        y = hi
        if change < 1e-13:
            return np.sqrt(y)
    raise AssertionError("limiting contraction")


def price_and_slope(f, R, Q):
    # Interior first-round congestion, away from second-round ties.
    p = price(f, R)
    active = (f < p)
    k = active.sum()
    assert k > 0
    numerator = max(0., Q - f[active].sum())
    slope = numerator / (k * (Q - f))
    return p, active, slope


def state_derivative(f, L, R, prob, Q):
    der = np.maximum(L - f, 0) - f
    for q, weight in zip(R, prob):
        p, active, slope = price_and_slope(f, q, Q)
        der += weight * np.maximum(p - f, 0.) * (slope - 1.)
    return der


def dynamic(n, u, prob, test):
    # Solve first-order conditions via a damped iteration. Certify boundary
    # signs, re-clear each unilateral grid deviation for the smallest sample.
    Q = n * D
    L = 1 - np.sqrt(1 - (np.arange(n) + .5) / n)
    s = n**(-.25) * .16
    R = u * s**2
    f = L / 2
    for step in range(1000):
        grad = state_derivative(f, L, R, prob, Q)
        z = np.maximum(0., f + .4 * grad)
        if np.max(abs(z - f)) < 1e-13:
            break
        f = z
    else:
        raise AssertionError("finite equation")
    # Only inactive-at-round-two sellers can be rationed here.
    ell = cap(f, Q)
    f = np.minimum(f, ell)
    w = f / ell
    assert np.max(abs(allocate(w, Q, 1) - f)) < EPS
    assert w.sum() > Q + 1.
    prices = np.array([price(f, r) for r in R])
    assert np.all(prices < ell)
    assert np.min(abs(prices[:, None] - f)) > 1e-12
    der = state_derivative(f, L, R, prob, Q)
    err = np.abs(f - np.clip(f + der, 0., ell)).max()
    assert err < EPS, err
    assert np.all(f[L <= (prices @ prob) / 2] < EPS)
    count = 0
    if test:
        def payoff(w1):
            f1 = w1 * min(1., Q / w1.sum())
            values = -stage_loss(f1, L)
            for r, weight in zip(R, prob):
                values += .5 * weight * np.maximum(price(f1, r) - f1, 0.)**2
            return values
        base = payoff(w)
        for i, amount in product(range(n), np.linspace(0., 1., 11)):
            other = w.copy()
            other[i] = amount
            assert payoff(other)[i] <= base[i] + EPS
            count += 1
    return prices / s, (f == 0).sum(), count


if __name__ == "__main__":
    static_checks()
    private_checks()
    exact_power_baselines()
    checks = 0
    for u, prob in [(np.array([1.]), np.ones(1)),
                    (np.array([.04, 1., 4.]), np.array([.45, .45, .1]))]:
        lim = limit_curve(u, prob)
        print("limit_P_over_s", *(f"{x:.7f}" for x in lim))
        for n in [128, 1024, 8192]:
            values, waiting, cnt = dynamic(n, u, prob, n == 128)
            checks += cnt
            print("dynamic", n, "waiting", waiting, "P_over_s",
                  *(f"{x:.7f}" for x in values))
        assert np.max(abs(values - lim)) < .035
    print("dynamic_deviations", checks)
