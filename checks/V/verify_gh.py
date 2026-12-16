"""Reproduce GPC V G-H. Python 3, NumPy, SciPy. No external trade data."""
import numpy as np
from scipy.optimize import brentq, minimize_scalar
from scipy.integrate import quad

# Section 9: a=b=1, P(R=0)=1/2, F(l)=1-(1-l)^2 on [0,1].
def expected_marginal(x, g, lam):
    """Integrate the marginal envelope exactly for a linear interpolant of g."""
    n = len(x)-1
    u = x+g
    sm = np.r_[0., np.cumsum((u[:-1]+u[1:])/(2*n))]
    sq = np.r_[0., np.cumsum((u[:-1]**2+u[:-1]*u[1:]+u[1:]**2)/(3*n))]
    cap = x+lam*(1-x)
    hi = np.minimum(cap, np.interp(1+x,u,x))
    j = np.minimum(n-1,np.floor(n*hi).astype(int))
    v = np.interp(hi,x,u)
    dy = hi-x[j]
    i1 = sm[j]-sm+dy*(v+u[j])/2
    i2 = sq[j]-sq+dy*(v*v+v*u[j]+u[j]**2)/3
    integral = (1+x)**2*(hi-x)-2*(1+x)*i1+i2
    return g+((1-g)**3-(1-lam)*np.maximum(1+x-v,0)**3)/3-integral

def marginal(beta, lam, x):
    g=x.copy()
    for _ in range(100):
        v=(1-beta/2)*x+(beta/2)*expected_marginal(x,g,lam)
        v[-1]=1.
        err=np.max(abs(v-g))
        if err<2e-13:
            assert np.min(np.diff(g))* (len(x)-1)>.5-1e-8
            assert np.max(np.diff(g))* (len(x)-1)<1+1e-8
            return g
        g=v
    raise ArithmeticError("Bellman convergence")

def chain(x,g,lam):
    # Round each actual terminal shortage upward on the grid. For z<=p,
    # y<=p is automatic at cap<=p. Otherwise fail with prob (1-p-g(p)+z)_+^2.
    n=len(x)-1
    left=np.maximum((x-lam)/(1-lam),x+g-1)
    k=np.clip(np.floor(n*left+2.e-11).astype(int)+1,0,n+1)
    a=1-x-g
    h=np.ones_like(x)
    for _ in range(90):
        cdf=.5*h+.5
        mass=np.diff(cdf,prepend=0)
        t0,t1,t2=[(lambda s:s[1:]-s[k])(np.r_[0,np.cumsum(w)]) for w in (mass,mass*x,mass*x*x)]
        hn=cdf-a*a*t0-2*a*t1-t2
        hn[-1]=1.
        if np.max(abs(hn-h))<1.e-13:
            assert np.min(np.diff(hn))>-5.e-11
            return hn
        h=hn
    raise ArithmeticError("chain convergence")

def solve(beta,n,verify=False):
    x=np.linspace(0,1,n+1)
    def residual(lam):
        g=marginal(beta,lam,x)
        h=chain(x,g,lam)
        return .5*(1-h[:-1].mean())-1/16
    lam=brentq(residual,.063,.19,xtol=1.e-9)
    # Projected demand can jump at rounding boundaries. Check the sign far
    # enough from the root for the analytical discretization bound.
    margin=3.1/n
    width=24/n
    lo,hi=residual(lam-width),residual(lam+width)
    assert lo < -margin and hi > margin, (beta, n, lam, lo, hi, margin)
    g=marginal(beta,lam,x)
    h=chain(x,g,lam)
    pi=2*g[0]-g[0]**2
    w=pi/(2-pi)
    assert abs(h[0]-w)<1e-10
    if verify:
        # Different quadrature: directly optimize each task by its FOC.
        for z in [0.,.075,.23,.76]:
            c=z+lam*(1-z)
            gz,gc=np.interp([z,c],x,g)
            def env(l):
                if l<=gz: return gz
                if l>=c-z+gc: return (1-lam)*gc+lam*(l+z-c)
                y=brentq(lambda y:np.interp(y,x,g)+y-z-l,z,c)
                return l+z-y
            m=quad(lambda l:2*(1-l)*env(l),0,1,points=[gz,c-z+gc],epsabs=1.e-9)[0]
            assert abs(np.interp(z,x,g)-(1-beta/2)*z-beta*m/2)<3/n**2+2.e-9
        # Recover the Bellman primitive by integration, then minimize
        # without using the marginal equation to select the decision.
        prim=np.r_[0,np.cumsum((g[1:]+g[:-1])/(2*n))]
        for z,l in [(0.,.01),(0.,.2),(.3,.42),(.04,.81),(.4,.31)]:
            def J(y):
                i=min(n-1,int(y*n))
                return prim[i]+(y-x[i])*(g[i]+np.interp(y,x,g))/2+max(l+z-y,0)**2/2
            c=z+lam*(1-z)
            optimum=minimize_scalar(J,bounds=(z,c),method='bounded',options={'xatol':1e-13})
            y=np.clip(np.interp(l+z,x+g,x),z,c)
            assert J(y)<=min(J(c),J(z),optimum.fun)+1e-11
    return lam,g[0],w,x,h

def checks():
    print("Section 9, endogenous capacity, d=1/16. Grid sizes 8192, 32768.")
    print("beta        lambda        g(0)         w        |delta lambda|   |delta w|")
    for beta in [0,.01,.05,.2,.5,.8,.95,.99]:
        coarse=solve(beta,8192)
        lam,g0,w,x,h=solve(beta,32768,True)
        print("%5.2f     %.8f    %.8f   %.8f     %.3g          %.3g"%
              (beta,lam,g0,w,abs(lam-coarse[0]),abs(w-coarse[2])))
        assert abs(lam-coarse[0])<.0005 and abs(w-coarse[2])<.0001
        if beta==0:
            c0=expected_marginal(x,x,lam)[0]/2
            print("w/beta at zero by the stationary derivative: %.8f"%c0)
    # Neither a one-step rule nor a fitted impact slope is used to find w.
    sm=solve(.001,32768)
    assert abs(sm[2]/.001-c0)<.0001
    print("w/beta at beta=.001: %.8f"%(sm[2]/.001))
    # Contract test with J=U^k. Direct integration of residuals.
    for k in (1,2,3):
        for p in (.0001,.015,.3):
            y=quad(lambda u:max(p-u**k,0),0,1,points=[p**(1/k)])[0]
            assert abs(y-(k/(k+1))*p**(1+1/k))<2.e-13
    # Uniform R. Sum the Erlang tails after geometric runs directly.
    from scipy.special import gammaincc
    for pi in (.1,.35,.5,.87):
        ks=np.arange(1,850)
        for x0 in (.000001,.001,.1,.8):
            p=(1-pi)*np.dot(pi**ks,gammaincc(ks,-np.log(x0)))
            assert abs(p-pi*x0**(1-pi))<1.e-13
    print("Independent marginal integrations, direct minimizations, contract and renewal checks passed.")
    print("Synthetic numerical checks. Grid differences are not confidence intervals.")
if __name__=="__main__":
    if not __debug__: raise RuntimeError("Run without -O")
    checks()
