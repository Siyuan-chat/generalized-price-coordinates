"""GPC manuscript computational companion (Sections 1–5, Appendix A).
Synthetic, deterministic tests only; numerical checks do not prove theorems.
Run: python reproduce/run.py --output results
"""
import argparse
import csv
import json
import platform
from pathlib import Path

import numpy as np
import scipy
from scipy.integrate import quad, solve_ivp, solve_bvp
from scipy.optimize import brentq
from scipy.special import ndtr, roots_hermitenorm
import sympy as sp

RESULTS = {}
ROWS = {}


def check(name, value, tolerance):
    value = float(value)
    if not np.isfinite(value) or abs(value) > tolerance:
        raise AssertionError(f'{name}: {value} exceeds {tolerance}')
    RESULTS[name] = {'absolute_error': abs(value), 'tolerance': tolerance}


def symbolic(name, expr):
    assert sp.simplify(expr) == 0, name
    RESULTS[name] = {'symbolic_identity': 'pass'}


def norm(x):
    return np.max(np.abs(x))


def foundations():
    # S1: mixed impact is one explicit member of the general scalar law.
    S, A, B, F = sp.symbols('S A B F', positive=True)
    g = S*(A+B*S)
    psi = sp.log(S*(A+B*F)/(F*(A+B*S)))/A
    phi = sp.log((A+B*S)/(A+B*F))/B
    symbolic('S1_share_rectification', sp.diff(psi,S)*g-1)
    symbolic('S1_notional_rectification', sp.diff(phi,S)*g-S)
    symbolic('S1_convex_cost_derivative', sp.diff(phi,S)/sp.diff(psi,S)-S)
    symbolic('S1_convex_cost_curvature', 1/sp.diff(psi,S)-g)
    # Independently integrate a sequence of buys and sells in price space.
    a,b,f = .1,.001,100.
    P = lambda s: np.log(s*(a+b*f)/(f*(a+b*s)))/a
    X = lambda s: np.log((a+b*s)/(a+b*f))/b
    p = f; cash = 0.; total = 0.
    for size in [.4,-.15,.22,-.3]:
        sol = solve_ivp(lambda t,v: [size*v[0]*(a+b*v[0]),size*v[0]],
                        [0,1],[p,0.],rtol=1e-12,atol=1e-12)
        assert sol.success
        p,dx=sol.y[:,-1];cash+=dx;total+=size
        check(f'S1_flow_share_{total:.4f}',P(p)-total,2e-10)
        check(f'S1_flow_notional_{total:.4f}',X(p)-cash,2e-8)
    # S2: sweep an exponential density book independently by tick queues.
    c,h,f=1.7,4.,100.
    L=lambda p: c*h*np.expm1((p-f)/h)
    K=lambda p: quad(lambda s:s*c*np.exp((s-f)/h),f,p,epsabs=1e-10)[0]
    inv=lambda q:f+h*np.log1p(q/(c*h))
    q=9.;p=inv(q);cost=K(p)
    check('S2_continuum_depth',quad(lambda s:c*np.exp((s-f)/h),f,p)[0]-q,1e-10)
    check('S2_sweep_notional',quad(inv,0,q)[0]-cost,1e-9)
    p1=inv(3.);p2=inv(L(p1)+6.)
    check('S2_split_sweep',p2-p,1e-12)
    check('S2_split_notional',K(p1)+(K(p2)-K(p1))-cost,1e-10)
    rows=[]
    for tick in [.5,.25,.125,.0625,.03125]:
        levels=f+tick*np.arange(int(np.ceil(10/tick))+1)
        sizes=np.diff(L(levels));left=q;disc=0.
        for price,depth in zip(levels[:-1],sizes):
            taken=min(left,depth);disc+=taken*price;left-=taken
            if left<=1e-12:break
        assert abs(left)<1e-10
        error=abs(disc-cost);assert error<=q*tick+1e-9
        rows.append({'tick':tick,'notional':disc,'error':error,'bound':q*tick})
    ROWS['tick_sweep']=rows
    # Two equal midpoints, different upward response (Section 2).
    inc=lambda D:h*np.log1p(q/(c*h)*np.exp(-D/h))/2
    assert inc(0)>inc(1)>0
    RESULTS['S2_midpoint_counterexample']={'midpoint_move_0':inc(0),'midpoint_move_1':inc(1)}
    # AFS recovery modes differ for nonconstant depth; finite variation identity.
    D=1.2;rho=.8;dt=.7
    e=c*h*np.expm1(D/h)
    d1=h*np.log1p(e*np.exp(-rho*dt)/(c*h));d2=D*np.exp(-rho*dt)
    assert abs(d1-d2)>1e-3
    RESULTS['S2_AFS_recovery']={'depth_decay_D':d1,'price_decay_D':d2}


