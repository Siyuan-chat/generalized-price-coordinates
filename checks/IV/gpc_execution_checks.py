"""Self-financing checks for Forced Sales under Continuous Execution.

Run with Python 3.10+ and assertions enabled. No third-party packages.
Use --ledger fills.csv to write three account histories, including the exact eight-step appendix check.
This script checks examples and formulae, not a formal proof or calibration.
"""
import argparse
import csv
from fractions import Fraction as F
from itertools import combinations, permutations
from math import exp, log, log1p, sqrt, isclose
from random import Random


def close(x, y, tol=1e-10):
    assert isclose(x, y, rel_tol=tol, abs_tol=tol), (x, y)


def uniform_comparison():
    """One account from Sec. 2 and the continuum-trigger calculation."""
    theta, initial, L = F(9), -F(81, 2), 2
    for i in range(101):
        y = 1 + F(i, 100)
        price = 10 - y
        r = theta * (1 - price/9)
        u = theta * (y - 1)/price
        credit = (9 + price)*r/2
        cash = initial + credit
        assert 2*cash + price*(theta - r) == 0
        assert u - r == L*(credit-price*r)/price
        assert 2*(initial + u*price) + price*(theta - u) == 0
        assert r <= u
    assert (r, credit, cash, u) == (1, F(17, 2), -32, F(9, 8))
    assert cash + price*(theta - r) == 32
    turn = 10 - 9/sqrt(1.1)
    hmax = turn*1.1 - 9*(turn-1)/(10-turn)
    close(turn, 1.418836697, 5e-10)
    close(hmax, 1.121440733, 5e-10)
    y = 1
    exact = 8*(y + (64-y)*log1p(-y/64))
    n = 50000
    approx = 8/n*sum((y-(i+.5)/n)/(64-(i+.5)/n) for i in range(n))
    close(approx, exact)
    assert exact < 4/63
    print(f"Fixed book: turning point {turn:.9f}, h_max {hmax:.9f}, "
          f"continuous h(2) = 1.2. Distributed sales at 1 = {exact:.9f}.")


def mesh(n, output=None):
    """Exact pro-rata fills and debt updates in the appendix."""
    p, dy = F(10), F(2, n)
    loans = (F(2), F(3))
    inv = [F(2), F(2)]
    b0 = [-F(10), -F(40, 3)]
    cash = b0.copy()
    h, outside = F(), F()
    records = []
    for j in range(1, n+1):
        end = p-j*dy
        start, avg = end+dy, end+dy/2
        sold, cols = F(), []
        for i, L in enumerate(loans):
            m = L*cash[i]+(L-1)*start*inv[i]
            assert m == 0
            d = max(F(), (L-1)*inv[i]*dy-m)/(end+L*(avg-end))
            assert 0 <= d <= inv[i]
            v0 = cash[i]+start*inv[i]
            inv[i] -= d
            sold += d
            cash[i] += avg*d
            v1 = cash[i]+end*inv[i]
            slack = L*v1-end*inv[i]
            assert slack == 0 and v1 > 0
            assert v1-v0 == -dy*(inv[i]+d/2)
            cols.extend([d, inv[i], cash[i], v1, slack])
        assert 0 <= sold <= dy
        h += dy-sold
        outside += avg*(dy-sold)
        q = p-end
        proceeds = p*q-q*q/2
        assert q == h + 4 - sum(inv)
        assert proceeds == outside + sum(cash)-sum(b0)
        assert inv[0] == 2*end/p
        assert inv[1] == 2*(end**2-dy**2/4)/(p**2-dy**2/4)
        records.append([j, end, avg, q, h, outside, *cols, proceeds])
    extra = F(2) - inv[1] - F(18, 25)
    assert extra == F(18, 25)/(100*n*n-1)
    if n == 8:
        sample_histories(output, records)
    return extra


def grids(output):
    required = F(40, 3)*(1-F(4, 5)**3)
    lost = required - 9*F(18, 25)
    assert lost == F(2, 75) and 3*lost == F(2, 25)
    errors = [mesh(n, output if n == 8 else None) for n in (1, 2, 4, 8, 16, 32, 64, 128)]
    assert all(4 < a/b < F(101, 25) for a, b in zip(errors, errors[1:]))
    print("Grid errors, n = 1,...,128 doubling:", " ".join(f"{float(k):.5g}" for k in errors))


