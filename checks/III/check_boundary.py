"""Reproduce the multivariate tests in GPC III.

Quantities are in shares of q and x is allocated quantity divided by q.
Only these test markets use A_i(y,x_actual) = x_actual. No external data.
Run with Python assertions enabled from this directory or the repo root.
"""
import itertools
import json
from fractions import Fraction as F

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


def prices(n):
    assert 4 <= n <= 9
    return np.r_[-1., 0., [.05/5**j for j in range(n-3, -1, -1)]]


def dual_algebra():
    """Verify the backward pairing, the cap update and the ratio barrier."""
    import sympy as sp
    a,b,f,R,H = sp.symbols('a b f R H', positive=True)
    # Rows integrate in decreasing y. Set r1 = 1 by homogeneity.
    w2=sp.Matrix([1,R])
    w3=sp.Matrix([1,R,H])
    A2=sp.Matrix([[0,b],[a,0]])
    A3=(sp.ones(3)/2-sp.eye(3))*sp.diag(a,b,f)
    cap=sp.Matrix([[1,0,1],[0,1,1]])
    assert cap.T*w2==w3.subs(H,1+R)
    assert A2.T*w2==sp.Matrix([a*R,b])
    dual=A3.T*w3
    assert all(sp.expand(v)==0 for v in
               2*dual-sp.Matrix([a*(R+H-1),b*(1+H-R),f*(1+R-H)]))
    ratio=dual[1]-R*dual[0]
    assert sp.expand(2*ratio-(b-a*R)*H+(R-1)*(b+a*R))==0
    assert sp.expand(ratio.subs(H,1+R)-(b-a*R**2))==0
    assert sp.expand(2*ratio.subs(R,1)-(b-a)*H)==0
    return True


def hypotheses(n,label):
    """Check supply and the bounds in the adjoint argument with fractions."""
    Y, q = F(51, 1000), F(1, 10**5 * 20**max(n-6, 0))
    d3 = F(1, 20 * 5**(n-3))
    d = prices(n)
    if label=='long_forced':
        Y, q = F(1), F(1,10**7)
    if label=='long_ordered':
        d = np.array([-1., 0., .12, .60, 1.6, 3.])
        d3, Y, q = F(3,25), F(9,2), F(1,10**4)
    else:
        # The entry count forces all middle contacts in these markets.
        assert q <= F(1,100)
        assert np.allclose(d[3:],5*d[2:-1]) and d[-1] <= .05
    assert d[2] == float(d3) and d[-1] < float(Y) < 10
    assert (q/(1-2*q))**2 <= (d3/Y)**3/400
    assert q <= F(1,22)
    assert F(1,22)+F(3,4)*F(1,21) < F(1,4)
    assert 1-2*q>F(3,4)
    return d, float(Y), float(q)


