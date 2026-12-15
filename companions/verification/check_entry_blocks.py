"""GPC III. Check the four-buyer example with interior price blocks.

Run with assertions enabled. Standard output is JSON. The analytical proof
uses a contraction. The numerical check below also solves the unscaled ODE
independently, with the right limit at entry.
"""
from fractions import Fraction as Fr
import json
import numpy as np
from scipy.integrate import cumulative_simpson, solve_ivp


def bounds():
    r, top, width = Fr(1, 1000), Fr(202, 100), Fr(2, 100)
    ff = top / (1 - 2 * r * top)
    lip = Fr(1, 2) / (1 - 2 * r * top) ** 2
    assert ff - top < Fr(82, 10000) < width
    assert (width + ff - top) / 2 < width
    assert lip < Fr(505, 1000)
    assert 1 + width + Fr(1, 2) + width + Fr(1, 3) < 2
    assert ff < Fr(203, 100) < 3
    assert r * (4 * top + 3 * ff) < Fr(15, 1000)
    return dict(lipschitz_upper_bound=float(lip), frozen_ratio_upper_bound=float(ff))


R = 0.001


def integral_path(a, initial, steps):
    """Iterate the integrated equations in U,Z on a uniform grid."""
    t = np.linspace(0., 1., steps + 1)
    c = initial / (R * (1 + a))

    def primitive(x):
        return cumulative_simpson(x / (1 - R * x), x=t, initial=0.)

    u = np.full_like(t, c)
    for _ in range(100):
        z = primitive(u)
        z[1:] /= t[1:]
        z[0] = c / (1 - R*c)
        new = ((1 + a)*c + primitive(z)) / (1 + a + t)
        err = np.max(abs(new-u))
        u = new
        if err < 5.e-15:
            break
    else:
        raise ArithmeticError("integral iteration failed")
    assert u.min() >= c - 1.e-13 and u.max() <= c + .02
    return np.array([R * u * (1 + a + t), R * z * t])


def direct_path(a, initial, steps):
    """Integrate in actual shares. At t=0 the entrant's slope is b."""
    b = initial / (1 + a - initial)
    def rate(t, x):
        first, entrant = x
        return (entrant / (t - entrant) if t else b / (1 - b),
                first / (1 + a + t - first))
    t = np.linspace(0., 1., steps + 1)
    sol = solve_ivp(rate, (0., 1.), (initial, 0.), method="DOP853",
                    t_eval=t, rtol=1.e-12, atol=1.e-17, max_step=1/128)
    assert sol.success and (np.diff(sol.y, axis=1) > 0).all()
    return sol.y


def check(jump, steps):
    d = np.array([-1., 0., 1., 2.])
    x, caps = np.zeros(4), np.ones(4)
    discrepancy, margin = 0., 1.
    t = np.linspace(0., 1., steps + 1)
    for a, size in enumerate((R, R, jump)):
        # The unique mover is buyer 1. At any fraction of the block,
        # h=W_1=0. All other buyers see the total increment as opponents.
        j = a + 1
        assert x[j] == 0 and a == d[j] and 0 < x[0] + size < 1.
        assert np.all(x[1:j] == caps[1:j])
        assert np.all(a - d[1:j] - x[1:j] > 0)
        assert np.all(x[j:] == 0) and np.all(a - d[j:] <= 0)
        x[0] += size
        path = direct_path(a, x[0], steps)
        approx = integral_path(a, x[0], steps)
        discrepancy = max(discrepancy, float(np.max(np.abs(path - approx))))
        first, entrant = path
        assert np.all(1 + a + t > first) and np.all(t[1:] > entrant[1:])
        r1 = first / (1 + a + t - first)
        rj = np.r_[r1[0] / (1 - r1[0]), entrant[1:] / (t[1:] - entrant[1:])]
        for i in range(1, j):
            slack = r1 + rj - caps[i] / (a + t - d[i] - caps[i])
            margin = min(margin, float(slack.min()))
        x[0], x[j] = first[-1], entrant[-1]
        if j < 3:
            caps[j] = x[j]
    q = float(x.sum())
    assert q < .015 and 3*q < 1 and margin > .00097 and discrepancy < 2.e-12
    return dict(second_block=jump, K2=float(caps[1]), K3=float(caps[2]),
                total=q, min_sampled_frozen_slack=margin,
                max_grid_difference_in_shares=discrepancy)


def main():
    assert __debug__
    proof = bounds()
    rows = [check(size, 2048) for size in (0., R/2, R)]
    for row in rows:
        coarse = check(row["second_block"], 1024)
        assert abs(coarse["total"] - row["total"]) < 1.e-12
        assert (row["K2"], row["K3"]) == (rows[0]["K2"], rows[0]["K3"])
        assert round(row["K2"], 11) == .00100169727
        assert round(row["K3"], 11) == .00150437301
    assert [round(x["total"], 11) for x in rows] == [.01002819748, .01086335784, .01169871122]
    print(json.dumps(dict(bounds=proof, opening=R, first_block=R, cases=rows), indent=2))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so all checks are active.")
    main()
