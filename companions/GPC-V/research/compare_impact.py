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

def checks():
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
