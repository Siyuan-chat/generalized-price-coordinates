"""Deterministic checks for GPC5 F. Run without -O. No market data or RPC."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from itertools import combinations, product, accumulate
from math import erf, sqrt, expm1, log1p, isclose
from random import Random

import numpy as np
from scipy.optimize import brentq, linprog


def err(q, y, delta=.5):
    z = np.asarray(y)/np.asarray(q)**delta
    return (max(z)-min(z))/(max(z)+min(z)) if max(z) else 1.


def mix(Z):
    """Columns are feasible normalized profiles. Solve the primal of F6."""
    Z = np.asarray(Z)
    n, m = Z.shape
    A = np.c_[np.vstack([Z, -Z]), -np.ones(2*n)]
    b = np.r_[np.ones(n), -np.ones(n)]
    res = linprog(np.r_[np.zeros(m), 1], A_ub=A, b_ub=b, method='highs')
    assert res.success, res.message
    return res.fun


def grid():
    rng = Random(5006)
    z = np.array([[5, 5, 7], [5, 7, 5], [5, 6, 6]])
    c = np.array([12, -5, -5])
    assert not (z@c).any() and abs(c).sum() == 22 and c.sum() == 2
    assert isclose(mix(z.T), 1/11)
    assert all(isclose(mix(z[:, [i, j]].T), 0, abs_tol=1e-10)
               for i, j in combinations(range(3), 2))
    print("F6  common weights, three points:", f"{mix(z.T):.10f}", "dual 1/11")
    q = [2, 3, 5]
    books = [[1, 2, 2], [1, 1, 2]]
    pair = [min(err([q[i], q[j]], [y[i], y[j]]) for y in books)
            for i, j in combinations(range(3), 2)]
    assert max(pair) < .15 < min(err(q, y) for y in books)
    print("G3  individual vs equal mean:",
          *(f"{err(q, y):.8f}" for y in books+[np.mean(books, axis=0)]))
    print("G3  pairwise minima:", *(f"{x:.8f}" for x in pair))

    # Test G2-G4 for a set of small integer problems. Square quantities
    # permit exact arithmetic in K and in the signed terms of the DP.
    q, r = (1, 4, 9), (1, 2, 3)
    count = passed = 0
    for _ in range(80):
        x = [0]+sorted(rng.sample(range(1, 11), 4))
        lo = [rng.randrange(2) for _ in x]
        hi = [l+rng.randint(1, 3) for l in lo]
        if sum(hi) < 9:
            hi[-1] += 9-sum(hi)
        total = rng.randint(9, sum(hi))
        A, B = [0]*4+[total], [total]*5
        books = []
        for d in product(*(range(a, b+1) for a, b in zip(lo, hi))):
            if sum(d) == total:
                S = list(accumulate(d))
                books.append([next(p for p, s in zip(x, S) if s >= v) for v in q])
        assert books
        eps = rng.choice([F(0), F(3, 20), F(1, 3)])
        pts = sorted(set(F(p)/((1+h*eps)*v)
                         for p in x[1:] for v in r for h in (-1, 1)))
        tests = pts+[pts[0]/2, 2*pts[-1]]+[(a+b)/2 for a,b in zip(pts, pts[1:])]
        for K in tests:
            count += 1
            bands = [[j for j,p in enumerate(x) if (1-eps)*K*v <= p <= (1+eps)*K*v]
                     for v in r]
            brute = any(all(x.index(p) in b for b, p in zip(bands, y)) for y in books)
            ok = all(bands)
            if ok:
                a, b = A.copy(), B.copy()
                for v, band in zip(q, bands):
                    i, j = min(band)-1, max(band)
                    assert i >= 0
                    b[i], a[j] = min(b[i], v-1), max(a[j], v)
                left = right = 0
                for j, (l, u) in enumerate(zip(lo, hi)):
                    left, right = max(a[j], left+l), min(b[j], right+u)
                    if left > right:
                        ok = False
                        break
            assert ok == brute
            passed += ok
        c = [rng.randint(-5, 5) for v in q]
        w = [F(t, v) for t, v in zip(c, r)]
        V = {0: F(0)}
        for j, (l, u) in enumerate(zip(lo, hi)):
            Vnext = {}
            for t in range(A[j], B[j]+1):
                prev = [v for s, v in V.items() if l <= t-s <= u]
                if prev:
                    dx = x[j+1]-x[j] if j+1 < len(x) else 0
                    Vnext[t] = max(prev)+dx*sum(ww for v,ww in zip(q,w) if v>t)
            V = Vnext
        brute = max(sum(p*ww for p, ww in zip(y, w)) for y in books)
        assert V[total] == brute
    print(f"G3  {count} exact tests vs enumeration ({passed} feasible)")
    print("G4  80 signed maxima vs enumeration")


def auctions():
    pairs = 0
    for L in range(1, 33):
        for k in range(L+1):
            for j in range(1, L+1):
                pairs += 1
                A, B = min(2*k+2, 2*j), min(2*k+1, 2*(L+1))
                assert A != B and (B > A) == (k >= j)
                assert max(A, B) == (2*k+1 if B>A else 2*k+2)
            for alpha in (.25, .5, .8, 1., 1.5):
                mean = sum((j/L)**alpha-((j-1)/L)**alpha for j in range(1,k+1))
                assert abs(mean-(k/L)**alpha)<1e-13
        if L > 1:
            assert isclose(1/(sqrt(L)-sqrt(L-1)), sqrt(L)+sqrt(L-1))
    print(f"H2  {pairs} states x sizes, no ties, full test fills")
    print("H3  32 grids x 5 powers, telescoping weights")


def threshold(L, alpha, eps):
    return min((((1+eps)*L**alpha-(1-eps)*i**alpha)/(L-i),i)
               for i in range(L))


def odds():
    # Divide all increments by their common minimum. Optimize their
    # upper bound C, with a free scale multiplying the target band.
    n = 0
    for L,alpha,eps in product((2,4,8,16,32), (.25,.5,.8,1.), (0.,.05,.2,.5)):
        b, r = threshold(L,alpha,eps)
        C = max(1,(1-eps)/b)
        k = np.arange(1,L+1)**alpha
        t = np.tril(np.ones((L,L)))
        z = np.zeros(L)
        A = np.vstack([np.c_[t,-(1+eps)*k,z],
                       np.c_[-t,(1-eps)*k,z], np.c_[np.eye(L),z,z-1]])
        result = linprog(np.r_[z,0,1], A_ub=A, b_ub=np.zeros(3*L),
                         bounds=[(1,None)]*L+[(0,None),(1,None)])
        assert result.success and abs(C-result.fun)<1e-7
        h = np.cumsum(np.maximum(b,np.diff(np.r_[0,(1-eps)*k])))
        assert np.max(abs(h/k-1)) <= eps+1.e-12
        n += 1
        if L == 16 and alpha == .5 and eps in (0.,.05):
            print(f"H4  L=16 eps={eps:.2f} minimum ratio={C:.9f} r={r}")
    print(f"H4  {n} thresholds vs LP and constructed distributions")


def averaging():
    rng, w = Random(5018), 10
    gap = 0
    for delta in (1/3, .5, 2/3, .99, 1):
        for i in range(30):
            H = 10 if i==0 else rng.uniform(1.1, 10)
            q = np.array([1., *sorted(rng.uniform(1, H) for _ in range(i%7)), H])
            x = np.unique(np.r_[0, abs(w-q), w+q])
            Q = q[:,None]
            Z = np.maximum(0, np.minimum(np.minimum(2*w,2*Q), w+Q-x))/(2*w)/Q**delta
            R = max(q**delta+(H-q)/2)/H**delta
            exact = (R-1)/(R+1)
            gap = max(gap, abs(mix(Z)-exact))
            if delta == .5:
                assert abs(exact-((sqrt(H)-1)/(sqrt(H)+1))**2) < 1e-12
    assert gap < 1e-7
    print("FA5 150 grids vs kernel LP; max absolute gap < 1e-7")
    print("FA7 5% H limit:", f"{((1+sqrt(.05))/(1-sqrt(.05)))**2:.8f}")
    ratio = lambda x: erf(2*x/sqrt(2))/erf(x/sqrt(2))
    root = brentq(lambda x:ratio(x)-sqrt(2)*1.05/.95, .01, 2.)
    print("FA8 Gaussian z threshold:", f"{root:.10f}",
          "ratio at z=.5:", f"{ratio(.5):.8f}")


def v2():
    a = 3/997
    def upper(q, n):
        z = -log1p(-q)
        return 2*z+n*log1p(-a*expm1(-z/n))
    left, right = upper(.02, 1), 2*(upper(.01, 100)+100/10**9)
    assert left>right
    print("U1  integer sufficient condition:", f"{left:.12f} > {right:.12f}")


# Fixed v3-core example only. These are the negative even tick bit masks used.
def ceildiv(n, d):
    return -(-n//d)


def tick(n):
    assert -30 <= n < 0 and n % 2 == 0
    r = 1 << 128
    for bit, m in [(2, 0xfff97272373d413259a46990580e213a),
                   (4, 0xfff2e50f5f656932ef12357cf3c7fdcc),
                   (8, 0xffe5caca7e10e4e61c3624eaa0941cd0),
                   (16,0xffcb9843d60f6159c9db58835c926644)]:
        if -n & bit:
            r = r*m >> 128
    return ceildiv(r, 1<<32)


W, S, L = 1<<96, (1<<96)-(1<<82), 1<<60
T, U, L2 = tick(-10), tick(-20), 2784262785602925479
Q = (S-T)*L//W


def exact(pool, volume):
    # In these snapshots the two possible initialized ticks lie in one
    # bitmap word. No word edge or price protection intervenes.
    assert 1 <= volume <= 2*Q and pool in ("A", "B")
    steps = [(U,L)] if pool=="A" else [(T,L), (U,L2)]
    p, cost, fee = S, 0, 500
    for target, liquidity in steps:
        cap = (p-target)*liquidity//W
        new = target if volume>=cap else p-ceildiv(volume*W,liquidity)
        received = min(volume, (p-new)*liquidity//W)
        assert received == min(cap, volume)
        base = ceildiv(ceildiv(liquidity*W*(p-new),p),new)
        assert base == ceildiv(liquidity*W*(p-new),p*new)
        cost += base+ceildiv(base*fee, 10**6-fee)
        volume -= received
        p = new
        if not volume:
            return p, cost
    raise ValueError("unfilled")


def v3():
    assert tick(-2) <= S < ceildiv(0xfffcb933bd6fad37aa2d162d1a594001,1<<32)
    assert tick(-30)<U<T<S and W%L == 0 and L+L2 < ((1<<128)-1)//177455
    assert (T,U,Q) == (79188560314459151373725315960,79148977909814923576066331265,505919110244252)
    assert (S-U)*L//W == 1081918907161969 > 2*Q
    assert (T-U)*L2//W == 1391018202596304
    assert (T-U-Q)*L2//W == 1391018202578524 > Q
    getcontext().prec = 75
    checks = [(79188560314459151382253404160,506456244698906),
              (79153793817932423687661682688,1013357388079806),
              (T,506456244698906),
              (79174164029132648428025742947,1013226970746389)]
    results = [exact(pool,q) for pool in "AB" for q in (Q,2*Q)]
    assert results==checks
    for pool in "AB":
        for q in (1<<47, Q):
            end = [exact(pool,m*q) for m in (1,2)]
            j1,j2 = [2*(D(S)/p).ln() for p,cost in end]
            ratio, target = j2/j1,D(2).sqrt()
            e = abs(ratio-target)/(ratio+target)
            print(f"V5  pool {pool}, q={q}, ratio={ratio:.20f} two-point e={e:.12E}")
            if q==Q:
                print("    (end sqrtPriceX96, gross input)",end)
    # Rational certificates for every q and split, independent of log evaluation.
    x, beta, eta = F(S-T,S), F(Q*W,L2*T), F(Q,T)
    def lower(t):
        return t+t*t/2
    def upper(t):
        return lower(t)+t**3/(3*(1-t))
    kmin, kmax = beta/upper(x),beta/lower(x)
    assert 0 < x < 1 and 0 < beta < beta+eta < 1
    assert F(".414175")<kmin<=kmax<F(".414177")
    A, B, C = F(".98515"),F("1.000001"),F(".98518")
    assert 4*kmin*(1-kmin)>A*A
    assert (1+upper(beta+eta)/lower(x))**2<2*B*B
    u = F(414*Q//1000,Q)
    assert (1+upper((beta+eta)*u)/lower(x))**2 < (1+u)*C*C
    lo, hi = (1-C)/(1+C), (B-A)/(B+A)
    assert F(".007465")<lo<hi<F(".007482")
    print(f"V8  exact certificates, pool B, whole window: {lo} < e* <= {hi}")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable checks")
    grid()
    auctions()
    odds()
    averaging()
    v2()
    v3()
    print("All checks passed.")
