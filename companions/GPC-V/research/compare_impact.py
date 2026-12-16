"""Descriptive shape comparisons on the digitized GPC5 bins. No order data."""
import zipfile, csv, sys
import numpy as np
from scipy.optimize import minimize_scalar
from compare_e import SOURCE, bins, H, score

def shape(kind, x, b):
    if kind == 'flow':
        return H(x/b, .5)
    if kind == 'log':
        return np.log1p(x/b)/np.sqrt(x)
    if kind == 'depth':
        return np.sqrt(x)/(np.sqrt(x+b)+np.sqrt(b))
    raise ValueError(kind)

def fit(kind, x, y):
    def obj(t, full=False):
        b = np.exp(t)
        g = shape(kind, x, b)
        c = (g@y)/(g@g)
        return (c,b) if full else np.mean((c*g-y)**2)
    grid = np.linspace(-20,3,161)
    k = np.argmin([obj(t) for t in grid])
    sol = minimize_scalar(obj, bounds=(grid[max(0,k-1)],grid[min(len(grid)-1,k+1)]),
                          method='bounded',options={'xatol':1e-10})
    assert sol.success
    return obj(min((sol.x,grid[k]),key=obj),True)

def cv(kind, x, y, nf, xmax):
    folds = np.floor((np.log10(x)+5)*nf/(np.log10(xmax)+5)).astype(int).clip(0,nf-1)
    pred = np.empty_like(x)
    for i in np.unique(folds):
        tr = folds!=i
        c,b = fit(kind,x[tr],y[tr])
        pred[~tr] = c*shape(kind,x[~tr],b)
    return np.sqrt(np.mean((pred-y)**2))

def paired_v3_checks():
    """Exact integer checks of the two terminal prices. No RPC or execution."""
    B = 1 << 96
    S = 9 * B // 10
    # Choose price limits very close to S and an interior snapshot.
    lo, hi = S - B // 10**7, S + B // 10**7
    ceildiv = lambda a, b: -(-a // b)

    def pair(q, L, fee):
        net = q*(10**6-fee)//10**6
        n, k = ceildiv(B*q, L), B*net//L
        assert q < (S-lo)*L//B and net < ceildiv((hi-S)*L, B)
        assert lo < S-n < S and S+k < hi
        assert n*L//B >= q and ceildiv(k*L, B) <= net
        reverse_output = L*B*k//(S*(S+k))
        if not reverse_output:
            return None
        assert 1 <= k < n
        return n,k

    count = 0
    for L in (B//7, B-1, B, 2*B+1, 9*B, 23*B+7):
        for fee in (100, 500, 3000, 10000):
            for q in range(1,401):
                small, large = pair(q,L,fee), pair(4*q,L,fee)
                if small is None:
                    continue
                n,k = small
                n4,k4 = large
                assert n4 >= 4*n-3 and k4 >= 4*k
                # exp(J_S(4q)) > exp(3J_S(q)); no log-rounding error.
                assert (S+k4)*(S-n)**3 > (S-n4)*(S+k)**3
                count += 1
    assert pair(10,9*B,500) == (2,1) and pair(40,9*B,500) == (5,4)
    # Appendix C. Produce the near-boundary ratio at sufficient precision.
    from decimal import Decimal, localcontext
    with localcontext() as ctx:
        ctx.prec = 120
        small = (Decimal(S+1)/(S-2)).ln()
        large = (Decimal(S+4)/(S-5)).ln()
        assert Decimal('3.54e-57') < large/small-3 < Decimal('3.55e-57')
        assert [9*B**2*k//(S*(S+k)) for k in (1,4)] == [11,44]
        for price in (lo, S, hi):
            tick = 2*(Decimal(price)/B).ln()/Decimal('1.0001').ln()
            assert -2108 < tick < -2107
    return count


def checks():
    assert paired_v3_checks() == 9444
    # Different pool states and nonsymmetric background distribution.
    C=np.array([120.,90.,250.])
    B=np.array([16.,-24.,63.])
    pi=np.array([.1,.35,.55])
    P=lambda x:-2*np.log1p(-x/C)
    for q in (.05,.3,1.,4.,12.):
        J=lambda v: .5*pi@(P(B+v)-P(B-v))
        assert np.isclose(J(q),2*pi@np.arctanh(q/(C-B)),atol=1.e-14)
        assert J(4*q)>4*J(q)
    # Q96 integer token1 output. Strict interior, exact rational inequalities.
    W,S=1<<96,(1<<96)-(1<<82)
    T=79188560314459151373725315960
    for mult in (1,3,7,17,64):
        L=(mult*W)//5+1
        for q in range(1,101):
            n=(q*W+L-1)//L
            m=(4*q*W+L-1)//L
            assert T<S-m and 4*q<(S-T)*L//W and m>=4*n-3
            if n>=2:
                assert 2*m>=5*n
    # Check the large-argument limit of the Gaussian response.
    assert np.isclose(H(1000.,.5),1.,atol=1e-6)

def main():
    if not __debug__:
        raise ValueError('Assertions required')
    checks()
    csvout=csv.writer(sys.stdout,lineterminator='\n')
    csvout.writerow(['series','window','n','model','cv4','cv8','cv16'])
    with zipfile.ZipFile(SOURCE) as z:
        for name in ('tokyo','us_daily'):
            for variant in (('base','trim') if name=='tokyo' else ('base','trim','visible')):
                x,y=bins(z,name,variant)
                end=.01 if variant=='trim' else .1
                for kind in ('flow','depth','log'):
                    errors=[cv(kind,x,y,f,end) for f in (4,8,16)]
                    if kind=='flow':
                        assert abs(score(x,y,.5,8,end)-errors[1])<1e-7
                    csvout.writerow([name,variant,len(x),kind,*[f'{r:.6f}' for r in errors]])
if __name__=='__main__':
    main()