def benchmarks():
    # S3a: frozen-kernel, equal duration blocks. Compute integral directly.
    a=np.array([.7,-.3]);b=np.array([-.2,.8]);v=np.array([a,b,-a-b]);dt=1/3
    def cost(v,F):
        out=0.;state=np.zeros(2)
        for rate in v:
            r=F(rate);out+=dt*rate@state+dt**2/2*(rate@r);state+=dt*r
        return out
    H=np.array([[2.,.3],[.3,1.]])
    check('S3_symmetric_roundtrip',cost(v,lambda x:H@x),1e-14)
    F=lambda x:np.array([x[0]**3+x[1],2*x[0]+x[1]**3])
    check('S3_time_reversal',cost(v,F)+cost(v[::-1],F),1e-14)
    check('S3_exchange',cost(v,F)-cost(v[[1,0,2]],F)-(b@F(a)-a@F(b))/9,1e-14)
    # S3b: deterministic linear drift, solve the relaxed discrete quadratic
    # independently by its KKT system, compare exact state and excess cost.
    rho,T,alpha,x,S0=1.4,2.,.3,2.,100.
    A=lambda t:alpha*t
    q=-x;M=(q+.5*(A(T)+rho*alpha*T*T/2))/(1+rho*T/2)
    n=64;dt=T/n;t=(np.arange(n)+.5)*dt
    e=.5*(M-A(t)+alpha/rho);eT=M-A(T)
    exact=np.r_[e,eT];weights=np.r_[np.full(n,rho*dt),1.]
    diag=np.r_[np.full(n,2*rho*dt),1.]
    linear=np.r_[dt*(rho*A(t)-alpha),A(T)]
    mat=np.block([[np.diag(diag),weights[:,None]],[weights[None,:],np.zeros((1,1))]])
    sol=np.linalg.solve(mat,np.r_[-linear,q])[:-1]
    check('S3_quadratic_KKT',norm(sol-exact),1e-12)
    check('S3_inventory_closure',weights@exact-q,1e-12)
    pert=np.r_[.1*np.sin(t),0.];pert[-1]=-weights[:-1]@pert[:-1]
    J=lambda s:.5*np.dot(diag*s,s)+linear@s-x*S0
    check('S3_exact_cost_gap',J(exact+pert)-J(exact)-.5*np.dot(diag*pert,pert),1e-12)
    # S3c: known pure quadratic PDE, smooth constant-gap example.
    S,F,lam,nu,tau,d=sp.symbols('S F lam nu tau d',positive=True)
    H=(1-d)/lam*(S/F-1-sp.log(S/F))
    u=H+nu**2*tau*(1-d)/(2*lam*d)
    symbolic('S3_Loeper_PDE',-sp.diff(u,tau)+nu**2*S**2*sp.diff(u,S,2)/(2*(1-lam*S**2*sp.diff(u,S,2))))
    symbolic('S3_Loeper_gap',1-lam*S**2*sp.diff(u,S,2)-d)


