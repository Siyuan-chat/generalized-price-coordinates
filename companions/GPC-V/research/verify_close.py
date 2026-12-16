"""Independent checks for the joint GPC5 example. Python 3 and NumPy only."""
import numpy as np

N, burn, keep, seed = 65536, 28, 32, 25121619
m, d = 2.0, 1/16
pgrid = np.array([.004, .01, .02])
rng = np.random.default_rng(seed)


def stationary_mu(M, floor):
    """Round each unrestricted state down or up. Monotonicity brackets mu.

    With R=1 the map is max(x,(x+L)/2), with R=0 it is L/2.
    The event of crossing grid bin j only depends on masses i<=j.
    Solve its triangular stationary equations, moving mass j to the left.
    The original mean fill is half the mean *unrounded* post-trade shortage.
    """
    F = 1-np.maximum(1-np.arange(2*M+3)/M, 0.)**2
    mass = np.zeros(M+1)
    prev = 0.
    for j in range(M+1):
        t = 2*(j+floor)  # floor uses X'<(j+1)/M, ceil uses X'<=j/M
        rhs = F[t] + (mass[:j] @ F[t-j+1:t+1][::-1])
        mass[j] = (rhs-2*prev)/(2-F[t-j])
        prev += mass[j]
    assert abs(prev-1) < 1e-11 and mass.min() > -1e-11
    return (mass @ np.arange(M+1))/(2*M)


def advance(x, R, L, rule):
    z = R*x
    t = .5*np.maximum(L-z, 0.)
    quota = len(x)*d
    if rule == "free" or t.sum() <= quota:
        return z+t, t.mean()
    if rule == "fifo":
        left = np.r_[quota, quota-t.cumsum()[:-1]]
        f = np.minimum(t, np.maximum(left, 0.))
    else:
        # Solve the equilibrium fill equation by slopes of the active pieces.
        C = 1-z
        lam = 0.
        for _ in range(30):
            f = np.minimum(t, lam*C)
            gap = quota-f.sum()
            if abs(gap) < 1e-9:
                break
            lam += gap / np.sum(C, where=(f < t))
        assert 0 < lam <= .5
    assert abs(f.mean()-d) < 1e-11
    return z+f, f.mean()


def dynamics():
    # Both extreme starts and all three rules see exactly the same innovations.
    states = {(s, rule): np.full(N, float(s)) for s in [0, 1]
              for rule in ["pro", "fifo", "free"]}
    records = [[], []]
    for j in range(burn+keep):
        x, y = rng.uniform(0, m, size=(2, N))
        # Sorting is the conditional law of (cash, obligation) given Y>X.
        L = (np.maximum(x,y)-np.minimum(x,y))/m
        R = rng.integers(2, size=N)
        for key, old in states.items():
            states[key], fill = advance(old, R, L, key[1])
            if j >= burn and key[1] == "free":
                prop = states[key[0], "pro"]
                zero = np.mean(states[key[0], "fifo"] == 0.)
                H = np.array([np.mean(prop <= p) for p in pgrid])
                D = np.array([np.maximum(p-prop, 0.).mean() for p in pgrid])
                records[key[0]].append(np.r_[fill, zero, H/(2*pgrid), D/pgrid**2])
    lower, upper = stationary_mu(4096, 1), stationary_mu(4096, 0)
    assert 0 < lower < upper and upper-lower < .0003
    print(f"mu_grid {lower:.8f} {upper:.8f}  FIFO_zero_limit {1-d/lower:.8f} {1-d/upper:.8f}")
    print("start mu_sim FIFO_zero_sim H/(2p)[.004,.01,.02] D/p^2[.004,.01,.02]")
    for s in [0, 1]:
        row = np.mean(records[s], axis=0)
        print(s, *(f"{v:.7f}" for v in row))
        assert lower-.001 < row[0] < upper+.001
        assert 1-d/lower-.004 < row[1] < 1-d/upper+.004
        assert np.max(abs(row[2:]-1)) < .05
    return states[0, "pro"], states[0, "fifo"]


