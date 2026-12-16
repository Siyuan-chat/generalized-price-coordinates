"""Exact menu-choice identification checks. Run with Python 3, no dependencies."""

from fractions import Fraction as F

Z = tuple(F(j, 8) for j in range(1, 9))


def shares(menu, mass):
    """Each option is (B,D). The first maximizer of B - z*D wins ties."""
    assert menu and len(mass) == len(Z) and min(mass) >= 0 and sum(mass) == 1
    out = [F(0)] * len(menu)
    for z, w in zip(Z, mass):
        values = [b - z*d for b, d in menu]
        out[values.index(max(values))] += w
    return tuple(out)


def accept(t, mass):
    return shares(((t, 1), (0, 0)), mass)[0]  # accept iff z <= t


def bounds(t, observations):
    """Sharp bounds on this grid, allowing zero mass at any cost."""
    assert t in Z and set(observations) <= set(Z)
    points = sorted([(F(0), F(0)), (F(1), F(1)), *observations.items()])
    for (a, x), (b, y) in zip(points, points[1:]):
        assert x <= y and (a != b or x == y)
    # Assign all mass between neighboring observed cutoffs either above
    # t or at t to attain the respective endpoints when t is unobserved.
    return max(p for u, p in points if u <= t), min(p for u, p in points if u >= t)


def differences(cdf):
    return tuple(hi - lo for lo, hi in zip((F(0), *cdf), cdf))


def main():
    test, extra = F(1, 4), F(3, 8)
    training = {F(1, 2): F(1), F(1): F(1)}
    assert bounds(test, training) == (0, 1)
    print("Training F(1/2) = F(1) = 1. Sharp bounds for F(1/4) are [0, 1].")
    for j in (0, 3):  # two populations attaining the bounds
        point = tuple(F(i == j) for i in range(8))
        assert all(accept(t, point) == p for t, p in training.items())
        assert accept(test, point) == int(j == 0)

    for alpha in (1, 2):
        mass = differences(tuple(min(2*z, F(1))**alpha for z in Z))
        assert all((16*w).denominator == 1 for w in mass)  # census of 16
        assert all(accept(t, mass) == p for t, p in training.items())
        actual = accept(test, mass)
        assert actual == F(1, 2)**alpha
        lo, hi = bounds(test, {**training, extra: accept(extra, mass)})
        assert lo == 0 and hi == F(3, 4)**alpha
        all_shares = {t: accept(t, mass) for t in Z}
        assert differences(tuple(all_shares.values())) == mass
        assert bounds(test, all_shares) == (actual, actual)
        print(f"alpha={alpha}  F(1/4)={actual}  adding 3/8 gives [{lo}, {hi}]"
              "  full grid recovers all masses")

    # Two-unit sale, one-unit sale, wait. Ties occur at 1/4 and 1/2.
    joint = ((F(3, 4), 2), (F(1, 2), 1), (0, 0))
    assert shares(joint, (F(1, 8),)*8) == (F(1, 4), F(1, 4), F(1, 2))
    print("Three-option uniform-grid shares (2, 1, wait) = (1/4, 1/4, 1/2).")


if __name__ == "__main__":
    main()
