"""Exact checks of the counterexample on pp. 12-13, using Python's standard library."""
from fractions import Fraction as F
from pathlib import Path
import csv
from math import isqrt, sqrt
import random

BASE = Path(__file__).resolve().parent


def depth(n, x):
    """Exact normalized depth of (6), for n a square and 0 <= x <= 1."""
    assert isqrt(n)**2 == n and 0 <= x <= 1
    x = F(x)
    k = int(n*x)
    return min(x, F(1, isqrt(n)))/2 + (k*x-F(k*(k+1), 2*n))/(2*n)


def inverse(n, q):
    """Find the two adjacent breakpoints and linearly interpolate in rationals."""
    assert 0 < q <= depth(n, F(1))
    lo, hi = 0, n
    while hi-lo > 1:
        mid = (lo+hi)//2
        if depth(n, F(mid, n)) < q:
            lo = mid
        else:
            hi = mid
    x, y = F(lo, n), F(hi, n)
    a, b = depth(n, x), depth(n, y)
    assert a < q <= b
    result = x + (q-a)*(y-x)/(b-a)
    assert depth(n, result) == q
    return result


def check_individual():
    """Independent check via individual maximizers at the new clearing price."""
    gen = random.Random(1447)
    checks = 0
    for d in (2, 3, 4, 8, 15, 20):
        n = d*d
        valuations = [1+F(1,d)]*n + [2+F(j,n) for j in range(1,n+1)]
        S = n*(1+F(1,d))
        for x in [F(0), F(1), F(1,d)] + [F(gen.randrange(1,10001),10000) for _ in range(80)]:
            demand = sum(min(1,max(0, v-(1+x))) for v in valuations)
            direct = (S-demand)/(2*n)
            assert direct == depth(n, x)
            remainder = x*x/4 - (direct - min(x, F(1,d))/2)
            assert 0 <= remainder <= x/(2*n)
            if x:
                assert inverse(n, direct) == x
            checks += 1
    return checks


def rows():
    for m in [4, 8, 16, 32, 64, 128]:
        n = m**4
        qL, qH = F(1,m**3), F(1,m)
        linear, root = inverse(n,qL), inverse(n,qH)
        yield (m,n,2*n, F(1,m*m), qL, qH, 2*n*qL, 2*n*qH,
               linear, root, float(linear/(2*qL)), float(root)/(2*sqrt(qH)))


def main():
    print("Exact checks against individual holdings:",check_individual())
    with (BASE/"checks.csv").open("w", newline="",encoding="utf-8") as fp:
        w = csv.writer(fp)
        w.writerow("m n N e q_L q_H Q_L Q_H I_L I_H I_L_over_2q_L I_H_over_2sqrtq_H".split())
        for row in rows():
            w.writerow(row)
            print("m=%3d   n=%9d   Q_L=%d  Q_H=%d   ratios %.8f %.8f" %
                  (row[0], row[1], row[6], row[7], row[-2], row[-1]))


if __name__ == "__main__":
    main()
