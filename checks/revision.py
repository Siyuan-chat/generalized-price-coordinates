"""Run with Python 3.12 and sympy, numpy, scipy. All data are synthetic."""
import json
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import minimize, linprog
import sympy as sp
from itertools import combinations
from pathlib import Path

def review_checks():
    """Check the boundary cases highlighted by the manuscript review."""
    S,t,p,eps=sp.symbols("S t p eps",positive=True)
    a=S**sp.Rational(3,2)
    assert sp.simplify(a.diff(S,3)+3/(8*a))==0
    assert sp.simplify((a/a).diff(S,2))==0
    # Constant leading coefficient does not eliminate the slope obstruction.
    assert sp.simplify((1+S**2).diff(S,3))==0 and (1+S**2).diff(S,2)==2
    # A unique clock, but the dual upper boundary approaches 1 only at infinity.
    r=sp.sqrt(2)
    assert sp.expand((r*t-1)**2+1-t**2-(t-r)**2)==0
    assert -1+r*r==1
    upper=sp.sqrt((p+1)**2-2)
    assert sp.expand((p-1)**2+upper**2-2*p**2)==0
    assert sp.simplify((p+1)**2-upper**2)==2
    assert sp.limit(upper-p,p,sp.oo)==1
    b=-2*(t-sp.pi+3*sp.sin(t))
    legs=[sp.Matrix([-sign*sp.sin(t),sp.cos(t)]) for sign in (1,-1)]
    residual=[sp.integrate(b*v,(t,0,2*sp.pi)) for v in legs]
    assert residual[0]==sp.Matrix([2*sp.pi,0]) and residual[1]==-residual[0]
    # Initially binding account in the two-buyer counterexample in Paper IV.
    y=sp.symbols("y",positive=True)
    p0=sp.Rational(10)
    R=10*(1-(p0-y)/p0)
    Q=(1+eps)*y
    H=sp.expand(Q-R)
    assert R==y and H==eps*y
    assert sp.simplify((H-Q/2).diff(y)-(eps-1)/2)==0
    assert sp.simplify(R/H-1/eps)==0
    return dict(linearization_obstruction=True, scalar_balance_distinction=True,
                local_dual_supremum=1, local_dual_attained=False,
                first_leg_coefficient="2*pi*lambda", reflected_inventory_closed=True,
                fixed_book_amplification="1/epsilon")

def critical():
    # Angular representation of the ORIGINAL dynamics, with actual cash integrand.
    def integrate(eps, eta, adjusted, hmax):
        a = np.zeros(5) # quote displacement, inventory, relative cash
        for leg in (1, -1):
            def rhs(phi, state):
                x, y = state[:2]
                v = np.array([-leg*np.sin(phi), np.cos(phi)])
                b = -2*(phi-np.pi+3*np.sin(phi)) if adjusted else 0.
                dt = eps*(1+eps*b)
                assert dt>0
                M = np.array([[-3*y,x],[x,-y]])
                dx = v-(1+eta*(x*x+y*y))*M@v-state[:2]
                return np.r_[dx,v,state[:2]@v]*dt
            sol = solve_ivp(rhs,(0.,2*np.pi),a,method='DOP853',max_step=hmax,
                            rtol=2e-13,atol=1e-18)
            assert sol.success
            a=sol.y[:,-1]
        assert np.linalg.norm(a[2:4])<1e-13
        return a[-1]/eps**5
    t = sp.symbols('t',real=True)
    q = sp.Matrix([sp.cos(t)-1,sp.sin(t)])
    d = q.diff(t)
    M = sp.Matrix([[-3*q[1],q[0]],[q[0],-q[1]]])
    b = -2*(t-sp.pi+3*sp.sin(t))
    w = -2*(t-sp.pi+sp.sin(t))*q
    assert all(sp.trigsimp(sp.expand(z))==0 for z in w.diff(t)-b*d+M*d+q)
    assert sp.trigsimp(q.dot(q)+(M*q).dot(d))==0
    assert sp.integrate(sp.trigsimp(q.dot(q))**2,(t,0,2*sp.pi)) == 12*sp.pi
    rows=[]
    for eps in (.01,.005,.0025,.00125):
        row={'epsilon':eps}
        for eta,adj in [(1,False),(0,True),(.01,True),(1,True),(5,True)]:
            u,v=[integrate(eps,eta,adj,h) for h in (.05,.025)]
            assert abs(u-v)<.00003,(eps,eta,u,v)
            row[('adjusted_' if adj else 'uniform_')+str(eta)]=v
        rows.append(row)
    assert rows[-1]['uniform_1']>0 and rows[-1]['adjusted_0.01']<0
    assert abs(rows[-1]['adjusted_1']+24*np.pi)<.5
    return rows

