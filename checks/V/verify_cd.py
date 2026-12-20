"""Finite deterministic and seeded checks for GPC5 notes 15-16. Keep assertions on."""
import numpy as np
from itertools import product

assert __debug__
rng = np.random.default_rng(251216)
eps = 2e-10


def cap(t, C, q):
    """Compute the common ratio from the actually available quantity."""
    if t.sum() <= q:
        return 1.
    assert np.all(C > 0.)
    order = np.argsort(t / C)
    a, h = t[order], C[order]
    rem = np.cumsum(h[::-1])[::-1]
    prev = np.r_[0., a.cumsum()[:-1]]
    j = np.searchsorted(prev + rem * (a/h), q)
    ans = (q-prev[j])/rem[j]
    assert abs(np.minimum(ans*C, t).mean() - q/len(t)) < eps
    return ans


def hybrid(w, Q, theta):
    if w.sum() <= Q:
        return w.copy()
    K = (1-theta)*Q
    fifo = np.clip(K-np.r_[0., w.cumsum()[:-1]], 0., w)
    return fifo + theta*Q/(w.sum()-K)*(w-fifo)


def equilibrium(t, Q, theta):
    if theta == 0.:
        return t.copy(), hybrid(t, Q, 0.), 0.
    K = (1-theta)*Q
    j = np.searchsorted(t.cumsum(), K)
    u = K-t[:j].sum()
    a = t[j:].copy()
    C = np.ones_like(a)
    a[0] -= u
    C[0] -= u
    ell = cap(a, C, theta*Q)
    w, f = t.copy(), t.copy()
    w[j:] = np.minimum(a/ell, C)
    f[j:] = np.minimum(a, ell*C)
    w[j] += u
    f[j] += u
    assert max(abs(hybrid(w, Q, theta)-f)) < eps
    assert np.all(f <= t + eps)
    return w, f, ell


def price(x, q):
    a = np.sort(x)
    p = np.min((len(x)*q + a.cumsum())/np.arange(1, len(a)+1))
    assert p <= 1 and abs(np.maximum(p-x, 0.).mean()-q) < eps
    return p-a[0]