def margin(x, eps, theta, L=F(3), p=F(10), g=F(1)):
    k = L-1
    cash = -k*p*theta/L + (p-g*eps)*x-g*x*x/2
    s = p-g*(eps+x)
    actual = L*cash + k*s*(theta-x)
    poly = -k*g*theta*eps+(p-g*eps-k*g*theta)*x+(L-2)*g*x*x/2
    assert actual == poly
    return actual


def areas():
    """Compare actual receipts and the signed-area stopping rule exactly."""
    for theta in (F(4), F(5), F(6), F(7), F(20, 3)):
        for eps in (F(0), F(1, 1000), F(1, 10), F(1, 3)):
            for j in range(41):
                x = theta*j/40
                y = eps+x
                # H(y)=y-theta*(1-(1-y/10)^2), integrated exactly.
                H = y-theta*(1-(1-y/10)**2)
                intH = y*y/2 - theta*(y*y/10 - y**3/300)
                intA = intH - (eps*y-eps*eps/2)
                assert margin(x, eps, theta) == (10-y)*(H-eps)+3*intA
                if eps:
                    assert margin(x, eps, theta) < margin(x, F(0), theta)
            assert (margin(theta, eps, theta) >= 0) == (eps <= F(10, 3)-theta/2)
    assert margin(F(4), F(), F(6)) == 0 and margin(F(6), F(1, 3), F(6)) == 0
    assert margin(F(7), F(), F(7))/3 == -F(7, 6)
    assert margin(F(20, 3), F(), F(20, 3)) == 0
    for L in (F(3, 2), F(2), F(5, 2), F(3), F(4), F(6)):
        for theta in map(F, range(1, 10)):
            for eps in (F(1, 100), F(1, 2)):
                assert (margin(theta, eps, theta, L) >= 0) == (eps <= 10/L - theta/2)
    print("Area identity, full-sale and equality cases verified.")


def cure(eps, theta):
    """Bisection on cash and positions, independent of the root formula."""
    def m(x):
        cash = -2*10*theta/3 + x*(10-eps-x/2)
        return 3*cash + 2*(theta-x)*(10-eps-x)
    if m(theta) < 0:
        return None
    left, right = 0., theta
    for _ in range(72):
        x = (left+right)/2
        if m(x) >= 0:
            right = x
        else:
            left = x
    return right


def dynamics():
    for eps in (.3, .05, 1e-3, 1e-6, 1e-9):
        x4, x5, x6 = [cure(eps, t) for t in (4, 5, 6)]
        assert cure(eps, 7) is None
        close(x6, 2+eps+sqrt((2+eps)**2+24*eps))
        close(x5, eps+sqrt(eps**2+20*eps))
        print(f"eps={eps:9.1e}, forced sales at 4, 5, 6 shares = "
              f"{x4:.10g}, {x5:.10g}, {x6:.10g}")
    close(x4/eps, 4, 2e-6)
    close(x5/sqrt(20*eps), 1, 1e-5)
    close(x6, 4, 1e-8)
    # Proportional speed at lambda=1; integrate the quadratic by partial fractions.
    def time_to_one(eps):
        b = 2+eps
        root = b+sqrt(b*b+24*eps)
        neg = -24*eps/root
        return 2/(root-neg)*log((1-neg)*root/((-neg)*(root-1)))
    t1, t2 = time_to_one(1e-8), time_to_one(1e-10)
    close((t2-t1)/log(100), .5, 2e-6)
    print("Time to one forced share at proportional speed:", f"{t1:.7f}, {t2:.7f}")


def receipts(q):
    return 10*q-F(1, 2)*q*q


def required_injection(x, c):
    def gap(indices):
        return sum(c[i] for i in indices)-receipts(sum(x[i] for i in indices))
    all_ids = list(range(len(x)))
    subset_value = max(gap(ids) for k in range(1+len(x)) for ids in combinations(all_ids, k))
    zero = sum(max(0, c[i]) for i in all_ids if not x[i])
    order = sorted((i for i in all_ids if x[i]), key=lambda i: -c[i]/x[i])
    prefix_value = zero+max(gap(order[:k]) for k in range(len(order)+1))
    assert subset_value == prefix_value, (x,c,order,subset_value,prefix_value)
    return subset_value