def pricing():
    S,t,B,q,alpha,beta,nu,xi,se=sp.symbols('S t B q alpha beta nu xi se',positive=True)
    c,d,p,h=sp.symbols('c d p h', real=True)
    a=sp.Function('a')(S)
    L=c+d*S
    det=c*h-d*p
    V=sp.Function('V')(S,t)
    F=((p+h*S)*xi-det*V)/L
    x=L*V.diff(S)-d*V
    def check(x):
        assert sp.factor(sp.cancel(x))==0
    check(F.diff(S)-det*(xi-x)/L**2)
    check(F.subs(xi,x)-((p+h*S)*V.diff(S)-h*V))
    check(F.diff(t)+det*V.diff(t)/L)
    J=det*a/L**2
    for _ in range(3):
        J=sp.cancel(J.diff(S)*L**2/det)
    check(J-L**4*a.diff(S,3)/det**2)
    check((L**3*(a/L).diff(S,2)).diff(S)-L**2*a.diff(S,3))
    # Drift of c*z + d*y under the exact-flow convention, g=a*(c+d*S).
    check(a**2/(2*a*L)*(d-L*(a*L).diff(S)/(a*L))+a.diff(S)/2)
    check((1/L**2)*(1/L**2).diff(S,2)-sp.Rational(3,2)*(1/L**2).diff(S)**2)
    # Eliminate the curvature in the original pricing operator before smoothing.
    D, g=sp.symbols('D g',positive=True)
    ut=-a**2*(1-D)/(2*g*D)
    check(det*ut/L + a**2*L**2/(2*g**2)*det*g/(L**3*D)-det*a**2/(2*L*g))
    val=[]
    for av,gv in [(S,S*(1+S)),(1+2*S,(1+2*S)*(1+S))]:
        check((av/gv)**2-1/(1+S)**2)
        check((av**2/gv).diff(S)-1/(1+S)**2)
        val.append((av**2/(2*(12-gv))).subs(S,1))
    assert val==[sp.Rational(1,20),sp.Rational(3,4)]
    # Exact flow generator with arbitrary strategy drift b and volatility eta.
    b,eta=sp.symbols('b eta')
    G=S*(alpha+beta*S)
    F=sp.exp(beta*B)*(1+beta*S/alpha*(1-sp.exp(-alpha*q)))
    Y=(alpha+beta*S)*sp.exp(beta*B)/(alpha+beta*se)
    X=S/se*sp.exp(beta*B-alpha*q)
    check(G*F.diff(S)+F.diff(q)-S*F.diff(B))
    check(F.diff(S,2))
    check(F-(alpha+beta*se)/alpha*Y+beta*se/alpha*X)
    sig=sp.Matrix([nu*S+G*eta,eta,-S*eta])
    mu=sp.Matrix([G*b+G.diff(S)*(nu*S*eta+G*eta**2/2),b,-S*b-sig[0]*eta+G*eta**2/2])
    for expr,loading in [(Y,nu*beta*S/(alpha+beta*S)),(X,nu)]:
        grad=sp.Matrix([expr.diff(u) for u in (S,q,B)])
        check(grad.dot(sig)-loading*expr)
        check(grad.dot(mu)+(sig.T*sp.hessian(expr,(S,q,B))*sig)[0]/2)
    # Burgers slope in the physical (negative drift) coordinate.
    U,U1,U2,U3=sp.symbols("U U1 U2 U3")
    W=-U1/U
    dx=lambda f: f.diff(U)*U1+f.diff(U1)*U2+f.diff(U2)*U3
    dt=lambda f: -nu**2/2*(f.diff(U)*(U2+U1)+f.diff(U1)*(U3+U2))
    check(dt(W)+nu**2/2*(dx(dx(W))-dx(W))-nu**2*(W-1)*dx(W))
    return dict(envelope=True,contact_coefficients=True,scalar_balance_drift=True,cash_drift=True,
                log_slope=True,local_pricing_rates=list(map(str,val)))