def pricing():
    a,b,nu,F,K=.1,.001,.2,100.,100.
    A=a/(a+b*F);B=b*F/(a+b*F);C=B*np.expm1(a)
    g=lambda s:s*(a+b*s)
    psi=lambda s:np.log(s*(a+b*F)/(F*(a+b*s)))/a
    phi=lambda s:np.log((a+b*s)/(a+b*F))/b
    sl=a*(-np.expm1(-b*K))/(b*np.expm1(a));sh=sl*np.exp(a+b*K)
    check('S4_call_lift_share',psi(sh)-psi(sl)-1,1e-12)
    check('S4_call_lift_notional',phi(sh)-phi(sl)-K,1e-10)
    assert sl<K<sh
    RESULTS['S4_face_lift']={'low':sl,'high':sh}
    # Explicit U, U_x and U_xx; analytic derivatives of the lognormal put.
    def heat(x,tau):
        E=A*np.exp(-x);L=E*(-np.expm1(-b*K));v=nu*np.sqrt(tau)
        d1=(np.log(L/C)+v*v/2)/v;d2=d1-v
        U=B+E+C*ndtr(-d2)-L*ndtr(-d1)
        Ux=-E+L*ndtr(-d1)
        Uxx=-Ux+L*np.exp(-d1*d1/2)/np.sqrt(2*np.pi)/v
        return U,Ux,Uxx
    def recover(x,tau,heatfun):
        U,Ux,Uxx=heatfun(x,tau);w=-Ux/U
        gap=w*(1-w)/(Uxx/U-w*w)
        s=a/b*(1-w)/w;z=-np.log(U)/a;y=(x-a*z)/b
        return s,y-phi(s)+s*(psi(s)-z),gap,psi(s)-z
    def price(s,tau,heatfun=heat):
        x=brentq(lambda x:recover(x,tau,heatfun)[0]-s,-12,12,xtol=1e-13)
        return recover(x,tau,heatfun)[1:]
    # Compare against independent Gaussian quadrature (piecewise integration).
    def quad_heat(x,tau):
        shift=x+nu*nu*tau/2;v=nu*np.sqrt(tau)
        cross=(np.log(sl/F)-shift)/v
        f=lambda z:(B+A*np.exp(-(shift+v*z))+max(0,C-A*(-np.expm1(-b*K))*np.exp(-(shift+v*z))))*np.exp(-z*z/2)/np.sqrt(2*np.pi)
        return quad(f,-12,cross,epsabs=1e-12)[0]+quad(f,cross,12,epsabs=1e-12)[0]
    for tau in [.03,.2,1.]:
        for x in [-.5,-.1,.4]:check(f'S4_heat_quadrature_{tau}_{x}',heat(x,tau)[0]-quad_heat(x,tau),1e-10)
    rows=[]
    for tau in [.1,.5,1.]:
        for s in [80.,90.,100.,110.,120.]:
            val,gap,delta=price(s,tau);assert 0<gap<=1+1e-10
            # PDE residual independent of analytic Gamma via finite differences.
            hS=.02;ht=1e-4
            vp=price(s+hS,tau)[0];vm=price(s-hS,tau)[0]
            gamma=(vp-2*val+vm)/hS**2
            ut=-(price(s,tau+ht)[0]-price(s,tau-ht)[0])/(2*ht)
            gap_fd=1-g(s)*gamma
            check(f'S4_gap_fd_{tau}_{s}',gap_fd-gap,2e-5)
            residual=ut+nu**2*s*s/2*gamma/gap_fd
            check(f'S4_call_PDE_{tau}_{s}',residual,2e-3)
            bs=s*ndtr((np.log(s/K)+.5*nu*nu*tau)/(nu*np.sqrt(tau)))-K*ndtr((np.log(s/K)-.5*nu*nu*tau)/(nu*np.sqrt(tau)))
            rows.append({'tau':tau,'price':s,'covered_value':val,'BS_value':bs,'gap':gap,'delta':delta,'PDE_residual':residual})
    ROWS['mixed_call']=rows
    for s,target in [(80,2.4342),(100,10.4421),(120,24.0004)]:check(f'S4_manuscript_call_{s}',price(s,1)[0]-target,8e-5)
    # Smooth payoff H=(1-d)L, with L'=Psi, terminal D=d everywhere.
    d=.65;nodes,weights=roots_hermitenorm(128);weights/=np.sqrt(2*np.pi)
    def smooth_heat(x,tau):
        v=x+nu**2*tau/2+nu*np.sqrt(tau)*nodes
        logE=np.log(A)-v/d;logsum=np.logaddexp(np.log(B),logE)
        UT=np.exp(d*logsum);wT=np.exp(logE-logsum)
        return (weights@UT,weights@(-UT*wT),weights@(UT*(wT*wT+wT*(1-wT)/d)))
    rows=[]
    for tau in [.001,.1,1.]:
        for s in [30.,60.,100.,150.,300.]:
            val,gap,_=price(s,tau,smooth_heat)
            assert d-1e-9<=gap<=1+1e-9
            rows.append({'tau':tau,'price':s,'value':val,'gap':gap})
    ROWS['smooth_gap']=rows
    # S4 general principal coefficient and exact-flow cancellation, algebraic.
    S,A,B,V,eta=sp.symbols('S A B V eta',positive=True)
    L=A+B*S;gS=S*L;dg=sp.diff(gS,S)
    symbolic('S4_constant_principal_coefficient',(V*S)**2*L**2/gS**2-V**2)
    # Ito drift of z=Psi-theta; the eta-dependent terms must cancel.
    dz=dg*(V*S*eta+gS*eta**2/2)/gS-dg*(V*S+gS*eta)**2/(2*gS**2)
    symbolic('S4_adjusted_share_Ito',dz+dg*V**2*S**2/(2*gS**2))
    symbolic('S4_combined_Ito_drift',L*(-dg*V**2*S**2/(2*gS**2))+B*V**2*S**2/(2*gS)+V**2/2)


