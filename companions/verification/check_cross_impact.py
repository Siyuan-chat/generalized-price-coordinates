"""Deterministic proof checks for GPC II. Run with Python 3, NumPy, SciPy and SymPy."""
from math import cos, sin, pi
import json
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp
import sympy as sp


def algebra():
    """Verify the polynomial reduction for an arbitrary 2 by 2 first derivative."""
    x, y = sp.symbols("x y", real=True)
    a = sp.symbols("a:8", real=True)
    X = sp.Matrix([x, y])
    L = sp.Matrix(2, 2, [a[j]*x+a[j+1]*y for j in range(0, 8, 2)])
    B = -L.T*X
    def curl(p):
        return sp.diff(p[1], x)-sp.diff(p[0], y)
    c1, c2 = [sp.diff(curl(B), s) for s in X]
    # Compare the radial primitive with the optimized cubic below.
    radial = X.dot(B)/3
    rem = sp.Matrix([-y,x])*(c1*x+c2*y)/3
    assert all(sp.expand(sp.diff(radial,s)+rem[i]-B[i]) == 0 for i,s in enumerate(X))
    assert sp.expand(9*rem.dot(rem)-(c1*x+c2*y)**2*X.dot(X)) == 0
    R = sp.Matrix([-2*x*y, x*x-y*y])
    # Under an oriented rotation carrying e_1 to e_2, R maps to (x^2-y^2,2xy).
    R2 = sp.Matrix([x*x-y*y, 2*x*y])
    V = (c1*R + c2*R2)/4
    assert sp.expand(curl(B-V)) == 0
    assert sp.expand(16*V.dot(V) - (c1**2+c2**2)*X.dot(X)**2) == 0
    potential = X.dot(B-V)/3
    assert all(sp.expand(sp.diff(potential, s)-(B-V)[i]) == 0 for i,s in enumerate(X))
    M = sp.Matrix([[-3*y,x],[x,-y]])
    assert M*X == R
    t = sp.symbols("t", real=True)
    S, C = sp.sin(t), sp.cos(t)
    q = sp.Matrix([C-1,S])
    v = q.diff(t)
    mq = M.subs({x:q[0],y:q[1]})
    assert sp.trigsimp((mq*q).dot(v)+q.dot(q)) == 0
    w = sp.Matrix([S*C-t,-(1-C)**2])
    assert all(sp.trigsimp(d)==0 for d in w.diff(t)+mq*v+q)
    phi = w.dot(w)+R.subs({x:w[0],y:w[1]}).dot(v)
    integrand = (1+C)*t*t+2*t*S*(1-3*C)+(1-C)*(3*C-1)**2
    assert sp.trigsimp(phi-integrand)==0
    first = sp.integrate(integrand,(t,0,2*sp.pi))
    second = sp.integrate(sp.trigsimp(q.dot(q))**2,(t,0,2*sp.pi))
    critical = sp.simplify(first/second)
    assert sp.simplify(critical-(sp.Rational(5,3)+2*sp.pi**2/9))==0
    return dict(half_loss=str(first), half_quartic=str(second), eta_coefficient=str(critical))


def original_cash(eps, rho, eta, double, steps):
    """Integrate x/eps and the original benchmarked cash divided by eps^2.
    The cash ODE contains neither the storage identity nor the limiting coefficient.
    """
    state = np.zeros(5)
    max_norm = 0.
    for sign in ((-1,1) if double else (-1,)):
        def rhs(t,z):
            u,v = sign*sin(t),cos(t)
            X,Y = z[:2]
            x,y = eps*X,eps*Y
            f = 1+eta*(x*x+y*y)
            return (u-f*(-3*y*u+x*v)-rho*x, v-f*(x*u-y*v)-rho*y, X*u+Y*v, u,v)
        sol = solve_ivp(rhs,[0,2*pi],state,method="DOP853",rtol=2e-13,atol=2e-15,
                        max_step=2*pi/steps)
        assert sol.success
        state = sol.y[:,-1]
        max_norm = max(max_norm,eps*np.max(np.linalg.norm(sol.y[:2],axis=0)))
    # ||M(x)||_2 <= 3||x||, since the eigenvalues are -2y +/- ||x||.
    assert 3*max_norm*(1+eta*max_norm**2)<1
    assert np.linalg.norm(state[3:]) < 5e-13
    return float(state[2]/eps**(3 if double else 1))