def price_map(x):
    """Interpolate the finite forward depth at its breakpoints, with midpoint 0."""
    u = np.r_[np.sort(x), 1.]
    depth = np.r_[0., np.cumsum(np.diff(u)*np.arange(1, len(u))/len(x))]
    def price(y):
        assert np.max(abs(y)) < depth[-1]
        return np.sign(y)*np.interp(np.abs(y), depth, u)
    return price


def pmf(r):
    # Convolve signs independently of the difference identity used in E7.
    v = np.array([1.])
    for _ in range(r):
        v = np.convolve(v, [.5,.5])
    return np.arange(-r, r+1, 2), v


def exchange(price):
    errs = []
    for r in (0,1,2,5,16,63,128):
        s, w = pmf(r)
        t, v = pmf(r+1)
        for k in (1,2,5,11):
            P = lambda j: price(j*.00002)
            lhs = .5*(w @ (P(s+k)-P(s-k)))
            rhs = sum(v @ (t*P(t+k-1-2*j)) for j in range(k))/(r+1)
            errs.append(abs(rhs-lhs))
    assert max(errs) < 2e-13
    return max(errs)


def fourfold(prop, fifo):
    print("r k e_half_pro e_half_FIFO e_half_pure_root")
    for r in (256, 4096, 65536):
        # Centered recurrence for exact binomial weights, up to machine precision.
        j = np.arange(1, r//2+1)
        wing = np.cumprod((r//2+1-j)/(r//2+j))
        w = np.r_[wing[::-1], 1., wing]
        w /= w.sum()
        s = np.arange(-r, r+1, 2)
        chi = .001/r
        for k in (1, int(r**.75)):
            errors = []
            for P in (prop, fifo, lambda x: np.sign(x)*np.sqrt(abs(x))):
                z = []
                for l in (k, 4*k):
                    impact = .5*np.sum(w*(P((s+l)*chi)-P((s-l)*chi)))
                    z.append(impact/np.sqrt(l*chi))
                errors.append(abs(z[0]-z[1])/sum(z))
            print(r, k, *(f"{v:.8f}" for v in errors))
            assert abs(errors[1]-1/3) < .01
            if r == 65536:
                target = 1/3 if k == 1 else 0.
                assert abs(errors[0]-target) < .02 and abs(errors[2]-target) < .001


def cash(x):
    # Oscillating net clearing, no outside cash top-up for the two quote sides.
    X = x[:2048]
    P = price_map(X)
    side = np.array([[1.], [-1.]])
    init = m*np.stack([X, 1-X])
    bal, y = init.copy(), np.zeros_like(init)
    deficit = 0.
    for u in np.r_[rng.uniform(-.08, .08, 255), 0.]:
        p = P(u)
        new = np.maximum(side*p-X, 0.)
        assert abs(np.sum(side*new)/len(X)-u) < 1e-12
        bal += side*(m+p)*(new-y)
        y = new
        bound = init+side*m*y+.5*((X+y)**2-X**2)
        deficit = max(deficit, (bound-bal).max())
        assert min(bal.min(), bound.min()) >= -1e-12
    assert deficit < 1e-12
    return deficit


if __name__ == "__main__":
    assert __debug__
    print("seed N burn keep", seed, N, burn, keep)
    xpro, xfifo = dynamics()
    prop, fifo = price_map(xpro), price_map(xfifo)
    print("E7 56 cases including k=1 max_abs_error<2e-13", max(exchange(prop),exchange(fifo)) < 2e-13)
    fourfold(prop, fifo)
    print("cash 2 rules x 256 rounds x 4096 accounts max_deficit<1e-12", max(cash(xpro),cash(xfifo)) < 1e-12)
    print("Grid brackets ignore roundoff. Finite panels share shocks; no fitted exponents or statistical intervals.")
