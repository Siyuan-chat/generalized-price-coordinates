"""Reproduce the synthetic data in GPC Figures 2 and 3.
Usage: python reproduce/figure_data.py --output results/figure_data.json
Requires NumPy and SciPy (see requirements.txt). No market calibration.
Finite-cutoff collocation is used for the equilibrium illustrations.
"""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad, solve_bvp
from scipy.special import ndtr
from scipy.optimize import brentq

K, nu, T = 100., .2, 1.
p = ndtr(nu*np.sqrt(T)/2)
v = nu*np.sqrt(T)
BS0 = K*(2*p-1)


def bs(k):
    d1 = np.log(K/k)/v+v/2
    return K*ndtr(d1)-k*ndtr(d1-v)


def gap(c):
    lifted = quad(lambda z: bs(K*np.exp(c*z))/(1+np.exp(c*z)),
                  -1, 1, epsabs=1e-12, epsrel=1e-12)[0]
    exact = K*(2*np.log1p(p*np.expm1(c))/c-1)
    mass = quad(lambda z: 1/(1+np.exp(c*z)), -1, 1, epsabs=1e-12)[0]
    mean = quad(lambda z: K*np.exp(c*z)/(1+np.exp(c*z)), -1, 1, epsabs=1e-12)[0]
    assert abs(mass-1)<1e-12 and abs(mean-K)<1e-10
    assert lifted-BS0>0 and exact-lifted>0
    return lifted-BS0, exact-lifted


def regular(a, b, cutoff, Y=.02):
    a=np.asarray(a); b=np.asarray(b); n=len(a); m=n-1
    B=np.ones((n,n))/m-np.eye(n)
    def alpha(g): return 2*g/(a+2*g+np.sqrt(a*a+4*g*g))
    g0=brentq(lambda g: alpha(g).sum()-1, 1e-8, 100, xtol=1e-14)
    zstar=alpha(g0)/g0; s0=zstar.sum()*1.015
    J=B@np.diag((1-a*zstar)**-2)-np.eye(n)
    eig,V=np.linalg.eig(J)
    stable=np.linalg.inv(V)[eig<0].real
    assert stable.shape==(n-1,n)
    def rhs(t,z):
        y=Y*np.exp(t); R=z/(1-a[:,None]*z-b[:,None]*y*z*z)
        return B@R-z
    def bc(za,zb): return np.r_[stable@(za-zstar), zb.sum()-s0]
    t=np.linspace(-cutoff,0,201)
    sol=solve_bvp(rhs,bc,t,np.repeat(zstar[:,None],len(t),axis=1),
                  tol=1e-10,max_nodes=20000)
    assert sol.success,sol.message
    def quantities(t):
        z=sol.sol(t); y=Y*np.exp(t); x=z*y; q=x.sum(axis=0)
        den=1-a[:,None]*z-b[:,None]*y*z*z; R=z/den
        dx=B@R; g=1/dx.sum(axis=0)
        return q,g,z,den,dx,x,y
    t=np.linspace(-cutoff,0,1001)
    q,g,z,den,dx,x,y=quantities(t)
    assert min(z.min(),den.min(),dx.min(),g.min())>0 and np.all(np.diff(q)>0)
    resid=np.max(np.abs(sol.sol(t,1)-rhs(t,z)))
    foc=np.max(np.abs((dx.sum(axis=0)-dx)*(y-a[:,None]*x-b[:,None]*x*x)-x))
    bcerr=np.max(np.abs(bc(z[:,0],z[:,-1])))
    print("regular",n,cutoff,"g0",g0,"qb",q[-1],"ODE",resid,"FOC",foc,"BC",bcerr)
    assert resid<1e-7 and foc<1e-10 and bcerr<1e-8
    def g_at(L):
        tt=brentq(lambda t: np.log(q[-1]/quantities(np.array([t]))[0][0])-L,
                  -cutoff,0,xtol=1e-12) if L>0 else 0.
        return quantities(np.array([tt]))[1][0]
    return g0,q[-1],g_at