def equilibrium():
    # Exact heterogeneous power-law branches in the subcritical regime.
    for n,r in [(3,1.),(3,.5),(5,2.)]:
        a=np.linspace(.7,1.6,n);m=n-1
        def shares(K):
            return np.array([brentq(lambda u:K*(1-(r+1)*u)-ai*u**r*(1-u),0,1/(r+1),xtol=1e-14) for ai in a])
        K=brentq(lambda k:sum(shares(k))-1,1e-8,100.)
        u=shares(K)
        q=np.geomspace(1e-5,1.,51);y=K*q**r;g=K*r*q**(r-1)
        R=q[:,None]*u/(y[:,None]-a*(q[:,None]*u)**r)
        check(f'S5_power_FOC_{n}_{r}',norm(g[:,None]*R-(1-u)),1e-10)
        check(f'S5_power_aggregation_{n}_{r}',norm(m/(g*R.sum(axis=1))-1),1e-10)
        RESULTS[f'S5_power_branch_{n}_{r}']={'K':K,'shares':u.tolist(),'curvatures':a.tolist()}
    # Symmetric examples exercise all three regimes, including logarithm.
    rows=[]
    for n,r in [(3,.7),(3,2.),(3,3.),(2,1.)]:
        m=n-1;b=n**(-r);Y=4.;q=np.geomspace(1e-12,1,81)
        if r==m:y=q**m*(Y+m*b*np.log(1/q))
        else:y=(Y-m*b/(m-r))*q**m+m*b/(m-r)*q**r
        g=m*(y-b*q**r)/q;assert np.all(g>0)
        for qi,yi,gi in zip(q,y,g):
            # log-domain quadrature of the integral representation, avoiding
            # huge intermediate powers near q=0.
            recon=Y*qi**m+m*b*quad(lambda v:qi**m*np.exp((r-m)*v),np.log(qi),0,epsabs=1e-18)[0]
            check(f'S5_integral_{n}_{r}_{qi:.2e}',(recon-yi)/yi,2e-8)
            rows.append({'N':n,'r':r,'q':qi,'y':yi,'impact':gi,'depth':1/gi,'log_slope':qi*gi/yi})
    ROWS['scaling']=rows
    # Appendix A: heterogeneous, genuinely nonlinear primitive. Solve
    # desingularized price-coordinate BVP with finite cutoff. Stable-mode
    # conditions approximate the infinite-endpoint manifold; not a proof.
    a=np.array([.7,1.1,1.8]);b=np.array([.2,.4,.1]);n=len(a);m=n-1
    B=np.ones((n,n))/m-np.eye(n)
    def alpha(g):return 2*g/(a+2*g+np.sqrt(a*a+4*g*g)) # stable quadratic root
    g0=brentq(lambda g:alpha(g).sum()-1,1e-8,100)
    zstar=alpha(g0)/g0;Y=.02;s0=zstar.sum()*1.015
    J=B@np.diag((1-a*zstar)**-2)-np.eye(n)
    eig,V=np.linalg.eig(J);left=np.linalg.inv(V);stable=left[eig<0].real
    assert stable.shape==(n-1,n)
    def rhs(t,z):
        y=Y*np.exp(t);R=z/(1-a[:,None]*z-b[:,None]*y*z*z)
        return B@R-z
    def bc(za,zb):return np.r_[stable@(za-zstar),zb.sum()-s0]
    t=np.linspace(-12,0,100);initial=np.repeat(zstar[:,None],len(t),axis=1)
    sol=solve_bvp(rhs,bc,t,initial,tol=2e-9,max_nodes=5000)
    assert sol.success,sol.message
    t=np.linspace(-12,0,401);z=sol.sol(t);y=Y*np.exp(t);x=z*y;q=x.sum(axis=0)
    R=z/(1-a[:,None]*z-b[:,None]*y*z*z);dx=B@R;g=1/dx.sum(axis=0)
    assert np.all(z>0) and np.all(dx>0) and np.all(g>0)
    check('S5_BVP_boundary',norm(bc(z[:,0],z[:,-1])),1e-8)
    check('S5_BVP_ODE',norm(sol.sol(t,1)-rhs(t,z)),2e-7)
    check('S5_BVP_initial_impact',g[0]-g0,1e-4)
    check('S5_BVP_residual_FOC',norm((dx.sum(axis=0)-dx)*(y-a[:,None]*x-b[:,None]*x*x)-x),1e-10)
    ROWS['heterogeneous_bvp']=[{'q':qi,'y':yi,'g':gi,'x1':xi[0],'x2':xi[1],'x3':xi[2]} for qi,yi,gi,xi in zip(q,y,g,x.T)]
    # Duopoly reverse BVP: finite tau cutoff, small anchor; exact log regime.
    a=np.array([.8,1.4]);b=np.array([.3,.1]);Y=.05;s0=.15
    def rhs2(t,z):
        y=Y*np.exp(-t);R=z/(1-a[:,None]*z-b[:,None]*y*z*z)
        return z-R[::-1]
    def bc2(za,zb):return np.array([za.sum()-s0,zb[0]-zb[1]])
    t=np.linspace(0,120,241);start=np.tile(s0/(2*(1+(a.sum()/4)*s0*t)),(2,1))
    sol=solve_bvp(rhs2,bc2,t,start,tol=1e-9,max_nodes=10000)
    assert sol.success,sol.message
    z=sol.sol(t);y=Y*np.exp(-t);q=y*z.sum(axis=0);share=z/z.sum(axis=0)
    assert np.all(z>0)
    check('S5_duopoly_BVP_residual',norm(sol.sol(t,1)-rhs2(t,z)),2e-7)
    check('S5_duopoly_equal_allocation',norm(share[:,-2]-.5),.01)
    coefficient=a.sum()/4
    ratio=(y/q)/(coefficient*np.log(q[0]/q+1e-30)+1/s0)
    check('S5_duopoly_log_ratio',ratio[-2]-1,.06)
    ROWS['duopoly_bvp']=[{'tau':ti,'q':qi,'y':yi,'share1':si,'log_coefficient_ratio':ri} for ti,qi,yi,si,ri in zip(t,q,y,share[0],ratio)]
    # Boundary uniqueness quadratic form identity, finite dimensional algebra.
    for n in [2,3,6]:
        B=np.ones((n,n))/(n-1)-np.eye(n);B_inv=np.ones((n,n))-np.eye(n)
        check(f'S5_B_inverse_{n}',norm(B@B_inv-np.eye(n)),1e-14)
        d=np.linspace(-1,1,n);L=np.diag(np.linspace(.2,2,n))
        check(f'S5_uniqueness_energy_{n}',d@B_inv@B@L@d-d@L@d,1e-13)


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=Path('results'));args=parser.parse_args()
    for suite in [foundations,benchmarks,pricing,equilibrium]:
        suite();print(suite.__name__,'PASS')
    args.output.mkdir(parents=True,exist_ok=True)
    for name,rows in ROWS.items():
        with (args.output/(name+'.csv')).open('w',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    report={'status':'PASS','scope':'symbolic identities and finite numerical checks, not proof or empirical validation','python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__,'sympy':sp.__version__,'checks':RESULTS}
    (args.output/'checks.json').write_text(json.dumps(report,indent=2)+'\n')
    print(f'{len(RESULTS)} recorded checks/results, {len(ROWS)} CSV tables')

if __name__=='__main__':main()