def dynamics(d, q, u, Y, t=None, caps=None, steps=10):
    """One forward pass. Specify either contact fractions t or actual cap shares.

    With t fixed, also propagate the derivatives in u and in all fractions.
    With caps fixed, find the contacts by events and integrate the opponent
    rates to form the signed residuals, including a missed deadline.
    """
    assert (caps is None) != (t is None)
    n, m = len(d), len(d)-3
    chart = caps is None
    if chart:
        t = np.asarray(t, float)
        assert len(t)==m and 0 < min(t) and max(t) <= 1
    else:
        caps = np.asarray(caps, float)
        assert len(caps)==m and min(caps)>0
    # First column is the state. In chart mode columns 1: are sensitivities.
    X = np.zeros((n, m+2 if chart else 1))
    X[0,0] = u
    if chart:
        X[0,1] = 1.
    signed = []

    def evolve(old, entrant, left, width, event=None, watch=None):
        if width == 0:
            return 0., 0.
        I = np.array(old + ([] if entrant is None else [entrant]))
        k = len(I)-1
        slope = None
        if entrant is not None:
            inc = I[:-1]
            gaps = left-d[inc]
            denom = gaps-q*X[inc,0]
            rhs0 = np.sum(X[inc,0]/denom)
            z0 = brentq(lambda z:k*z+(k-1)*z/(1-q*z)-rhs0,0.,rhs0,
                         xtol=5.e-15) if k>1 else rhs0
            slope = np.zeros_like(X)
            slope[inc,0]=z0+z0/(1-q*z0)-X[inc,0]/denom
            slope[entrant,0]=z0
            dr=(gaps/denom**2)[:,None]*X[inc,1:]
            dz=dr.sum(axis=0)/(k+(k-1)/(1-q*z0)**2)
            slope[inc,1:]=(1+1/(1-q*z0)**2)*dz-dr
            slope[entrant,1:]=dz

        def field(time, state):
            A = state[:-1].reshape(X.shape)
            if time==0 and slope is not None:
                return np.r_[slope.ravel(), slope[entrant,0]/(1-q*slope[entrant,0])]
            s = (left-d[I])+time
            g = s-q*A[I,0]
            assert min(g)>0
            rates = A[I]/g[:,None]
            if chart:
                rates[:,1:] *= (s/g)[:,None]
            out=np.zeros_like(A)
            out[I]=rates.sum(axis=0)/k-rates
            w=0. if watch is None else A[watch,0]/(left-d[watch]+time-q*A[watch,0])
            return np.r_[out.ravel(),w]

        stop = None
        if event is not None:
            def stop(time,state):
                return state[entrant]-event
            stop.terminal=True
            stop.direction=1
        sol=solve_ivp(field,(0.,width),np.r_[X.ravel(),0.],events=stop,
                      method='DOP853',rtol=2.e-12,atol=2.e-15,max_step=width/steps)
        assert sol.success
        X[:]=sol.y[:-1,-1].reshape(X.shape)
        return sol.t[-1], sol.y[-1,-1]

    evolve([0],1,0.,d[2])
    for j in range(2,n-1):
        a,b=d[j:j+2]
        h=b-a
        start=X[:,0].sum()
        if chart:
            length=h*t[j-2]
            evolve([0,1],j,a,length)
            I=[0,1,j]
            rates=X[I,0]/((a-d[I])+length-q*X[I,0])
            speed=rates.sum()/2-rates[2]
            assert speed>0
            # At a contact the two persistent slopes each rise by speed.
            X[I,j]+=h*speed*np.array([-1.,-1.,1.])
            evolve([0,1],None,a+length,h-length)
        else:
            length,w=evolve([0,1],j,a,h,event=caps[j-2],watch=j)
            rest=h-length
            more=0.
            if rest>1.e-14*h:
                _,more=evolve([0,1],None,a+length,rest,watch=j)
            signed.append(caps[j-2]-(X[:,0].sum()-start-w-more))
    evolve([0,1],n-1,d[-1],Y-d[-1])
    return X,np.array(signed)


def anchor(d,Y,q,t=None,caps=None,steps=10):
    def at(u):
        return dynamics(d,q,u,Y,t=t,caps=caps,steps=steps)
    u=brentq(lambda u:at(u)[0][:,0].sum()-1.,(.7 if Y<.06 else .01),1.,xtol=1.e-14)
    X,H=at(u)
    assert abs(X[:,0].sum()-1.)<5.e-12
    if caps is not None:
        return u,H
    T=X.sum(axis=0)
    L=X[2:-1,2:]
    v=X[2:-1,1]
    w=-T[2:]/T[1]
    J=L+np.outer(v,w)
    assert T[1]>=1. and np.all(w>0.) and np.all(v>0.)
    assert np.all(np.diag(L)>0.) and np.count_nonzero(np.triu(L,1))==0
    assert np.all(L[np.tril_indices(len(v),-1)]<0.)
    return u,X[2:-1,0],J,L,v,w