def duo(cutoff,Y=.05,s0=.15):
    a=np.array([.8,1.4]); b=np.array([.3,.1])
    B=np.ones((2,2))-np.eye(2); coeff=a.sum()/4
    def rhs(t,z):
        y=Y*np.exp(-t); R=z/(1-a[:,None]*z-b[:,None]*y*z*z)
        return z-R[::-1]
    def bc(za,zb): return np.array([za.sum()-s0,zb[0]-zb[1]])
    t=np.linspace(0,cutoff,int(cutoff*3)+1)
    start=np.tile(s0/(2*(1+coeff*s0*t)),(2,1))
    sol=solve_bvp(rhs,bc,t,start,tol=1e-11,max_nodes=30000)
    assert sol.success,sol.message
    def quantities(t):
        z=sol.sol(t); y=Y*np.exp(-t); x=z*y; q=x.sum(axis=0)
        den=1-a[:,None]*z-b[:,None]*y*z*z; R=z/den
        dx=B@R; g=1/dx.sum(axis=0)
        return q,g,z,den,dx,x,y
    t=np.linspace(0,cutoff,2001)
    q,g,z,den,dx,x,y=quantities(t)
    assert min(z.min(),den.min(),dx.min(),g.min())>0 and np.all(np.diff(q)<0)
    resid=np.max(np.abs(sol.sol(t,1)-rhs(t,z)))
    foc=np.max(np.abs((dx.sum(axis=0)-dx)*(y-a[:,None]*x-b[:,None]*x*x)-x))
    bcerr=np.max(np.abs(bc(z[:,0],z[:,-1])))
    print("duo",cutoff,"qb",q[0],"ODE",resid,"FOC",foc,"BC",bcerr)
    assert resid<1e-7 and foc<1e-10 and bcerr<1e-8
    def g_at(L):
        tt=brentq(lambda t: np.log(q[0]/quantities(np.array([t]))[0][0])-L,
                  0,cutoff,xtol=1e-12) if L>0 else 0.
        return quantities(np.array([tt]))[1][0]
    return coeff,q[0],g_at


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("results/figure_data.json"))
    args=parser.parse_args()
    c=.1; sl,sh=K*np.exp(-c),K*np.exp(c)
    def face(s):
        if s<=sl: return 0.
        if s>=sh: return s-K
        return quad(lambda k: (s-k)/(c*k*(1+k/K)),sl,s,epsabs=1e-12)[0]
    assert abs(quad(lambda k: (sh-k)/(c*k*(1+k/K)),sl,sh,epsabs=1e-12)[0]-(sh-K))<1e-10
    spots=np.unique(np.r_[np.linspace(.84,1.16,41),sl/K,1.,sh/K])
    cs=np.geomspace(1e-4,1e-1,31)
    vals=np.array([gap(c) for c in cs])
    slopes=np.log(vals[10]/vals[0])/np.log(cs[10]/cs[0])
    assert abs(slopes[0]-2)<.002 and abs(slopes[1]-1)<.003
    print("lift and feedback slopes",slopes)
    regular_data={}
    Lreg=np.r_[0,.1,.25,.5,.75,1,1.5,2,3,4,6,8,10,12,15,20]
    for n,a,b in [(3,[.7,1.1,1.8],[.2,.4,.1]),
                  (4,[.7,1.1,1.4,1.8],[.2,.4,.25,.1])]:
        g0,qb,g1=regular(a,b,165)
        _,_,g2=regular(a,b,190)
        err=max(abs(g1(L)-g2(L)) for L in Lreg)
        assert err<1e-6
        regular_data[n]={"a":a,"b":b,"g0":g0,"qb":qb,
                         "cutoff_diff":err,"data":[[L,g2(L)] for L in Lreg]}
    coeff,qb,g1=duo(180)
    _,_,g2=duo(240)
    Ls=np.r_[0,1,2,3,5,8,10,np.arange(15,151,5)]
    err=max(abs(g1(L)-g2(L)) for L in Ls)
    slope=(g2(150)-g2(100))/50
    assert err<1e-5 and abs(slope-coeff)<.01
    print("duopoly", "cutoff diff",err,"slope",slope)
    out={"face":[[s,face(s*K)/K] for s in spots],
         "gap":[[float(c),float(a),float(b)] for c,(a,b) in zip(cs,vals)],
         "regular":regular_data,
         "duopoly":{"coefficient":coeff,"qb":qb,"data":[[L,g2(L)] for L in Ls]},
         "checks":{"gap_slopes":slopes.tolist(),"duo_cutoff_diff":err,
                   "duo_slope":slope,"duo_ratio_150":g2(150)/(coeff*150)}}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(out,indent=2,default=lambda x:x.item())+"\n")


if __name__=="__main__":
    main()
