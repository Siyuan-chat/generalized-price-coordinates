"""Paired calls with retained customer inventory. Uniform L, a=b=1, theta=.5."""
import numpy as np
from scipy.integrate import cumulative_trapezoid as cum, solve_ivp

rho=.45
theta=.5
zeta=(1-rho)*(1-theta)
def marginal(u,beta,n):
    z=np.linspace(0.,1.,n+1)
    gamma=beta*(1-rho)
    g=z
    for it in range(120):
        w=g+theta*np.maximum(0.,u-g)
        # Integral R from H(z) to z+1, piecewise-linear w, H(z)=z+w(z).
        H=z+w
        W=cum(w,H,initial=0.)
        j=np.searchsorted(H,z+1,side='right').clip(1,n)-1
        end=W[j]+(z+1-H[j])*(w[j]+np.interp(z+1,H,w))/2
        expect=w*w+end-W
        nxt=(1-gamma)*z+gamma*expect
        gap=np.max(np.abs(nxt-g))
        g=nxt
        if gap<5e-15: break
    assert gap<5e-15 and np.all(np.diff(g)>0)
    return z,g

def compute(p,beta,n):
    z,base=marginal(0.,beta,n)
    u=np.interp(p,z,base)
    _,g=marginal(u,beta,n)
    assert np.max(np.abs(g[z>=p]-base[z>=p]))<1.e-8
    w=g+theta*np.maximum(0.,u-g)
    assert w[0]<1 and p+w[np.searchsorted(z,p)]<1
    atom=rho*w[0]/(1-zeta*w[0])
    def fun(t,D):
        k=np.interp(t,z,w)
        return (rho*(t+k)+zeta*D)/(1-zeta*k)
    Q=solve_ivp(fun,(0,p),[0.],rtol=1e-10,atol=1e-16,max_step=p/100).y[0,-1]
    if beta>0:
        slope=(1-beta*(1-rho)+beta*(1-rho)*(np.interp(1,z+base,base)-base[0]))/(1-beta*(1-rho)*base[0])
        leading=rho*base[0]/(1-zeta*base[0])*p
        assert abs((u-base[0])/p-slope)<p*1.3
    else:
        leading=rho*(2+theta)*p*p/2
    return u,base[0],Q,atom,Q/leading

if __name__=='__main__':
    print('Carry test, rho=.45, independent resets, theta=.5, a=b=1')
    print('n      beta   p         u(p)      ask(0+)    Q(p)        x=0 mass   Q/leading')
    for n in (4000,16000):
        for beta in (0.,.8):
            for p in (.08,.01,.001,.00025):
                u,ask,Q,mass,ratio=compute(p,beta,n)
                print('%5d  %.2f   %.5f  %.8f  %.8f  %.5g  %.7f   %.6f'%(n,beta,p,u,ask,Q,mass,ratio))
                if p<.0003: assert abs(ratio-1)<.01
    # Two conditional limit instructions pay both spreads. Holdings offset.
    u,ask,Q,mass,ratio=compute(.08,.8,16000)
    assert 0<ask<u and mass>0
    print('Contingent-orders witness: with size Q/2 on each leg, cash gain >',round(ask*Q,9))