COLUMNS = ("path", "step", "account", "limit", "price", "gross_shares",
           "outside_shares", "outside_cash", "total_proceeds", "sale_this_step",
           "account_fill_price", "cumulative_sold", "inventory", "net_cash",
           "equity", "leverage", "margin_slack")


def row(path, step, i, L, p, q, h, ext, sold, fill, theta, inv, cash):
    equity = cash+p*inv
    assert equity > 0
    slack = L*equity-p*inv
    if abs(slack) < 1e-11:
        slack = 0
    return [path, step, i, L, p, q, h, ext, 10*q-q*q/2, sold, fill,
            theta-inv, inv, cash, equity, p*inv/equity, slack]


def sample_histories(output, finite):
    """Two accounts on the compliant path and grid, plus one after a breach."""
    rows = []
    b0 = [-F(10), -F(40, 3)]
    previous = [(F(2), b) for b in b0]
    for j in range(9):
        y = F(j, 4)
        p = 10-y
        inv = [2*(p/10)**k for k in (1, 2)]
        cash = [-F(k, k+1)*p*inv[k-1] for k in (1, 2)]
        h = y - 4 + sum(inv)
        assert h == F(2, 5)*y+y*y/50
        ext = 10*y-y*y/2 - sum(cash)+sum(b0)
        # Integral of (10-y)*H'(y), with H'(y)=.4+.04*y.
        assert ext == 4*y-y**3/75
        for i in range(2):
            sale = previous[i][0]-inv[i]
            price = (cash[i]-previous[i][1])/sale if sale else ""
            rows.append(row("continuous", j, i+1, i+2, p, y, h, ext, sale, price,
                            2, inv[i], cash[i]))
            assert rows[-1][-1] == 0
        previous = list(zip(inv, cash))
    for i in range(2):
        rows.append(row("finite_intervals", 0, i+1, i+2, F(10), F(0), F(0), F(0),
                        F(0), "", 2, F(2), b0[i]))
    for rec in finite:
        j, p, avg, q, h, ext = rec[:6]
        for i in range(2):
            sale, inv, cash = rec[6+5*i:9+5*i]
            rows.append(row("finite_intervals", j, i+1, i+2, p, q, h, ext,
                            sale, avg, 2, inv, cash))
    # The first row precedes the pulse. The next row records the outside
    # fill. The remaining twelve fill blocks are settled at their true VWAP.
    eps = .001
    final = cure(eps, 6)
    rows.append(row("after_breach", 0, 1, 3, 10., 0., 0., 0., 0., "", 6., 6., -40.))
    cash, last, ext = -40., 0., (10-eps/2)*eps
    for j in range(13):
        x = final*j/12
        q, p = eps+x, 10-eps-x
        fill = p+(x-last)/2
        cash += fill*(x-last)
        close(cash+40+ext, (10-q/2)*q)
        rows.append(row("after_breach", j+1, 1, 3, p, q, eps, ext, x-last,
                        fill if j else "", 6., 6.-x, cash))
        if j < 12:
            assert rows[-1][-1] < 0
        else:
            assert rows[-1][-1] == 0
            close(rows[-1][-2], 3)
        last = x
    assert len(rows) == 50 and all(len(r) == len(COLUMNS) for r in rows)
    if output:
        def formatted(v):
            return f"{float(v):.12f}" if isinstance(v, (F, float)) else v
        with open(output, "w", encoding="utf-8", newline="") as fp:
            wr = csv.writer(fp)
            wr.writerow(COLUMNS)
            wr.writerows([formatted(v) for v in record] for record in rows)



