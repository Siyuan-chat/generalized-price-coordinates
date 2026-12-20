"""Numerical cross-checks for notes 08–10. Python 3.12, NumPy, SciPy."""
import csv
import sys
from math import exp, sqrt, log
import numpy as np
from scipy.integrate import quad

def clear(v,b,rho,z,target):
    # Independently clear from all individual demand functions, including buyers.
    # The high endpoint of each demand segment is v+b*z and its length is b+rho.
    def total(p):
        return np.clip((v+b*z-p)/(b+rho),0,1).sum()-target
    a,c=-4.,4.
    for _ in range(55):
        p=(a+c)/2
        if total(p)>0:a=p
        else:c=p
    h=np.clip((v+b*z-c)/(b+rho),0,1)
    assert abs(h.sum()-target)<1.e-8
    return c,h

def episode(n,orders,rates,weak=False):
    a=(np.arange(n)+.5)/n
    v=np.r_[-a,a]
    b=np.ones_like(v)
    rho=np.zeros_like(v)
    if weak:
        rho[:]=2/n
        b[::2]=1.5
        z=np.clip((v+1/n)/rho,0,1)
        ask=-1/n
    else:
        z=(v>0).astype(float)
        ask=a[0]
    h=z.copy()
    p=ask
    q=w=cash=0.
    oldrate=0.
    for dq,rate in zip(orders,rates,strict=True):
        q+=dq
        nxt=dq+(1-oldrate)*w
        assert nxt+1.e-13>=w
        w=nxt
        price,new=clear(v,b,rho,z,n*(1-2*q))
        assert price>=p-1.e-10 and np.max(new-h)<1.e-10
        assert abs((z-new).mean()-w)<1.e-12
        assert abs((h-new).mean()-dq)<1.e-12
        cash+=(price-ask)*dq
        p,h=price,new
        z=z+rate*(h-z)
        oldrate=rate
    return q,w,p-ask,cash/q

def cases():
    for j in [1,2,7,16]:
        for rate in [0.,.125,1.]:
            q=1/4096
            n=2048
            r=episode(n,[q/j]*j,[rate]*j)
            w=q if rate==0 else q*(-np.expm1(j*np.log1p(-rate)) if rate<1 else 1)/(j*rate)
            assert abs(w-r[1])<1e-14
            assert abs(r[2]-episode(n,[w],[0])[2])<1.e-10
            yield 'short',n,j,rate,*r,2*sqrt(w)/q
    for n in [64,128,256,512]:
        r=episode(n,[.01/9]*9,[.25]*9,True)
        yield 'risk',n,9,.25,*r,None
    for m in [4,8,16,32]:
        n=2*m*m
        r=episode(n,[1/(16*m*m)]*m,[1.]*m)
        assert abs(r[2]-(.5/m-.25/(m*m)))<1e-10
        yield 'linear',n,m,1,*r,8
    # n=m^3 resolves both the last order and the O(q) depleted interval.
    for m in [6,10,16,24,32]:
        n=m**3
        J=m*m+1
        w=1/(8*m*m)
        q=m*w
        eps=m**-3
        A=[eps/(J-m)]*(J-m)+[w-eps/(m-1)]*(m-1)+[w]
        B=[(q-w)/(J-1)]*(J-1)+[w]
        for tag,orders,limit in [('concentrated',A,4*sqrt(2)),('drip',B,2+4*sqrt(2))]:
            r=episode(n,orders,[1.]*J)
            assert abs(r[0]-q)<1e-12 and abs(r[1]-w)<1e-12
            yield tag,n,J,1,*r,limit

def menu():
    # Exact indifferences. The observations are marginal prices at selected quantities.
    checks=0
    for g in [.4,.5,1.,1.5,2.]:
        for b in [1.,2.]:
            for d in [0.,.5,1.]:
                y=.0625
                p=np.array([d+b*(y*2**j)**(1/g) for j in range(4)])
                gap=np.diff(p)
                R=gap[1]/gap[0]
                gamma=log(2)/log(R)
                a=p[0]-gap[0]/(R-1)
                slope=gap[0]/((R-1)*y**(1/gamma))
                assert max(abs(a-d),abs(slope-b),abs(gamma-g),abs(p[2]+R*gap[1]-p[3]))<1e-9
                checks+=1
    return checks

def game():
    # Continuum allocation c(q) for a uniform account pool with slope one.
    def c(x):return sqrt(2*x) if x<=.5 else 2-sqrt(2-2*x)
    def cost(x):return (2*x)**1.5/3 if x<=.5 else 2*x-1+(2-2*x)**1.5/3
    checks=0
    for h in [1,2,4]:
        m=h+1
        k=.7*h
        def d(x):return 2*exp(-k*(1-x))+quad(lambda t:k*exp(-k*(t-x))*c(t),x,1,points=[.5],epsabs=1.e-11)[0]
        def u(x):
            if x==0:return 0.
            return 2*x**h+quad(lambda t:h*(x/t)**h*c(t)/t,x,1,points=[.5],epsabs=1.e-11)[0]
        grid=np.linspace(0,1,101)
        U=list(map(u,grid));D=list(map(d,grid))
        for i,y in enumerate(grid):
            for j,t in enumerate(grid):
                assert (D[j]-c(y))*exp(-.7*(y+h*t)) <= (D[i]-c(y))*exp(-.7*m*y)+1.e-10
                checks+=1
                z=m*y-h*t
                if 0<=z<=1:
                    assert U[j]*z-cost(z)<=U[i]*y-cost(y)+1.e-10
                    checks+=1
    return checks

def timing():
    count=0
    for n in [64,128,256]:
        v=(np.arange(-n,n)+.5)/n
        for q in [.001,.003,.01]:
            for t in range(21):
                z=np.clip(.5+t*v,0,1)
                supply=.5-np.clip(z+v-3*q,0,1).mean()
                assert bool(supply>=q)==(t==0)
                if t==0:assert abs(.5-np.clip(z+v-2*q,0,1).mean()-q)<1e-13
                count+=1
    return count
if __name__=='__main__':
    print("menu, game and timing checks:",menu(),game(),timing(),file=sys.stderr)
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow('case n_per_side steps rate q w impact vwap impact_over_q asymptotic_or_continuum_ratio'.split())
    for name,n,J,rate,q,w,I,cash,ref in cases():
        out.writerow([name,n,J,rate,*[format(x,'.10g') for x in (q,w,I,cash,I/q)],'' if ref is None else format(ref,'.10g')])
