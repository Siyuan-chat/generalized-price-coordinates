"""Independent discrete integration for the congested, anticipated one-call market.
No archived solver, imposed inventory tail, fitted impact law or outside data.
"""
import numpy as np
from scipy.optimize import brentq
from fractions import Fraction as F

d=1/16
pmax=1/32
qmax=1/2000

def market(hname, fifo, n):
    # Cluster positive nodes near the boundary. Each cell has its exact probability.
    a=np.linspace(0,1,n+1)**2
    l=(a[1:]+a[:-1])/2
    mass=np.diff(2*a-a*a)
    b=qmax*np.linspace(0,1,n//4+1)**2
    q=(b[1:]+b[:-1])/2
    weight=np.diff(b)/qmax
    limit=l if hname=="task" else np.ones_like(l)
    def best(r):
        # M(x)=E[(r-x)_+] evaluated by a sorted tail sum.
        wr=np.r_[np.cumsum((weight*r)[::-1])[::-1],0]
        w=np.r_[np.cumsum(weight[::-1])[::-1],0]
        def M(x):
            k=np.searchsorted(r,x)
            return wr[k]-w[k]*x
        f=l/2
        for _ in range(40):
            u=np.maximum(0,l/2-.25*(M(f)-M(f+limit)))
            if np.max(abs(f-u))<1.e-15: break
            f=u
        assert np.max(abs(f-u))<1.e-14
        return u

    def book(f):
        mu=mass@f
        assert mu>=61/384-1e-7 and mu>d
        if fifo:
            s=d/mu
            x=np.r_[f,np.zeros_like(f)]
            h=np.r_[limit,limit]
            w=np.r_[s*mass,(1-s)*mass]
            threshold=s
        else:
            lam=brentq(lambda v:mass@np.minimum(f,v)-d,0,1,xtol=1e-15)
            assert lam>=d
            reports=np.minimum(f/lam,1)
            factor=d/(mass@reports)
            assert abs(factor-lam)<1.e-12
            x=reports*factor
            h=limit
            w=mass
            threshold=lam
        assert abs(w@x-d)<1.e-12
        # Invert the piecewise linear supply exactly between successive breakpoints.
        knots=np.r_[x,x+h]
        order=np.argsort(knots)
        nodel=knots[order]
        slope=np.cumsum(np.r_[w,-w][order])
        amount=np.r_[0.,np.cumsum(slope[:-1]*np.diff(nodel))]
        last=np.searchsorted(nodel,pmax,side='right')
        price=np.r_[nodel[:last],pmax]
        qty=np.r_[amount[:last],amount[last-1]+slope[last-1]*(pmax-nodel[last-1])]
        assert np.all(np.diff(qty)>=-1e-14) and qty[-1]>qmax
        return np.interp(q,qty,price),mu,threshold,x,h,w,np.interp(qmax,qty,price)

    # Simultaneous Picard iteration on the observed grid. The proof in the note
    # uses the nested map instead. Validate both residuals at the returned point.
    r=np.zeros_like(q)
    for it in range(100):
        f=best(r)
        nr,mu,z,x,h,w,endpoint=book(f)
        error=np.max(abs(nr-r))
        if error<1.e-14: break
        r=nr
    assert error<1.e-13
    assert np.max(abs(f-best(nr)))<1.e-13
    # Independently evaluate the first-order conditions and actual supplied shares.
    residual=0.
    for j in np.linspace(0,len(l)-1,45,dtype=int):
        y=weight@np.minimum(np.maximum(0,nr-f[j]),limit[j])
        residual=max(residual,abs(f[j]-max(0,l[j]/2-y/4)))
    for j in np.linspace(0,len(q)-1,45,dtype=int):
        residual=max(residual,abs(q[j]-w@np.minimum(np.maximum(0,nr[j]-x),h)))
    assert residual<1.e-12
    w0=0.
    if hname=="stock":
        y=weight@nr/2
        w0=2*y-y*y
    if fifo: w0=1-z+z*w0
    C=16/5 if w0==0 else w0
    exponent=.5 if w0==0 else 1.
    def D(p):
        return w@np.minimum(np.maximum(0,p-x),h)
    p=1.e-5
    # Compare double-precision grid with the analytical population limit.
    ratio=D(p)/(C*p**(1/exponent))
    sec=np.log(4)/np.log(D(4*p)/D(p))
    assert abs(ratio-1)<.015 and abs(sec-exponent)<.015
    if hname=="task":
        if not fifo:
            assert abs(mu-(1/6-1/16000))<2.e-9
            assert abs(z-2*z*z+4*z**3/3-d-1/16000)<2.e-9
        else:
            assert 3/8<=z<=3/8+3/8000
    return np.array([mu,z,w0,endpoint,sec,ratio,residual,error])

def witnesses():
    # Main manuscript: two distinct finite inventories with identical signed grid prices.
    step=F(1,100)
    def inverse(x,y,v):
        return min(x+2*v,(x+y)/2+v)
    for k in range(1,90):
        assert inverse(step/2,3*step/2,k*step)==inverse(step,step,k*step)==step+k*step
    # Fair serial flow, one linear tick above a positive spread.
    m,g,b,N,t,alpha=F(2),F(1,10),F(1),2,F(1,100),F(1,4)
    P=lambda v:m+b*(g+N*v) if v>0 else m
    gain=alpha*t*(P((1-alpha)*t)-(P(0)+P(2*t))/2)
    assert gain==b*alpha*t*(g/2-N*alpha*t)>0
    assert alpha*t*(P((1-alpha)*t)-P(2*t))<0
    # Same contract, different continuations. Exponent transfer and a strict ratio.
    print("two distinct inventories: 89 identical nonzero prices per side")
    print("serial first-tier expected gain, conditional on entry:",gain)
    print("recurring / one-off carried coefficient, alpha=theta=1/2:",(4/5)**(1/3))
    print("FIFO outer Lipschitz bound",F(576,961))
    print("minimum reference capacity",F(35,27648))

def main():
    print("Prepared pair population: F=2l-l^2, Q uniform(0,1/2000), d=1/16")
    print("task=h(l)=l, stock=h(l)=1. z=lambda (pro rata) or served prefix (FIFO).")
    print("n rule h mu z atom max_price secant_p=1e-5 depth_ratio direct_error price_residual")
    for name in ["task","stock"]:
        for fifo in (False,True):
            last=None
            for n in (16384,65536):
                row=market(name,fifo,n)
                print(n,"FIFO" if fifo else "pro",name,*["%.10g"%t for t in row])
                if last is not None: assert np.max(abs(row[:4]-last[:4]))<5e-7
                last=row
    witnesses()
if __name__=="__main__": main()
