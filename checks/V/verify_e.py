"""GPC5 E. Independent arithmetic and equilibrium tests. Keep Python assertions on."""
from itertools import product
from math import ceil, sqrt, log, exp, comb, log1p
import numpy as np
from scipy.stats import binom
from scipy.integrate import quad
from scipy.optimize import brentq
from verify_cd import next_state
from compare_e import H

assert __debug__
rng = np.random.default_rng(161217)


def inverse(state):
    t = np.sort(state)
    sums = t.cumsum()
    n = len(t)
    threshold = (np.arange(1,n+1)*t - sums)/n
    def price(u):
        x = np.abs(u)
        assert np.max(x) < 1-t.mean()
        j = np.maximum(0, np.searchsorted(threshold,x,side="right")-1)
        return np.sign(u)*(n*x+sums[j])/(j+1)
    return price


def clearing():
    X = np.array([.009,.016,.03,.053,.15,.31,.42,.91])
    f = inverse(X)
    count = 0
    for signs in product([-1,1],repeat=7):
        u=0.
        old=np.zeros((2,len(X)))
        for sign in signs:
            u=round(u+sign*.004,6)
            p=f(u)
            y=np.maximum(np.array([[p],[-p]])-X,0)
            dy=y-old
            assert abs((dy[0]-dy[1]).mean()-.004*sign)<1e-12
            assert abs(np.sum(abs(dy))/len(X)-.004)<1e-12
            assert abs((y[0]-y[1]).mean()-u)<1e-12
            assert np.max(y+X)<=1.
            old=y
            count+=1
    for p in np.linspace(0,1,101):
        assert np.allclose(np.maximum(p-X,0)+np.minimum(p,X),p)
    print("settled steps",count,"reversal prices",101)


def lattice():
    # Test non-odd prices as well, including the jump and arbitrary price at zero.
    err=[]
    for r in range(1,19):
        for k in range(1,11):
            i=np.arange(-r-k,r+k+1)
            price=rng.normal(size=len(i))
            def P(u):
                return price[u+r+k]
            s=2*np.arange(r+1)-r
            p=np.array([comb(r,j)/2**r for j in range(r+1)])
            lhs=p@(P(s+k)-P(s-k))/2
            t=2*np.arange(r+2)-r-1
            pt=np.array([comb(r+1,j)/2**(r+1) for j in range(r+2)])
            rhs=sum((pt*t)@P(t+k-1-2*j) for j in range(k))/(r+1)
            err.append(abs(lhs-rhs))
    assert max(err)<1e-13
    print("E7 tests",len(err),"max absolute error",f"{max(err):.2g}")


def sample():
    # No estimate of exponent from these states. The target is the population identity.
    N,r,chi=131072,4096,2.**-20
    x=np.zeros(N)
    for _ in range(32):
        v,L=rng.uniform(size=(2,N))
        x=next_state(x*(v>.5),L,.1)[0]
    assert np.maximum(.1-x,0).mean() > (r+1024)*chi
    price=inverse(x)
    grid=np.arange(r+1)
    s=2*grid-r
    prob=binom.pmf(grid,r,.5)
    s1=2*np.arange(r+2)-r-1
    prob1=binom.pmf(np.arange(r+2),r+1,.5)
    print("reset N",N,"r",r,"chi",chi,"seed 161217")
    print("k z finite exact_population_binomial Gaussian_leading (all divided by sqrt(2q))")
    for k in [1,64,1024]:
        u=(s+k)*chi
        q=k*chi
        val=prob@price(u)
        exact=prob@(np.sign(u)*(np.sqrt(u*u+8*abs(u))-abs(u))/2)
        z=k/sqrt(r)
        leading=H(z,.5)
        assert abs(val/exact-1)<.10
        assert abs(exact/np.sqrt(2*q)-leading)<.025
        if k==1:
            weighted=(prob1*s1)@price(chi*s1)/(r+1)
            assert abs(weighted-val)<1e-14
        print(k,z,*(f"{v:.8f}" for v in [val/sqrt(2*q),exact/sqrt(2*q),leading]))


def R(v,d=.5):
    return ((1+v)**(1+d)-abs(1-v)**(1+d))/(2*(1+d)*v)


def mixture(q,theta):
    """Population inverse of the hybrid. q is nonnegative."""
    x=np.asarray(q)
    lam=1-1/np.sqrt(1+theta)
    r=(1+theta)/2
    t=np.maximum(x-lam**2/2,0.)
    slope=(1-r)*lam+r
    return np.where(x<=lam**2/2,np.sqrt(2*x),
                    lam+2*t/(slope+np.sqrt(slope**2+2*(1-r)*t)))


def window():
    v=brentq(lambda v:R(v)-.95,.01,1.)
    print("5pct v and qstar/w at empty-window boundary",round(v,8),round(1+1/v,8))
    print("W6 maximum relative error bound",round(1-sqrt(.95)*R(.5),9))
    count=0
    for th in [0,.003,.03,.2,1]:
        lam=1-(1+th)**(-.5)
        r=(1+th)/2
        for w in [1.e-6,.0001,.0005]:
            for q in np.geomspace(1e-7,.004,18):
                top,bot=q+w,abs(q-w)
                knot=lam**2/2
                J=quad(lambda x:mixture(x,th),bot,top,epsabs=1.e-18,
                       points=[knot] if bot<knot<top else None)[0]/(2*w)
                assert J<=lam*min(1.,q/w)+2*q+1e-14
                if top<=knot:
                    assert abs(J/sqrt(2*q)-R(w/q))<2e-9
                p=mixture(q,th)
                D=p*p/2 if p<=lam else (1-r)*p*p/2+r*(p-lam+lam*lam/2)
                assert abs(q-D)<2e-15
                assert top<1/190
                J0=quad(lambda t:(sqrt(t*t+8*t)-t)/2,bot,top,epsabs=1.e-18)[0]/(2*w)
                ratio=J0/sqrt(2*q)
                assert sqrt(.95)*R(w/q)-1e-8<=ratio<=R(w/q)+1.e-8
                count+=1
    print("W2-W6 pairs",count)


def fixed():
    # F6, F7 with uniform L, rho=kappa=1/2, tau=2^-5 and J0=5.
    ell=log(2.)
    def bounds(x):
        j=ceil(x/ell-5.-1.e-10)
        common=-j*x+ell*j*(j-1)/2
        return common-25*ell, common+log1p(j)
    print("m bounds for p_star(D(2^-m))/2^-m")
    for m in (12,50,500,5000,50000):
        x=m*ell
        # Integrate a subinterval of relative width 1/m for the lower bound.
        loglo=-x-log(m)+bounds(x-log1p(-1/m))[0]
        loghi=-x+bounds(x)[1]
        a,b=[exp(x+1.5*ell-sqrt(-2*ell*l)) for l in [loglo,loghi]]
        print(m,round(a,8),round(b,8))
        assert a<b
    assert a>.999 and b<1.001


if __name__=='__main__':
    clearing()
    lattice()
    sample()
    window()
    fixed()
