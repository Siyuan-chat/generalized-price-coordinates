"""Independent checks of GPC V, Theorems S and W. Run with assertions on."""
from math import sqrt, log, isclose
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from plot_stability import transition, reference

def integral(fn, a=0., b=1., points=None):
    return quad(fn, a, b, epsabs=1e-28, epsrel=1e-11, points=points, limit=180)[0]

def direct(p, e, j):
    # Integrate individual optimal shortage events, without using fitted powers.
    if j == 1:
        h = e*2*p + (1-e)*integral(lambda u: 2*p-u,0,p)
        d = e*p*p + (1-e)*integral(lambda u: p*(p-u),0,p)
    elif j == 2:
        # L=X+z and X=e*z+z*z, so dL/dz=1+e+2z.
        z = brentq(lambda t:t*(e+t)-p,0,1,xtol=1.e-26)
        h = integral(lambda t: 1+e+2*t,0,z)
        d = integral(lambda t: (p-t*(e+t))*(1+e+2*t),0,z)
    else:
        # Conditional X|v is uniform on [0,k(v)].
        cut = sqrt(max(0.,p/(1-p)-e))
        k = lambda v:(e+v*v)/(1+e+v*v)
        h = integral(lambda v:min(1.,p/k(v)),points=[cut])
        d = integral(lambda v:p-k(v)/2 if k(v)<p else p*p/(2*k(v)),points=[cut])
    return h,d

def analytic():
    ne = 0
    for j in (1,2,3):
        for e in (1e-2,5e-3,1e-3,1e-4,1e-5):
            p,q,h = reference(e,j)
            assert p < .05
            h0,q0 = direct(p,e,j)
            assert isclose(q,q0,rel_tol=2.e-10) and isclose(h,h0,rel_tol=2.e-10)
            ne+=1
        for x in np.geomspace(.001,1e3,55):
            v,d = transition(x,j)
            dint = integral(lambda u:transition(u,j)[0],0,x, [1.] if x>1 else None)
            assert isclose(dint,d,rel_tol=1e-9)
            if j==3:
                t = sqrt(max(x-1,0.))
                vdirect = 2/np.pi*(t+integral(lambda y:x/(1+y*y),t,np.inf))
                assert isclose(v,vdirect,rel_tol=5.e-9)
        v,d=transition(1.,j)
        assert v==1 and isclose(d,(2/5,7/12,.5)[j-1])
    print('independent threshold / depth checks',ne,'scaled curve integrations',3*55)
    print('local elasticities at reference points 2/5 7/12 1/2')
    # The second-round residual given a nonreset is a product of two uniforms,
    # the first supported on [0,1/2] and the second on [0,1].
    for p in (1.e-6,.002,.02,.12):
        h = integral(lambda z: (2*p-z)*2*log(.5/z),0,p)
        d = integral(lambda z: p*(p-z)*2*log(.5/z),0,p)
        assert isclose(h,p*p*(3*log(.5/p)+3.5),rel_tol=1e-10)
        assert isclose(d,p**3*(log(.5/p)+1.5),rel_tol=1e-10)
    print('second-round log correction OK')
    for p in (.02,.001,1e-6,1e-9):
        v0=sqrt(p/(1-p))
        f=lambda v:min(1.,p*(1+1/(v*v)))
        h=integral(f,points=[v0])
        repeat=integral(lambda v:f(v)**2,points=[v0])
        assert isclose(h,2*sqrt(p*(1-p)),rel_tol=1.e-9)
    print('two-round conditional overlap at p=1e-9, permanent vs fresh %.7f %.7f'%(repeat/h,h))
    assert abs(repeat/h-2/3)<1e-6 and h<1e-4

def weighted(z, tasks, a, d):
    # Solve for the actual pro rata multiplier with heterogeneous quadratic costs.
    t=np.clip((a*tasks-z)/(1+a),0,1-z)
    cap=1-z
    if t.mean()<=d:
        return z+t
    u=brentq(lambda u: np.minimum(t,u*cap).mean()-d,0,1,xtol=1e-15)
    assert u>=d-1e-13
    return z+np.minimum(t,u*cap)