def witness_tests():
    rows=[]
    for rho,eta,doubled in [(.8,0,False),(1.2,0,False),(1,0,True),(1,5,True)]:
        target = (24*pi*(5/3+2*pi*pi/9-eta) if doubled else 4*pi*(rho-1))
        results=[]
        for eps in (.01,.005,.0025,.00125):
            coarse,fine = [original_cash(eps,rho,eta,doubled,n) for n in (96,192)]
            assert abs(coarse-fine)<2e-5*max(1,abs(target))
            assert fine*target > 0
            results.append([eps,round(fine,8)])
        err = [abs(r[1]/target-1) for r in results]
        assert err[-1] < err[0] and err[-1] < .06
        rows.append(dict(rho=rho,eta=eta,power=5 if doubled else 3,
                         limit=round(target,8), scaled_costs=results))
    return rows


def memory_cash(n, rho, order):
    """Closed-form linear mode responses and direct price quadrature, T=V=kappa=1."""
    nu = 2+2*pi*n
    rates = np.array([.45,2.35])
    mats = np.array([[[1.,.3],[.3,.9]], [[.8,-.25],[-.25,1.6]]])
    assert np.linalg.norm(mats[0]@mats[1]-mats[1]@mats[0])>1e-3
    D = np.einsum("a,aij->ij",rates,mats)
    J = np.array([[0.,-1.],[1.,0.]])
    nodes,weights=leggauss(order)
    nodes=(nodes+1)/2
    weights=weights/2
    X=np.zeros((2,2))
    cost=0.
    volume=np.zeros(2)
    for piece in (0,1,2):
        # Times here are local to each of the three legs.
        if piece==1:
            dt=2*pi/nu
            t=((np.arange(n)[:,None]+nodes)*dt).ravel()
            weights_t=np.tile(weights*dt,n)
            end=n*dt
            t=np.append(t,end)
            U=np.stack([-np.sin(nu*t),-np.cos(nu*t)],axis=1)
        else:
            t=np.append(nodes,1.)/nu
            weights_t=weights/nu
            U=np.tile([1.-piece,0.],(len(t),1))
        volume+=weights_t@U[:-1]
        modes=[]
        for m,a in enumerate(rates):
            b=a*rho
            if piece==1:
                periodic=(b*U+nu*U@J.T)/(b*b+nu*nu)
                start=(b*np.array([0.,-1.])+nu*np.array([1.,0.]))/(b*b+nu*nu)
                path=periodic+np.exp(-b*t[:,None])*(X[m]-start)
            else:
                path=X[m]+(U-b*X[m])*(-np.expm1(-b*t[:,None])/b)
            modes.append(path)
            X[m]=path[-1]
        L=np.einsum("mij,mtj->ti",mats,modes)
        Z=np.einsum("m,mij,mtj->ti",rates,mats,modes)@np.linalg.inv(D).T
        coef=np.sum((Z@D)*Z,axis=1)/np.maximum(np.linalg.norm(Z,axis=1),1e-100)
        quote=L+coef[:,None]*(Z@J.T)
        cost+=np.sum(np.sum(quote[:-1]*U[:-1],axis=1)*weights_t)
    assert np.linalg.norm(volume)<1e-12
    return float(nu**2*cost),np.trace(D)*(rho-1)/2


def mixture_tests():
    out=[]
    for rho in (.8,1.,1.2):
        samples=[]
        for j in (8,32,128):
            a,_=memory_cash(j,rho,14)
            b,target=memory_cash(j,rho,26)
            assert abs(a-b)<1e-8
            if rho>=1:
                assert b>=-1e-10
            samples.append([j,round(b,8)])
        assert abs(b-target)<.02
        if rho<1:
            assert b<0
        out.append(dict(rho=rho,limit=round(float(target),8),scaled_costs=samples))
    return out


def run():
    return {"symbolic":algebra(),"price_space":witness_tests(),"mixture":mixture_tests()}


if __name__=="__main__":
    print(json.dumps(run(),indent=2,allow_nan=False))