def allocation():
    for x, expected in [((F(1), F(1)), F(1, 2)), ((F(6, 5), F(4, 5)), F(0))]:
        c = [6+4*x[0], 4+4*x[1]]
        assert sum(c) == receipts(F(2))
        assert required_injection(x, c) == expected
        if expected == 0:
            assert [9*v for v in x] == c
    # These required credits both equal 9. With one share each the
    # two priority orders have a deficit of 1/2. Their 50:50 mixture
    # achieves zero, checking why fractional allocation was specified.
    x, c = (F(1), F(1)), (F(9), F(9))
    assert required_injection(x, c) == 0
    for order in permutations(range(2)):
        a = [None, None]
        a[order[0]], a[order[1]] = F(19, 2), F(17, 2)
        assert sum(max(0, c[i]-a[i]) for i in range(2)) == F(1, 2)
    rng = Random(1226)
    count = 0
    for n in range(1, 9):
        for _ in range(30):
            x = [F(rng.randint(0, 10), 10) for _ in range(n)]
            c = [F(rng.randint(-8, 88), 10) for _ in range(n)]
            required_injection(x, c)
            count += 1
    print(f"Cash allocation: both examples and {count} seeded subset checks passed.")


def strategy():
    """Independent pointwise checks of the ODE and payoff comparisons."""
    for k in range(1, 201):
        # z=sqrt(4-2y), decreasing as y goes up to 2.
        z = F(k, 100)
        y = 2 - z*z/2
        for v, mu, r, x, derivative in [(1, 1, 1, y, F(1)), (2, 2, 2, 2+y-z, 1+1/z)]:
            gap = v+y-x
            assert (2*derivative-r)*gap == mu
            gross, net = 3*derivative, 3*derivative-r
            assert net == (r+3*mu/gap)/2
            assert net <= gross <= 3*net
            assert 0 < gap
    # A truly heterogeneous book. Choose slopes 1/a and implied v.
    for n in range(2, 18):
        slopes = [F(2, 2+j) for j in range(n)]
        d = sum(slopes)
        r, mu = F(1, 3), F(2, 5)
        net = d-r
        v = [mu/(net-u) for u in slopes]
        assert min(v) > 0
        assert sum(mu/h for h in v)+r == (n-1)*net
        for h, u in zip(v, slopes):
            assert (net-u)*h == mu and net-mu/h == u
    for n in range(2, 25):
        for t in (10, 1000, 10**6):
            mu = F(1, t)
            r = n-1-mu
            assert n-1-r == mu and n/(n-r) < n
            assert n-n/(n-r) <= n*mu
    # Direct expected surplus, integrating in a regular coordinate t.
    # y=2t in the capped book, y=2-2(1-t)^2 in the uncapped book.
    def payoff(capped, scale, shift):
        total = 0.
        steps = 12000
        for i in range(steps):
            t = (i+.5)/steps
            if capped:
                y, bid, slope, mu, v, r = 2*t, 2*t, 2., 1., 1., 1.
            else:
                y, mu, v, r = 4*t-2*t*t, 2., 2., 2.
                bid, slope = 6*t-2*t*t, 6-4*t
            # z(t) = scale * bid(t) + shift * t(1-t)
            own = scale*bid + shift*t*(1-t)
            dz = scale*slope + shift*(1-2*t)
            assert dz >= 0
            total += exp(-(2*bid-r*y+own)/mu)*(v+y-own)*dz
        return total/steps
    for capped in (True, False):
        candidate = payoff(capped, 1., 0.)
        if capped:
            close(candidate, (1-exp(-4))/2, 1e-8)
        trials = [(1., .3), (1., -.3), (.8, 0.), (.9, -.2), (.95, .1)]
        if not capped:
            trials.extend([(1.1, .2), (1.4, 0.)])
        scores = [payoff(capped, *args) for args in trials]
        assert max(scores) < candidate-1e-6
        print("Capped" if capped else "Uncapped",
              f"expected surplus {candidate:.9f}, best test deviation {max(scores):.9f}")
    # Integrate the separation formula in surplus space for both signs of A.
    for A in (-1.5, 0., .375, .95):
        B, v = 1., 1.
        exact = v*v/(2*B) if A == 0 else -B*log1p(-A*v/B)/(A*A)-v/A
        n = 40000
        inc = v/n
        u = ((j+.5)*inc for j in range(n))
        approx = inc*sum(z/(B-A*z) for z in u)
        close(exact, approx, 2e-8)
    print("Equilibrium conditions and surplus-band formula verified.")


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to keep arithmetic checks enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ledger", help="Write three example histories, with one row per account and step.")
    args = parser.parse_args()
    uniform_comparison()
    grids(args.ledger)
    areas()
    dynamics()
    allocation()
    strategy()
    print("All example checks passed.")


if __name__ == "__main__":
    main()