def original(d,Y,q,t,steps):
    """Independent verification by the old allocation integrator at fixed times."""
    from check_equilibrium import segment
    def terminal(u):
        x=np.zeros(len(d))
        x[0]=u
        def part(a,b,new):
            if b<=a:
                return
            old=[0] if new==1 else [0,1]
            x[:]=segment(a,b,x,q,old,new,nstep=steps,d=d)[0].y[:,-1]
        part(0.,d[2],1)
        for i,r in enumerate(t,2):
            end=d[i+1] if r==1 else d[i]+r*(d[i+1]-d[i])
            part(d[i],end,i)
            part(end,d[i+1],None)
        part(d[-1],Y,len(d)-1)
        return x
    u=brentq(lambda u:terminal(u).sum()-1.,(.7 if Y<.06 else .01),1.,xtol=1.e-14)
    return terminal(u)[2:-1]


def verify_case(t, label):
    t=np.asarray(t,float)
    n=len(t)+3
    d,Y,q=hypotheses(n,label)
    u,k,J,L,v,w=anchor(d,Y,q,t=t,steps=16)
    Jinv=np.linalg.inv(J)
    assert np.all(np.tril(Jinv)[np.tril_indices(len(t))]>0.)
    assert np.all(Jinv[np.triu_indices(len(t),1)]<0.)
    count=0
    for size in range(1,len(t)+1):
        for I in itertools.combinations(range(len(t)),size):
            block=np.ix_(I,I)
            assert np.linalg.det(J[block])>0.
            assert np.isclose(np.linalg.det(J[block])/np.prod(np.diag(L[block])),
                              1.+w[list(I)]@np.linalg.solve(L[block],v[list(I)]),
                              rtol=1.e-11,atol=1.e-14)
            count+=1
    u2,H=anchor(d,Y,q,caps=k,steps=15)
    assert abs(u-u2)<1.e-10
    assert np.all(H[t<1.]<0.) and np.all(np.abs(H[t==1.])<1.e-11)
    k0=original(d,Y,q,t,13)
    assert max(abs(k0-k))<1.e-10
    # Check the analytic matrix against the allocation implementation.
    h=1.e-4
    diffs=[]
    for idx in range(len(t)):
        e=np.eye(len(t))[idx]*h
        if t[idx]==1:
            col=(3*k0-4*original(d,Y,q,t-e,13)+original(d,Y,q,t-2*e,13))/(2*h)
        else:
            col=(original(d,Y,q,t+e,13)-original(d,Y,q,t-e,13))/(2*h)
        diffs.append(max(abs(J[:,idx]-col))/max(abs(J[:,idx])))
    assert max(diffs)<2.e-6
    row=dict(label=label,n=n,q=q,Y=Y,reservation_gaps=d.tolist(),contact_fractions=t.tolist(),opening=u,
             capacities=k.tolist(),signed_residuals=H.tolist(),principal_minors=count,
             matrix_check=float(max(diffs)),allocation_check=float(max(abs(k0-k))))
    if label=='fourth_face':
        # Signed tests at the facet and on both sides, using event detection.
        row.update(J=J.tolist(),inverse=Jinv.tolist(),
                   normalized_normal=(Jinv[1]/Jinv[1,1]).tolist())
        sides=[]
        for j in range(3):
            results=[]
            for sign in (-1.,1.):
                varied=k.copy()
                varied[j]*=1+sign*.001
                _,H1=anchor(d,Y,q,caps=varied,steps=16)
                results.append(float(max(H1)))
                assert (max(H1)>0)==(sign*Jinv[1,j]>0)
            sides.append(results)
        row['perturbations']=sides
    return row


def run():
    cases=[
        ([.57],'four'),
        ([.6,.42],'five'),
        ([.47,.64,.73],'six'),
        ([.6,1.,.55],'fourth_face'),
        ([1.,1.,1.],'corner'),
        ([.13,.64,.93,.36,.52],'eight'),
        ([.6,1.,.55],'long_forced'),
        ([.39,.81,1.],'long_ordered'),
    ]
    return {"units":"K/q, u/q and fractions of each contact interval",
            "dual_algebra":dual_algebra(),
            "cases":[verify_case(t,label) for t,label in cases]}


if __name__=='__main__':
    print(json.dumps(run(),indent=2,allow_nan=False))
