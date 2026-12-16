"""Exact checks for the finite feedback tree in GPC V, Theorem J.

Run: python3 -B j_tree.py
Output counts root classifications and policies checked, then two small examples.
Synthetic rewards test recursion and support, not a calibrated market model.
A terminal continuation is feasible and flat. An action contains its two rewards,
the physical probability numerator for branch 0 and its two continuation trees.
"""
from fractions import Fraction
from itertools import product
from random import Random

D, K = 6, 128                 # physical denominator, reciprocal tilt weight
Q = D * K                    # q = p/K + (1-1/K) times a worst-branch point mass


def generate(rng, t, lower, upper, idle=True):
    if not t:
        return ()
    out = []
    for a in range(2):
        p = rng.randrange(1, D)
        wait = idle and a == 0
        r = (0, 0) if wait else (rng.randint(lower, upper), rng.randint(lower, upper))
        out.append((r, p, *(generate(rng, t-1, lower, upper, wait) for _ in range(2))))
    return tuple(out)


def verify(tree, t):
    # B and T are scaled by D**t and Q**t. W is unscaled. All arithmetic is exact.
    # L contains (minimum gain, scaled expected gain) for each contingent policy.
    if not t:
        assert not tree
        return 0, False, 0, 0, [(0, 0)]
    d, q = D**(t-1), Q**(t-1)
    candidates, L = [], []
    for (r, s), p, left, right in tree:
        assert 0 < p < D
        w, f, b, u, A = verify(left, t-1)
        v, g, c, z, B = verify(right, t-1)
        x, y = r+w, s+v
        physical = p*(d*r+b) + (D-p)*(d*s+c)
        # Choose a minimizing branch after including the tilted continuation.
        i, j = q*r+u, q*s+z
        a = p + (Q-D if i <= j else 0)
        assert 0 < a < Q
        tilt = a*i + (Q-a)*j
        assert tilt == p*i+(D-p)*j+(Q-D)*min(i, j)
        candidates.append((min(x, y), x != y or f or g, physical, tilt))
        # Independent policy enumeration, including a separate continuation
        # choice after each observable branch. No pruning by optimality.
        for (m, e), (n, h) in product(A, B):
            L.append((min(r+m, s+n), p*(d*r+e)+(D-p)*(d*s+h)))
    W = max(row[0] for row in candidates)
    F = any(flag for w, flag, _, _ in candidates if w == W)
    E = max(row[2] for row in candidates)
    T = max(row[3] for row in candidates)
    assert W == max(m for m, _ in L)
    assert F == any(m == W and e > W*d*D for m, e in L)
    assert E == max(e for _, e in L)
    assert (W > 0 or (W == 0 and F)) == any(m >= 0 and e > 0 for m, e in L)
    # Integral rewards and ≤3 steps with |reward|≤5 give a uniform bound
    # 10*(1+2+3)/128 < 1 on the uplift. Strictness tests the flag.
    assert 0 <= T-W*q*Q < q*Q
    assert (T > W*q*Q) == F
    return W, F, E, T, L


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    totals = [0]*4
    for lo, hi in [(-3, 3), (-5, 2)]:
        rng = Random(255)
        for _ in range(1000):
            w, f, b, u, policies = verify(generate(rng, 3, lo, hi), 3)
            assert len(policies) == 128 and w >= 0 and b >= 0
            assert (u == 0) == (w == 0 and not f)
            totals[0 if w > 0 else 1 if f else 2 if b > 0 else 3] += 1
    assert totals == [186, 1203, 400, 211]
    print("2000 feedback trees, 256000 root policies, exact recursion and tilt checks passed")
    print("sure gain / zero-floor arbitrage / positive mean only / no positive mean:", *totals)
    for extra in (False, True):
        rows = [(0, 0), (2, -1), (-1, 2)] + ([(0, 1)] if extra else [])
        w, f, b, u, _ = verify([(r, D//2, (), ()) for r in rows], 1)
        assert w == 0 and f == extra and b == D//2 and u == int(extra)*D//2
        print(f"actions={rows} W={w} F={f} B={Fraction(b,D)} tilted={Fraction(u,Q)}")


if __name__ == "__main__":
    main()