def inverse_checks():
    # A uniform task, quadratic losses with b/a=k, and G(z)=z^nu.
    for nu in (.35,1.,1.8):
        for k in (.25,1.,2.):
            p=.04
            cut=p**nu
            h=integral(lambda u:(1+k)*p-u**(1/nu),0,cut)
            assert isclose(h,(k+1/(1+nu))*p**(1+nu),rel_tol=1.e-10)
    # W=U^(1/beta)/2, hence a=W/(1-W) and P(a<=p) ~ 2^beta p^beta.
    # Directly integrate the event and excess supply over U, retaining the
    # lower-order correction from the finite upper endpoint.
    for beta in (.25,.5,.75):
        for p in (.02,.003,.0001):
            cut=(2*p)**beta
            w=lambda u:.5*u**(1/beta)
            h=integral(lambda u:min(1.,p/w(u)),points=[cut])
            d=integral(lambda u:p-w(u)/2 if u<=cut else p*p/(2*w(u)),points=[cut])
            assert isclose(h,(cut-2*beta*p)/(1-beta),rel_tol=2.e-10)
            assert isclose(d,p*cut/(1-beta**2)-beta*p*p/(1-beta),rel_tol=2.e-10)
            slope=integral(lambda u:1/w(u),cut,1.)
            assert isclose(h-p*slope,cut,rel_tol=2.e-10)
    print('residual and curvature lower-tail identities 9 + 9 checks OK')

def coupling():
    rng=np.random.default_rng(240716)
    count=0
    for _ in range(200):
        n=113
        z=rng.random(n)
        top=z+rng.random(n)*(1-z)
        L=rng.random(n)
        a=.02+2*rng.random(n)**2
        d=rng.uniform(.01,.45)
        x,X=weighted(z,L,a,d),weighted(top,L,a,d)
        assert np.min(X-x)>-2.e-13
        assert (X-x).mean()<=(top-z).mean()+2.e-13
        count+=1
    print('ordered weighted-allocation comparisons',count)
    n=50000
    a=.15+1.5*rng.random(n)**2
    x=np.zeros(n)
    y=np.ones(n)
    for j in range(100):
        L=rng.random(n)
        supply=rng.uniform(.01,.40,n)
        z=np.maximum(x-supply,0)
        Z=np.maximum(y-supply,0)
        x,y=weighted(z,L,a,.13),weighted(Z,L,a,.13)
        assert np.min(y-x)>-2e-12
        if j in (0,3,7,15,39,69,99):
            print('common shocks step %2d, mean inventory distance %.8f'%(j+1,(y-x).mean()))
    assert (y-x).mean()<1.e-5

def finite():
    print('N=100000, e=0.0005, independent pairs, 48 runs, quota d=0.8')
    # Since each ideal fill is below 0.8, the quota is slack.
    n=100000
    e=.0005
    rng=np.random.default_rng(76999)
    results=[]
    for j in (1,2,3):
        p,q,h=reference(e,j)
        vals=[]
        for _ in range(48):
            L=rng.random(n)
            if j==1:
                z=rng.random(n)*(rng.random(n)>=e)
                x=np.maximum(z,(z+L)/2)
            elif j==2:
                z=2*L/(np.sqrt((1+e)**2+4*L)+1+e)
                x=z*(e+z)
            else:
                a=e+rng.random(n)**2
                x=a*L/(1+a)
            assert x.min()+q<1
            # Direct empirical inverse by sorting the exact breakpoints of the book.
            xx=np.sort(x)
            cost=np.arange(1,n+1)*xx-np.cumsum(xx)
            i=max(1,np.searchsorted(cost,n*q,side='right'))
            ans=(n*q+xx[:i].sum())/i-xx[0]
            assert abs(np.maximum(ans+xx[0]-x,0).sum()-n*q)<1e-10
            vals.append(ans/p)
        median=np.median(vals)
        results.append(median)
        print('experiment %d  N H(p*)=%.5f  I_N/I 10%%,50%%,90%% = '%(j,n*h),
              ' '.join('%.5f'%v for v in np.quantile(vals,[.1,.5,.9])))
    assert results[0]<.2 and abs(results[1]-1)<.2 and abs(results[2]-1)<.06

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    analytic()
    inverse_checks()
    coupling()
    finite()
