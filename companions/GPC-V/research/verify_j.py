"""Deterministic checks of GPC V, J. Python 3, numpy, scipy. Normalized books."""
import numpy as np
from scipy.integrate import quad, cumulative_trapezoid as cum
from functools import lru_cache

# L ~ uniform(0,1), Q ~ uniform(0,.025), fair hidden sign, a=b=1.
QMAX = .025
r = 1+np.sqrt(2)
s = 1+1/r
Ac = (.25*2**r/(r*s*QMAX))**(1/(1+1/r))
# name, contractual limit, analytic power of D, analytic coefficient
cases = [
    ('uncapped',lambda l:np.ones_like(l),1,None),
    ('linear cap',lambda l:l,2,1/(2*.25*1.25)),
    ('quadratic cap',lambda l:l*l,3,8/3),
    ('saturating cap',lambda l:2*l/(1+l),1.5,(2/3)*np.sqrt(2)),
    ('critical line',lambda l:2*l,s,Ac**(-1/r)/s)]
def integ(y,x):
    return cum(y,x,initial=0.)

def inverse_area(x,values):
    # Antiderivative of positive part at p via exact integration of piecewise linear values.
    assert np.all(np.diff(values)>=-1e-13)
    values=np.maximum.accumulate(values)
    B=integ(values,x)
    def area(p):
        k=np.searchsorted(values,p,side='right')-1
        use=(k>=0)&(k<len(x)-1)
        k=np.maximum(0,k)
        delta=p-values[k]
        kk=k[use]
        dx=(x[kk+1]-x[kk])/(values[kk+1]-values[kk])*delta[use]
        return add(p*x[k]-B[k],use,.5*delta[use]*dx)
    return area

def add(arr,mask,w):
    arr[mask]+=w
    return arr

@lru_cache(None)
def solve(i,n):
    name,h,power,A=cases[i]
    l=np.r_[0.,np.geomspace(1e-24,1.,n)]
    p=np.r_[0.,np.geomspace(1e-23,2.6,n)]
    cap=h(l)
    zero=np.maximum(0.,.5*l-.25*cap)
    if i==3:
        zero=.5*l*l/(1+l) # avoid cancellation
    f=.5*l
    for it in range(110):
        D=inverse_area(l,f)(p)-inverse_area(l,f+cap)(p)
        J=integ(np.clip(D/QMAX,0,1),p)
        nxt=np.maximum(0.,zero+.25*(np.interp(f+cap,p,J)-np.interp(f,p,J)))
        if i==0:
            nxt=np.maximum(0.,.5*l-.25*(cap-np.interp(f+cap,p,J)+np.interp(f,p,J)))
        # Approximate fixed point in the simultaneous first-order equation.
        gap=np.max(np.abs(f-nxt)/(np.maximum(f,nxt)+1.e-29))
        if gap<5.e-10: break
        f=nxt
    assert gap<5.e-10,(name,it,gap)
    assert np.interp(.44,p,D)>QMAX
    if i==0:
        A=.5*(1.-np.interp(1.,p,J)) # 1/2 E R
    return l,f,p,D,power,A

def direct(i,n):
    name,h,*_=cases[i]
    l,f,p,D,_,_=solve(i,n)
    err=[]
    for x in [.006,.05,.12,.25,.5,.8]:
        k=np.interp(x,l,f)
        w=quad(lambda u:1-min(1,np.interp(u,p,D)/QMAX),k,k+h(x),
               points=[v for v in [np.interp(QMAX,D,p)] if k<v<k+h(x)],epsabs=2e-7)[0]
        err.append(abs(k-max(0,x/2-w/4)))
    for price in [.001,.075,.16,.3]:
        y=quad(lambda z:min(max(price-np.interp(z,l,f),0),h(z)),0,1,
               points=[np.interp(price,f,l),np.interp(price,f+h(l),l)],epsabs=2e-7)[0]
        err.append(abs(y-np.interp(price,p,D)))
    return max(err)

def test():
    print('L uniform, Q uniform positive to .025, theta=.5, a=b=1')
    print('n   limit rule    price step  target delta   measured   depth/leading    direct abs residual')
    for n in [20001,60001]:
        for i,(name,h,*_) in enumerate(cases):
            l,f,p,D,k,A=solve(i,n)
            x=1.e-7 if i<3 else 1.e-18
            y1,y2=np.interp([x,x*4],p,D)
            e=np.log(4)/np.log(y2/y1)
            ratio=y1/(A*x**k)
            res=direct(i,n)
            print('%5d %-16s %.1g   %.7f   %.7f   %.7f      %.3g'%(n,name,x,1/k,e,ratio,res))
            assert abs(1/k-e)<.002 and abs(ratio-1)<.005 and res<2.e-6
    # Fair-sign three-print experiment. Profit is conditional on first two positive.
    for d in [1/3,1/2,2/3,1]:
        theta=.025
        cash=theta*((2-theta)**d-(1+3**d)/2)
        assert (cash>0)==(d<1)
        print('Fair serial book, power %.7f, gain / h^(1+delta) %.10f'%(d,cash))
    for i in range(5):
        l,f,p,D,k,A=solve(i,60001)
        for q in np.linspace(0,QMAX,23):
            for v in np.linspace(-.008,.008,49):
                premium=lambda x:np.sign(x)*np.interp(abs(x),D,p)
                cost=v*(premium(q+v)+premium(-q+v))/2
                assert cost>=v*v-1e-12
    print('Checked 5635 symmetric call costs against the quadratic bound.')
if __name__=='__main__': test()
