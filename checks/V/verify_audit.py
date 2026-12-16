"""GPC V, audit 23. Derived examples only. Requires NumPy and SciPy."""
from fractions import Fraction as F
from itertools import product
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar

def finance():
    # m=2, b=1. Work with normalized quantities and costs.
    X = [F(1,20), F(1,10), F(1,5), F(9,20)]
    n = len(X)
    def price(u):
        if not u:
            return F(2)
        p = min((n*abs(u)+sum(X[:i]))/i for i in range(1,n+1))
        assert p < 1 and sum(max(p-x,F(0)) for x in X)==n*abs(u)
        return 2+(p if u>0 else -p)
    def potential(u):
        p=abs(price(u)-2)
        y=[max(p-x,F(0)) for x in X]
        area=sum(z*z for z in y)/(2*n)
        g=sum(x*z+z*z/2 for x,z in zip(X,y))/n
        assert g+area==p*abs(u)
        return g
    grid=[F(i,20) for i in range(-6,7)]
    P={u:price(u) for u in grid}
    G={u:potential(u) for u in grid}
    for x,y in product(grid,repeat=2):
        excess=(P[y]-2)*(y-x)-G[y]+G[x]
        assert excess >= (y-x)**2/2
    for x,y,z in product(grid,repeat=3):
        cost=P[y]*(y-x)+P[z]*(z-y)+P[x]*(x-z)
        assert cost >= ((x-y)**2+(y-z)**2+(z-x)**2)/2
    print("exact uniform-price tests:",len(grid)**2,"steps,",len(grid)**3,"closed paths")
    # Identical X, common sign revealed at first child. No short position needed.
    h=F(1,50)
    def linear(u):
        assert 0 <= u < F(4,5)
        return F(2) if u==0 else F(11,5)+u
    lead=h*(linear(3*h)-linear(2*h))
    assert lead==h*h
    # Two background buys observed, sell from existing inventory, wait two signs.
    gains=[h*(linear(h)-linear(h*(2+i+j))) for i,j in product((-1,1),repeat=2)]
    mean=sum(gains)/4
    assert min(gains)<0<mean and mean==h*(F(1,20)-h)
    # Three equal sellers, two deterministic buys of 3h each.
    regular=linear(h)*h+linear(2*h)*h
    delayed=linear(2*h)*2*h
    assert delayed-regular==h*h and 2*F(3,2)*h==3*h
    print("revealed-task gain per capacity =",lead,"fair-flow conditional mean =",mean,
          "worst realization =",min(gains),"seller delay gain =",delayed-regular)
    # Sharp upper bound from the residual utility, with no new entries.
    for k in (2,3,5,17,36):
        y=F(1,9)
        a=F(y,k*k-1)
        delta=(k-1)*a
        assert a*(y-delta)-delta**2/2==y*y/(2*(k*k-1))
    # Fixed joint marginals for the small-dependence counterexample.
    for eps in (F(1,5),F(1,100),F(1,1000000)):
        old=[eps/2,eps/2,(1-eps)/2,(1-eps)/2]
        new=[0,eps,F(1,2),F(1,2)-eps]
        assert sum(abs(a-b) for a,b in zip(old,new))/2==eps
        assert new[0]+new[2]==old[0]+old[2] and sum(new[:2])==eps

def next_value(f):
    # R=0 with probability 1/2, so its contribution is independent of f.
    # Direct integration of the optimal second-period loss for R=1.
    def cost(l):
        t=max(l-f,0)/2
        return (f*t + (t*t+(l-t)**2)/2)*2*(1-l)
    return quad(cost,0.,1.,points=[f],epsabs=1e-13)[0]/2

def targets(L,z,beta):
    lo=np.zeros_like(L)
    hi=np.maximum(0.,(L-z)/2)
    if beta==0:
        return hi
    for _ in range(45):
        f=(lo+hi)/2
        deriv=z+2*f-L+beta*(1-z-f)**3/12
        neg=deriv<0
        lo=np.where(neg,f,lo)
        hi=np.where(neg,hi,f)
    return lo

def optimality():
    count=0
    for beta,z,L in product((.05,.5,1.),(0.,.03,.2,.9),(.01,.05,.22,.51,.92)):
        def obj(f):
            return z*f+f*f/2+max(L-f,0)**2/2 + beta*next_value(z+f)
        f=float(targets(np.array([L]),np.array([z]),beta)[0])
        result=minimize_scalar(obj,bounds=(0,1-z),method="bounded",options={"xatol":1.e-12})
        assert result.success and obj(f)<=min(obj(0),obj(1-z),result.fun)+1e-11
        count+=1
    print("continuation cost checked by quadrature and direct minimization:",count)
    assert (2*F(1,12)-F(1,12)**2)/64==F(23,9216)

def hybrid(t,c):
    # Execute the target allocation and independently re-clear its reports.
    Q=len(t)/16
    assert t.sum()>Q
    a=Q/2
    def first(w):
        return np.minimum(w,np.maximum(0.,a-(np.cumsum(w)-w)))
    u=first(t)
    v=t-u
    c1=c-u
    ell=brentq(lambda e:np.minimum(v,e*c1).sum()-a,0,1,xtol=1e-15)
    filled=u+np.minimum(v,ell*c1)
    w=u+np.minimum(c1,v/ell)
    assert np.all(w<=c+1.e-10) and w.sum()>=Q
    prior=first(w)
    realized=prior+a*(w-prior)/(w.sum()-a)
    assert np.max(np.abs(realized-filled))<2.e-9
    assert abs(filled.sum()-Q)<1.e-7
    return filled

def impact(x,q):
    p=brentq(lambda p:np.maximum(p-x,0).mean()-q,0,1,xtol=1e-17)
    return p-x.min()

def sample():
    rng=np.random.default_rng(165523)
    n=2**19
    M=n//32
    # Absolute difference has the distribution of Y-A conditional on Y>A.
    def task():
        return abs(rng.random(n)-rng.random(n))
    x1=hybrid(task()/2,np.ones(n))
    assert x1.min()>0
    R=rng.integers(0,2,n)
    z=R*x1
    L=task()
    orig=np.maximum(0.,(L-z)/2)
    assert orig[M:].sum()>n/16
    buyer=hybrid(orig,1-z)
    print("two preparation rounds, n =",n,"forward-looking sellers =",M)
    for beta in (0.,.25,.5,1.):
        t=orig.copy()
        t[:M]=targets(L[:M],z[:M],beta)
        fill=hybrid(t,1-z)
        assert abs((fill-buyer).sum())<1e-7
        x=z+fill
        h=beta/12
        w=(2*h-h*h)/64
        expected=np.zeros(n,dtype=bool)
        expected[:M]=(R[:M]==0)&(L[:M]<=h)
        assert np.array_equal(x==0,expected)
        print("beta %.2f  atom %.8f  predicted %.8f  count %d"%(beta,np.mean(x==0),w,expected.sum()))
        assert abs(np.mean(x==0)-w)<=6*np.sqrt(w*(1-w)/n)
        if w:
            q=1.e-10
            assert abs(impact(x,q)*np.mean(x==0)/q-1)<.01
            for rel in (.01,1.,25.):
                q=2*w*w*rel
                s=2*q/(w+np.sqrt(w*w+4*q))
                print("  q/(2w^2)=%5.2f   actual / joint leading formula = %.5f"%(rel,impact(x,q)/s))
    print("All checks passed. Synthetic and conditional, no inference from transaction data.")

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    finance()
    optimality()
    sample()