def forward():
    import sys
    sys.path.insert(0,str(Path(__file__).resolve().parent/'III'))
    import check_boundary as cb
    A,B,z,a,b,f,R,Rp=sp.symbols('A B z a b f R Rp')
    der=sp.Matrix([b*(B-z),a*(A-z),(a*(A-z)+b*(B-z)-f*z)/2,Rp])
    for pos in (0,1):
        m=A+R*B-2*pos*z
        mp=sp.Matrix([m.diff(u) for u in (A,B,z,R)]).dot(der)
        if pos:
            rhs=a*(R-1)*m+(Rp-a*R*(R-1))*B+(a*(R-1)+f)*z
        else:
            rhs=a*R*m+(b-a*R**2+Rp)*B-(b+a*R)*z
        assert sp.expand(mp-rhs)==0
    # Sample the original solver's forward derivatives on every smooth piece.
    # The solver integrates at fixed event times. Project to fixed supply/caps
    # after each run using its terminal Jacobian. A contact uses the right limit.
    rows=[]
    for label,fracs in [('fourth_face',[.6,1.,.55]),('corner',[1.,1.,1.]),
                         ('long_ordered',[.39,.81,1.])]:
        n=len(fracs)+3
        d,Y,q=cb.hypotheses(n,label)
        opening,caps,J,L,v,w=cb.anchor(d,Y,q,t=fracs,steps=16)
        inv=np.linalg.inv(J)
        if label=='fourth_face':
            assert np.allclose(inv[1]/inv[1,1],[.33224486,1,-.00594846],rtol=0,atol=6e-9)
        H=np.vstack((w@inv,inv))
        pieces=[(0.,d[2],1)]
        for j,u in enumerate(fracs,2):
            dl=d[j+1]-d[j]
            pieces.append((d[j],u*dl,j))
            if u<1.: pieces.append((d[j]+u*dl,(1.-u)*dl,None))
        pieces.append((d[-1],Y-d[-1],n-1))
        observed=[]
        def observe(fun,times,initial,**kw):
            l,width,active=pieces[len(observed)]
            assert abs(times[1]-width)<1.e-13
            sol=solve_ivp(fun,times,initial,dense_output=True,**kw)
            grid=np.linspace(0.,width,51)
            vals=sol.sol(grid)[:-1].T.reshape(len(grid),n,n-1)
            observed.append((l+grid,active,vals[:,:,1:]@H))
            return sol
        saved=cb.solve_ivp
        cb.solve_ivp=observe
        try:
            cb.dynamics(d,q,opening,Y,t=fracs,steps=16)
        finally:
            cb.solve_ivp=saved
        assert len(observed)==len(pieces)
        # Project the actual one-sided derivatives at each contact to the
        # same fixed price. Include simultaneous contact and entry.
        jump_errors=[]
        for (_,j,before),(_,_,after) in zip(observed,observed[1:]):
            if j is None or j<2:
                continue
            expected=before[-1,j,:]-np.eye(n-3)[j-2]
            diff=after[0,:2,:]-before[-1,:2,:]-expected
            jump_errors.append(float(np.max(np.abs(diff))))
        assert len(jump_errors)==n-3 and max(jump_errors)<1.e-8
        upper=-np.inf
        count=0
        for h in range(n-3):
            seen=False
            for grid,j,variations in observed:
                if not seen:
                    seen=(j==h+2)
                    continue
                P=variations[:,:,h]
                zz=P[:,j] if j is not None else np.zeros(len(grid))
                A=P[:,0]+zz
                B=P[:,1]+zz
                E=1+.75/grid
                m=A+np.minimum(B,E*B)-2*np.maximum(zz,0)
                envelope=np.min(np.array([P[:,0]+r*P[:,1]+(r+sg)*zz
                               for r in [1.,E] for sg in [-1,1]]),axis=0)
                assert np.max(abs(m-envelope))<1.e-9
                assert np.all(m<0)
                if j is not None:
                    assert zz[-1]<0
                upper=max(upper,float(max(m)))
                count+=len(m)
            assert abs(P[-1].sum())<1.e-9 and m[-1]<-1+1.e-9
        rows.append(dict(market=label,sampled_values=count,max_m=upper,
                         contacts_checked=len(jump_errors),max_jump_error=max(jump_errors),
                         fourth_normal=(inv[1]/inv[1,1]).tolist()))
    return rows

def execution():
    # Compare the expected payoff integral directly against both components
    # of the loss. Parameter t regularizes the endpoint of the second book.
    def integ(fn):
        return quad(fn,0.,1.,epsabs=2e-14,epsrel=2e-13)[0]
    err=[]
    for capped in (True,False):
        mu=v=r=1. if capped else 2.
        K=2. if capped else 6.
        def state(t):
            y,yp=(2*t,2.) if capped else (4*t-2*t*t,4-4*t)
            x,xp=(2*t,2.) if capped else (6*t-2*t*t,6-4*t)
            return y,x,xp,2*x-r*y,2*xp-r*yp
        for scale in np.linspace(.65,1. if capped else 1.35,8):
            for shift in np.linspace(-.6,.6,9):
                def terms(t):
                    y,x,xp,C,Cp=state(t)
                    z=scale*x+shift*t*(1-t)
                    zp=scale*xp+shift*(1-2*t)
                    assert zp>=0. and z<=K+1.e-11
                    d=(z-x)/mu
                    fx=np.exp(-(C+x)/mu)
                    direct=fx*(v+y-x)*xp-np.exp(-(C+z)/mu)*(v+y-z)*zp
                    interior=mu*Cp*fx*(1-(1+d)*np.exp(-d))
                    return direct,interior,Cp*(z-x)**2/mu
                y,x,xp,C,Cp=state(1.)
                z=scale*x
                end=quad(lambda u:np.exp(-(C+u)/mu)*(v+y-u),z,x,epsabs=1e-14)[0]
                gain,integral,quadratic=[integ(lambda t:terms(t)[k]) for k in range(3)]
                low=np.exp(-(C+K)/mu)*((x-z)**2+quadratic)/2
                assert end>=-1.e-13 and gain>=low-1.e-13
                err.append(abs(gain-end-integral))
    assert max(err)<2e-13
    return {'cases':len(err),'max_absolute_error':float(max(err))}