def check_c():
    trials = 0
    for n, theta in product([13, 31], [0., .03, .35, .85, 1.]):
        Q = .18*n
        t = rng.permutation((np.arange(n)+.5)/n)
        w, f, ell = equilibrium(t, Q, theta)
        for i, z in product(range(n), np.linspace(0., 1., 33)):
            w2 = w.copy()
            w2[i] = z
            trial = hybrid(w2, Q, theta)[i]
            assert abs(f[i]-t[i]) <= abs(trial-t[i])+eps
            if z == 1.:
                assert trial+eps >= theta*Q/(n-(1-theta)*Q)
                assert abs(min(t[i], trial)-f[i]) < eps
            trials += 1
        for p in np.linspace(0., ell, 21):
            assert abs(np.maximum(p-t, 0.).mean()-np.maximum(p-f, 0.).mean()) < eps
    print("hybrid_unilateral_deviations", trials)
    assert np.allclose(hybrid(np.ones(3), 1.2, .5), [.7,.25,.25])
    print("hybrid N theta cap qstar I_low/sqrt(2q_low) I_mid/theta I_high/q_high")
    for n in [2**12, 2**16, 2**20]:
        # Alternating small and large orders keep the early mean at 1/2.
        low = (np.arange(n//2)+.5)/n
        t = np.column_stack([low, 1.-low]).ravel()
        theta = n**(-.5)
        _, f, ell = equilibrium(t, n*.25, theta)
        qstar = np.maximum(ell-t, 0.).mean()
        q1, q2, q3 = theta**2.5, theta**1.5, theta**.5
        ratios = (price(f, q1)/np.sqrt(2*q1), price(f, q2)/theta, price(f, q3)/q3)
        print("hybrid", n, *(f"{v:.7g}" for v in (theta, ell, qstar, *ratios)))
    assert np.allclose(ratios, [1., .5, 2.], atol=.13, rtol=0.)
    n = 2**14
    t = (np.arange(n)+.5)/n
    _, f, ell = equilibrium(t, n*.25, n**(-4/3))
    assert ell < t.min() and abs(f.min()-ell)<eps
    q = n**(-5/3)
    print("thin_grid_adjusted_slope", round(price(f,q)/q, 7))


def next_state(z, L, d):
    C = 1-z
    t = np.maximum(.5*(L-z), 0.)
    ell = cap(t, C, len(z)*d)
    f = np.minimum(t, ell*C)
    x = z+f
    assert np.allclose(x, np.minimum(z+ell*C, np.maximum(z, .5*(z+L))))
    assert abs(f.mean()-min(d, t.mean())) < eps
    return x, f, ell


def check_d():
    count = 0
    for n in [13, 64, 131]:
        for _ in range(70):
            z1 = rng.uniform(size=n)
            z2 = rng.uniform(size=n)
            L = rng.uniform(size=n)
            d = rng.uniform(.02,.3)
            x1, _, _ = next_state(z1, L, d)
            x2, _, _ = next_state(z2, L, d)
            assert abs(x1-x2).mean() <= abs(z1-z2).mean()+eps
            xmax, _, _ = next_state(np.maximum(z1,z2), L, d)
            assert np.min(xmax-np.maximum(x1,x2)) > -eps
            assert np.min(xmax-x1-.5*np.maximum(z2-z1,0.)) > -eps
            for u in [.1*d, .5*d, .97*d]:
                assert np.array_equal(x1<=u, (z1<=u)&(L<=2*u-z1))
            count += 1
    print("inventory_pairs", count)
    # An explicit block with some forced resetting accounts.
    n, a0, J = 1024, .25, 5
    high, low = np.ones(n), np.zeros(n)
    for j in range(J):
        U, L = rng.uniform(size=(2,n))
        U[:200] = a0
        if j < J-1:
            L[:200] = .10
        zh, zl = np.maximum(high-U, 0.), np.maximum(low-U, 0.)
        if j == J-1:
            assert not zh[:200].any()
        high = next_state(zh, L, .1)[0]
        low = next_state(zl, L, .1)[0]
    assert (high-low).sum() <= n-200*.5**(J-1)+eps


def matched_markets():
    n = 2**15
    state = {kind: np.zeros(n) for kind in ["reset","uniform","half","amount"]}
    observations = {kind: [] for kind in state}
    for j in range(56):
        L, V = rng.uniform(size=(2,n))
        for kind,x in state.items():
            if kind=="reset":
                z = (V>.5)*x
            elif kind=="uniform":
                z = V*x
            elif kind=="half":
                z = x/2
            else:
                z = np.maximum(x-.35*V,0.)
            y, f, ell = next_state(z, L, .1)
            state[kind] = y
            # Check the exact event identity, including in the no-reset economy.
            for u in [.002,.01,.04]:
                assert np.array_equal(y<=u,(z<=u)&(L<=2*u-z))
            if j >= 32:
                observations[kind].append([x.mean(), z.mean(), f.mean(), (z==0).mean(),
                                           (y<=.01).mean()/.01, (1/x).mean()])
    print("state mean_X mean_Z mean_fill reset_frequency H(.01)/.01")
    for kind,rows in observations.items():
        result = np.mean(rows, axis=0)
        print(kind, *(f"{v:.6f}" for v in result[:5]))
        if kind!="amount":
            assert np.allclose(result[:3], [.2,.1,.1], rtol=0., atol=.003)
        if kind=="reset":
            assert abs(result[4]-1)<.06
        if kind=="uniform":
            print("uniform_negative_moment", f"{result[5]:.6f}")
        if kind=="amount":
            assert result[3]>0


def exact_windows():
    """Check (D10) by quadrature, with M factored out in the uniform case."""
    nodes, weights = np.polynomial.legendre.leggauss(24)
    residuals = []
    for uniform in (False, True):
        if uniform:
            def H(v):
                return (3-v)*v**2*np.exp(-v)/2
            def G(v):
                return (v-v**2/2)*np.exp(-v)
            def D(v):
                return v**3*np.exp(-v)/2
        else:
            def H(v):
                return v*(4-v)/(2-v)**2
            def G(v):
                return (1+H(v))/2
            def D(v):
                return v**2/(2-v)
        for p in (.0001, .003, .02, .05, .099):
            v = p*(1+nodes)/2
            quad = lambda y: p*np.dot(weights,y)/2
            residuals += [H(p)-p*G(p)-quad(G(v)), D(p)-quad(H(v))]
            if uniform:
                residuals.append(G(p)-p+p*quad(H(v)/v**2))
                assert abs(p/(2*D(p))**(1/3)-np.exp(p/3)) < 1e-13
            else:
                q = D(p)
                assert abs((np.sqrt(q*q+8*q)-q)/2-p) < 1e-13
    assert max(abs(np.array(residuals))) < 1e-13
    print("exact_windows 10 integral_identities", len(residuals), "tolerance 1e-13")


def geometric_bounds():
    # Fixed r=1/2, kappa=1/2, d=1/10, u=2^-m, L uniform.
    print("m lower_upper_negative_log_ratios_converging_to_one")
    for m in [12,32,100,500,2000]:
        leading = m*m*np.log(2)/2
        # Sufficient event uses L <= u r^-j until u r^-j>=1.
        sufficient = sum(k*np.log(2) for k in range(1,m+1))
        # Necessary event uses L <= 2 u r^-j while u r^-j<d.
        necessary = sum((k-1)*np.log(2) for k in range(4,m+1))
        assert 0 < necessary < sufficient
        print(m, f"{necessary/leading:.7f}", f"{sufficient/leading:.7f}")


def check_rule_limits():
    from itertools import combinations_with_replacement
    cases = 0
    for seq in combinations_with_replacement(range(5), 7):
        sells = 2*np.bincount(seq, minlength=5)
        cum = np.cumsum(sells)
        for k, p in enumerate(seq):
            Q = 1+2*k
            admissible = (cum-sells < Q) & (Q < cum)
            assert np.flatnonzero(admissible).tolist()==[p]
        cases += 1
    print("auction_sequences", cases)
    # Compare the two sharp conditions using actual finite equal-log partitions.
    for h, a in [(2., 3/997), (2.,1.), (2.,3.)]:
        q = np.geomspace(1e-5, .99/h, 300)
        z = -np.log1p(-q)
        large = -2*np.log1p(-h*q)+np.log1p(a*h*q)
        small = 2*z+4096*np.log1p(-a*np.expm1(-z/4096))
        for logscale in (True,False):
            diff = large-h*small if logscale else np.expm1(large)-h*np.expm1(small)
            condition = 2*(h-1)>=a*(1+h*a) if logscale else h*(6+4*a)>=(3+a)*(2+a)
            if condition:
                assert diff.min()>0.
            else:
                assert diff[0]<0.
    print("reserve_rule_grids 6 quantities_per_grid 300")

if __name__=="__main__":
    check_c()
    check_d()
    matched_markets()
    exact_windows()
    geometric_bounds()
    check_rule_limits()