def injection():
    # A convex combination of fill orders implements split fills. Compare the
    # first variation certificate to an independent linear program and all subsets.
    from itertools import permutations
    rng=np.random.default_rng(20261215)
    errors=[]
    for i in range(48):
        n=2+i%3
        sizes=rng.uniform(.05,1.,n)
        if i%8==2: sizes[0]=0.
        c=sizes*rng.uniform(6.,12.,n)
        if sizes[0]==0: c[0]=.3
        V=lambda x: 10*x-.5*x*x
        def credits(order):
            q=0.
            x=np.zeros(n)
            for j in order:
                x[j]=V(q+sizes[j])-V(q)
                q+=sizes[j]
            return x
        M=np.array([credits(order) for order in permutations(range(n))]).T
        k=M.shape[1]
        groups=[g for h in range(n+1) for g in combinations(range(n),h)]
        bounds=[sum(c[j] for j in group)-V(sum(sizes[j] for j in group))
                for group in groups]
        target=max(bounds)
        minimal=set.intersection(*(set(g) for g,b in zip(groups,bounds)
                                   if abs(target-b)<1.e-11))
        lp=linprog(np.r_[np.zeros(k),np.ones(n)],A_eq=[np.r_[np.ones(k),np.zeros(n)]],
                   b_eq=[1.],A_ub=-np.c_[M,np.eye(n)],b_ub=-c,method='highs')
        assert lp.success
        errors.append(abs(lp.fun-target))
        for w in (np.ones(n),rng.uniform(.4,1.8,n)):
            res=lambda x:np.maximum(c-M@x,0.)
            fun=lambda x:.5*w@(res(x)**2)
            jac=lambda x:-(w*res(x))@M
            opt=minimize(fun,np.ones(k)/k,method='SLSQP',jac=jac,bounds=[(0.,1.)]*k,
                         constraints={'type':'eq','fun':lambda x:x.sum()-1.,
                                      'jac':lambda x:np.ones(k)},
                         options={'ftol':1.e-13,'maxiter':1000})
            assert opt.success and abs(opt.x.sum()-1.)<1.e-9
            assert set(np.flatnonzero(res(opt.x)>1.e-7))==minimal
            errors.append(abs(sum(res(opt.x))-target))
    assert max(errors)<1.e-6
    return dict(books=48,weighted_minimizations=96,strict_deficit_sets_checked=96,
                max_absolute_error=float(max(errors)))

def memory():
    # Direct integration of two noncommuting modes against the inventory identity.
    M=np.array([[[1.,.3],[.3,.9]],[[.8,-.25],[-.25,1.6]]])
    a=np.array([.45,2.35])
    D=np.einsum('a,aij->ij',a,M)
    diffs=[]
    for rho in (.8,1.,1.2):
        for n in (1,3,9):
            def rhs(t,s):
                X=s[:4].reshape(2,2)
                v=np.array([np.cos(2*np.pi*n*t),-np.sin(2*np.pi*n*t)])
                L=np.einsum('aij,aj->i',M,X)
                Dz=np.einsum('a,aij,aj->i',a,M,X)
                z=np.linalg.solve(D,Dz)
                N=(z@Dz)*np.array([-z[1],z[0]])/max(np.linalg.norm(z),1e-50)
                return np.r_[(v-rho*a[:,None]*X).ravel(),v,(L+N)@v,
                             rho*s[4:6]@Dz+N@v]
            sol=solve_ivp(rhs,(0.,1.),np.zeros(8),method='DOP853',
                          rtol=1e-12,atol=1e-15,max_step=1./(n*40))
            assert sol.success and np.linalg.norm(sol.y[4:6,-1])<1.e-12
            diffs.append(abs(sol.y[-2,-1]-sol.y[-1,-1]))
    assert max(diffs)<5.e-11
    return {'cases':len(diffs),'max_absolute_error':float(max(diffs))}

if __name__ == '__main__':
    import sys
    tasks = {'I':[pricing,review_checks], 'II':[critical,memory],
             'III':[forward], 'IV':[execution,injection]}
    print(json.dumps({fn.__name__:fn() for fn in tasks[sys.argv[1]]},indent=2,allow_nan=False))
