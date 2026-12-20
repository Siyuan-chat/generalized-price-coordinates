"""Capacity checks for GPC III, Section 10. No external data.

All quantities in the numerical solver are divided by q. The price gap
and loss A_i=x are in the units of the manuscript. The analytical tests
apply to the larger class of marginal losses in the paper. Sampled signs
and root finding are not a certificate covering a continuum of prices.
"""
from fractions import Fraction as F
from itertools import combinations
from math import log1p, expm1
import json
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


def max_sum(w, k):
    """Return the maximum in the aggregate formula and one maximizing prefix."""
    order = sorted(range(len(k)), key=lambda i: w[i]+k[i], reverse=True)
    # Subtract just the omitted capacities to reduce cancellation.
    prefix = np.cumsum(w[order])
    tail = np.r_[np.cumsum(k[order[:0:-1]])[::-1], 0.]
    f = (prefix[1:]-tail[1:])/np.arange(1, len(w))
    best = int(f.argmax())
    return float(f[best]), order[:best+2]


def aggregate_exact():
    # Compare prefix sorting, subset enumeration and the sum of minima.
    # Include ties and ceilings. Some data can have w_i>Q, so test the
    # raw algebraic identity before restricting to a candidate path.
    from random import Random
    rng = Random(12015)
    cases = 0
    for n in range(2, 9):
        for trial in range(20):
            k = [F(rng.randint(1, 30), 15) for _ in range(n)]
            H = [sum(k)-a for a in k]
            w = [h*F(rng.randint(0, 10), 10) for h in H]
            if trial == 0:
                w = H[:]
            if trial == 1:
                w = [F(0)]*n
            t = [a+b for a, b in zip(k, w)]
            direct = max((sum(J)-sum(k))/(size-1) for size in range(2,n+1)
                         for J in combinations(t, size))
            pref = sorted(t, reverse=True)
            fast = max((sum(pref[:j])-sum(k))/(j-1) for j in range(2,n+1))
            assert direct == fast == sum(min(cap, fast-a) for cap,a in zip(k,w))
            Q, _ = max_sum(np.array(w,dtype=float), np.array(k,dtype=float))
            assert abs(Q-float(direct))<1.e-12
            cases += 1
    return cases


def region(d, Y, q, loss=1.):
    """Return coefficients multiplying the remaining quantity in the sufficient bound."""
    delta = -d[0]
    e = loss*q
    assert 2*e<delta
    eps = e/(delta-2*e)
    assert eps <= .05*(d[2]/Y)**1.5
    C = 1+eps
    row = []
    for a,b in zip(d[2:-1],d[3:]):
        B = delta+(1+C)*b+(1+1/C)*(delta+b)*expm1(
            C*C*log1p((Y-b)/(delta+b)))
        row.append((b-a)/(2*B+b-a))
    return np.array(row)


def direct_bounds():
    # Rational checks on the constants in the barrier proof.
    C, m = F(21,20), F(2,5)
    assert 1-C**2*(m+F(1,2))>0 and 2*C**2-1<2
    assert C+C**2<3 and F(3)>2+F(1,20)
    assert m*20-C/3>6 and 2*C**2<3
    # A finite example on a long band, covering all capacities used below.
    # The inequality on eps is checked without evaluating a fractional power.
    Y,q,delta,h=map(F,['1.12','.0002','.2','1'])
    assert (q/(delta-2*q))**2 <= F(1,400)*(h/Y)**3
    # z^(C^2) <= z/(1-(C^2-1)(z-1)) by log(z)<=z-1 and exp(t)<=1/(1-t).
    # This gives rational lower bounds without a transcendental comparison.
    C=1+q/(delta-2*q)
    S=F('.01')+F('.0099')
    assert F('.70')>2*(delta+Y)*(1-S)/(2*delta+3*Y)
    assert F('.46')>C*Y*(1-S)/(delta+(1+C)*Y)
    bounds=[]
    for b in map(F,['1.05','1.10']):
        z=(delta+Y)/(delta+b)
        t=(C*C-1)*(z-1)
        assert 0<=t<1
        B=delta+(1+C)*b+(1+1/C)*(delta+b)*(z/(1-t)-1)
        bound=F('.05')/(2*B+F('.05'))
        assert bound>F('.01')
        bounds.append(bound)
    coeff = region([-.2,0.,1.,1.05,1.1],float(Y),float(q))
    assert all(a>=float(b) for a,b in zip(coeff,bounds))
    # Constants for the simpler independent bounds.
    assert F(41,400)*F(2,3)/F('2.7')<F(1,39)
    assert (F('1.05')+F('1.05')**2)*F(39,38)<F(9,4)
    # A deliberately excluded market at the final entry of five buyers.
    a,b,q=map(F,['.01','.05','.00005'])
    assert b<=F(1,20) and a<=b/5 and q<=F(1,100)
    upper=(b-a)/(1+b-q)
    assert F(1,25)>upper
    return {"fractions_of_remaining_supply":coeff.tolist(),
            "rational_lower_bounds":list(map(str,bounds)),
            "necessary_fourth_share_at_most":str(upper)}



def score(d, Y, q, k, loss=1.):
    """Dimensionless score for middle buyers. Input k contains K_i/q, not K_i.
    The band and the increasing marginal losses must satisfy the paper's
    hypotheses. The upper comparison needs forced successive contacts.
    The lower one uses the stated supply restriction. No root finding.
    Floating-point comparisons near equality need separate certification.
    """
    d,k=np.asarray(d,float),np.asarray(k,float)
    assert len(d)==len(k)>=4 and q>0 and loss>0 and d[1]==0
    assert np.all(np.diff(d)>0) and d[-1]<Y and min(k)>0 and min(k[:2])>1
    delta,e=-d[0],q*loss
    assert 2*e<delta
    eps=e/(delta-2*e)
    # r, lower_rate are divided by q.
    r=(delta+Y)/((delta-e)*(delta+2*Y))
    lower_rate=max(1-(2+eps)*r*Y,0.)/delta
    lower=delta*(lower_rate-eps*r/2)
    upper=delta*r*(1+eps/2)
    previous=0.
    rows=[]
    forced=True
    for j in range(2,len(k)-1):
        a,b=d[j],d[j+1]
        z=(b-a)/a
        if z<.01:
            # Series of the integral of s^2 / sqrt(1+z*s^2) on [0,1].
            coeff,acc=1.,0.
            for h in range(10):
                acc+=coeff/(2*h+3)
                coeff*=-z*(2*h+1)/(2*h+2)
            beta=z*acc/np.sqrt(1+z)
        else:
            beta=(1-np.arcsinh(np.sqrt(z))/np.sqrt(z*(1+z)))/2
        alpha=(b-a+a*beta)/2
        gamma=e/(delta+b-e)
        forced=forced and a/b+gamma<1 and (
            1+2/(2+gamma+np.hypot(2,gamma)) >
            (delta+b)/((delta-e)*(1-a/b-gamma)))
        rows.append(dict(buyer=j+1,alpha=float(alpha),beta=float(beta),
                         score=float(delta*(k[j]+beta*previous)/alpha),
                         sufficient_limit=float(lower*alpha/delta-beta*previous),
                         ordered_limit=float(upper*alpha/delta-beta*previous)))
        previous+=k[j]
    return dict(value=max(row['score'] for row in rows),lower=float(lower),
                upper=float(upper),lower_hypothesis=bool(eps<=.05*(d[2]/Y)**1.5),
                forced_by_count=bool(forced),rows=rows)


def narrow_bounds():
    """Rational enclosures for both sides of the five-buyer comparison."""
    Y,e=F('.051'),F('.00005')
    eps=e/(1-2*e)
    assert eps**2<=F(1,400)*(F('.002')/Y)**3
    assert e<=F(1,100)
    for a,b in [(F('.002'),F('.01')),(F('.01'),F('.05'))]:
        assert a==b/5 and b<=F(1,20)
    r=(1+Y)/((1-e)*(1+2*Y))
    cm=1-(2+eps)*r*Y-eps*r/2
    cp=(1+eps/2)*r
    assert 0<cm<cp
    # asinh(2)/sqrt(20) = atanh(2/sqrt(5))/sqrt(20).
    m=90
    lo=sum(F(4,5)**j/(2*j+1) for j in range(m))/5
    hi=lo+F(4,5)**m/(2*m+1)
    assert F('.32280670')<lo<hi<F('.32280671')
    limits=[]
    for a,used in [(F('.002'),F(0)),(F('.01'),F('.001'))]:
        guaranteed=cm*a*(9-hi)/4-(1-lo)*used/2
        ceiling=cp*a*(9-lo)/4-(1-hi)*used/2
        limits.append((guaranteed,ceiling))
    assert F('.001')<F('.00391')<limits[0][0]<limits[0][1]<F('.00414')<F('.0042')
    assert F('.0192434')<limits[1][0]<limits[1][1]<F('.0203520')
    assert F('.01924')<limits[1][0] and limits[1][1]<F('.02036')
    inside=score(*markets()['narrow_inside'])
    outside=score(*markets()['narrow_outside'])
    assert inside['value']<inside['lower'] and inside['lower_hypothesis']
    assert outside['value']>outside['upper'] and outside['forced_by_count']
    for j,pair in enumerate(limits):
        row=inside['rows'][j]
        assert abs(float(pair[0])-row['sufficient_limit'])<1.e-11
        assert abs(float(pair[1])-row['ordered_limit'])<1.e-11
    return dict(terms=m,guaranteed_fourth_share="0.0192434",
                necessary_fourth_share_below="0.0203520",
                inside=inside,outside_value=outside['value'])


def solve(d, Y, q, k, u, floor=.5, steps=12, inspect=False):
    """Integrate the auxiliary variables, with no prescribed contact order.
    On every entry interval y=a+(b-a)t^2 for 0<=t<=1. The program stops
    a coordinate at its ceiling and re-enables it when a new buyer enters.
    The reported margin uses one-sided interior samples away from entries.
    """
    d,k = np.asarray(d,float),np.asarray(k,float)
    assert 0<=u<=min(1.,k[0]) and 0<floor<=1
    w=np.array([0.,u])
    previous=u
    pieces=[]
    for n in range(2,len(d)+1):
        a=d[n-1]
        length=(d[n] if n<len(d) else Y)-a
        K=k[:n]
        H=np.array([sum(K[:i])+sum(K[i+1:]) for i in range(n)])
        if n>2:
            w=np.r_[w,previous]
        assert max(w-H)<5.e-12
        assert abs(max_sum(w,K)[0]-previous)<2.e-11
        def build(a,length,gaps,K):
            def values(t,w):
                Q,I=max_sum(w,K)
                X=np.clip(Q-w,0.,K)
                s=a-gaps+length*t*t
                R=X/np.maximum(s-q*X,floor*s)
                return Q,I,X,s,R
            return values
        val=build(a,length,d[:n],K)
        # Integrate pieces with a stopped coordinate exactly pinned at H.
        start=0.
        while start<1.-1.e-14:
            stopped=w>=H-2.e-14
            w[stopped]=H[stopped]
            def rhs(t,z):
                if t==0:
                    return np.zeros_like(z)
                return np.where(stopped,0.,2*length*t*val(t,z)[-1])
            events=[]
            for i in np.flatnonzero(~stopped):
                def hit(t,z,i=i):
                    return H[i]-z[i]
                hit.direction=-1
                hit.terminal=True
                events.append(hit)
            sol=solve_ivp(rhs,(start,1.),w,method='DOP853',rtol=8.e-12,atol=4.e-14,
                          dense_output=inspect,events=events,max_step=1/steps)
            assert sol.success
            if inspect:
                pieces.append((a,length,val,sol,stopped,K,H))
            w=sol.y[:,-1].copy()
            assert sol.t[-1]>start
            start=sol.t[-1]
            if sol.status==1:
                hit_id=next(i for i,v in enumerate(sol.t_events) if len(v))
                j=np.flatnonzero(~stopped)[hit_id]
                w[j]=H[j]
        previous=max_sum(w,K)[0]
    if inspect:
        return previous,pieces
    return previous

def sample(pieces, q):
    hits={}
    low=np.inf
    min_g=np.inf
    bad=0.
    max_active=0
    prev=0.
    for a,h,val,sol,stop,K,H in pieces:
        lo,hi=sol.t[0],sol.t[-1]
        for t in np.linspace(max(lo,1.e-4),hi,203):
            w=sol.sol(t)
            Q,I,X,s,R=val(t,w)
            assert max(w-Q)<2.e-8 and min(X)>=0
            assert abs(sum(X)-Q)<1.e-8 and Q>=prev-5.e-10
            prev=Q
            D=sum(np.where(stop,0.,R)[I])/(len(I)-1)
            low=min(low,D-max(R))
            if max(X)>0:
                min_g=min(min_g, min(1-q*X/s))
            bad=max(bad,max(np.where(stop,R,0.)))
            max_active=max(max_active,len(I))
        # Locate contacts bracketed on a piece in these test markets.
        # Interior reversals require a separate search in general.
        for i in range(len(K)):
            if i in hits:
                continue
            def dist(t):
                w=sol.sol(t)
                return max_sum(w,K)[0]-w[i]-K[i]
            if dist(lo)<0<=dist(hi):
                t=brentq(dist,lo,hi,xtol=3.e-14)
                hits[i]=float(a+h*t*t)
    return dict(contacts={str(i+1):v for i,v in hits.items()},
                sampled_min_margin=float(low),largest_active=max_active,
                sampled_ceiling_loss=float(bad),sampled_floor_ratio=float(min_g),
                final_shares=X.tolist())


def invert(d,Y,q,k,steps=10):
    """For the examples with an isolated terminal crossing. A plateau would
    require the generalized inverse, as discussed in the paper."""
    def root(u):
        return solve(d,Y,q,k,u,steps=steps)-1
    u=brentq(root,0.,min(1.,k[0]),xtol=1.e-13)
    total,pieces=solve(d,Y,q,k,u,steps=steps,inspect=True)
    assert abs(total-1)<2.e-8
    return dict(opening_share=float(u),**sample(pieces,q))


def markets():
    return {
        'direct':([-.2,0.,1.,1.05,1.1],1.12,.0002,[.70,.46,.01,.0099,.003]),
        'overlap':([-.2,0.,1.,1.05,1.1],1.12,.0002,[2,2,.019,2,2]),
        'leader':([-.5,0.,1.],1.2,.0002,[.545,2,2]),
        'fourth_failure':([-1.,0.,.01,.03],.0301,.0005,[2.]*4),
        'interior_failure':([-1.,0.,1.,1.05],4.,.0001,[2.]*4),
        'narrow_inside':([-1.,0.,.002,.010,.050],.051,.00005,[2.,2.,.001,.01924,2.]),
        'narrow_outside':([-1.,0.,.002,.010,.050],.051,.00005,[2.,2.,.001,.02036,2.]),
        'late_exclusion':([-1.,0.,.002,.01,.05],.051,.00005,[2.,2.,.001,.04,2.]),
    }


def independent(market,row):
    """Restart the original allocation equations with the recovered opening.
    No max or prefix formula is used. Check cap values and terminal allocations."""
    from check_equilibrium import segment
    d,Y,q,k = market
    d=np.array(d)
    opening=row['opening_share']
    x=np.zeros(len(d))
    x[0]=opening
    events={d[i]:("enter",i) for i in range(1,len(d))}
    for label,value in row["contacts"].items():
        assert value not in events
        events[value]=('cap',int(label)-1)
    grid=sorted(events)+[Y]
    I=[0]
    err=0.
    for a,b in zip(grid,grid[1:]):
        kind,i=events[a]
        if kind=='cap':
            err=max(err,abs(x[i]-k[i]))
            I.remove(i)
        new=i if kind=='enter' else None
        sol=segment(a,b,x,q,I,new,42,d=d)[0]
        x=sol.y[:,-1]
        if new is not None:
            I.append(i)
    return float(max(err,max(abs(x-row["final_shares"])),abs(x.sum()-1)))


def exercise_limits():
    # In units of q the formal terminal map is flat at total capacity. The last
    # trial opening meets the target with stopped rates, which the test rejects.
    d,Y,q,k=[-1.,0.],2.,.02,[.55,.45]
    totals=[]
    for u in (0.,.1,.2,.3,.4,.5,.55):
        total,pieces=solve(d,Y,q,k,u,inspect=True)
        totals.append(float(total))
    assert min(np.diff(totals))>=-1.e-10 and max(abs(x-1.) for x in totals[-2:])<1.e-10
    info=sample(pieces,q)
    assert info['sampled_ceiling_loss']>0.
    # Vary a genuinely binding denominator floor. Check both orders.
    d,Y,q,k=[-.2,0.,.04],.08,.28,[3.,3.,3.]
    grid=np.array([[solve(d,Y,q,k,u,floor=f) for u in (.15,.30,.45)]
                   for f in (1.,.75,.5,.25)])
    assert min(np.diff(grid,axis=0).ravel())>=-1.e-10
    assert min(np.diff(grid,axis=1).ravel())>0.
    assert grid[-1,-1]>grid[0,-1]+.01
    return dict(terminal_plateau=totals,cutoff_totals=grid.tolist())



def section_endpoints():
    """Numerical sections with fixed K_3/q. On the top face c4=d5,
    invert c3. If the lower endpoint is positive, invert c4 on c3=d4.
    Each evaluation of contact_pair already inverts terminal supply.
    """
    from check_many_buyers import contact_pair
    def section(k3,steps):
        def pair(u,v):
            return contact_pair(u,v,steps=steps)
        if k3>pair(1.,1.)[0]:
            return None
        upper_u=brentq(lambda u:pair(u,1.)[0]-k3,0.,1.,xtol=1.e-13)
        upper=pair(upper_u,1.)
        assert abs(upper[0]-k3)<2.e-12
        lower_v=0.
        lower=0.
        if k3>pair(1.,0.)[0]:
            lower_v=brentq(lambda v:pair(1.,v)[0]-k3,0.,1.,xtol=1.e-13)
            values=pair(1.,lower_v)
            assert abs(values[0]-k3)<2.e-12
            lower=values[1]
        assert 0<=lower<upper[1]
        return np.array([lower,upper[1],lower_v,upper_u])
    rows=[]
    for k3 in (.001,.00405,.0042):
        one=section(k3,9)
        two=section(k3,23)
        if k3==.0042:
            assert one is None and two is None
            rows.append(dict(third=k3,empty=True))
            continue
        assert max(abs(one-two))<2.e-10
        lower,upper,lower_v,upper_u=map(float,two)
        if k3==.001:
            assert lower==0 and .0192434<upper<.020352
        else:
            assert lower>0
        rows.append(dict(third=k3,empty=False,lower=lower,upper=upper,
                         lower_fourth_contact_fraction=lower_v,
                         upper_third_contact_fraction=upper_u))
    # The singleton is defined by exact simultaneous contacts. Its decimal
    # coordinates are only used for plotting, never to decide feasibility.
    k3,k4=map(float,contact_pair(1.,1.,steps=23))
    rows.insert(2,dict(third=k3,empty=False,lower=k4,upper=k4,
                       lower_fourth_contact_fraction=1.,upper_third_contact_fraction=1.))
    d,Y,q,_=markets()['narrow_inside']
    for row in rows:
        s=score(d,Y,q,[2.,2.,row['third'],.01,2.])
        assert s['forced_by_count'] and s['lower_hypothesis']
        x=s['rows'][0]['score']
        assert row['empty']==(x>s['upper'])
        if not row['empty']:
            fourth=s['rows'][1]
            row['outer_bound']=fourth['ordered_limit']
            row['inner_bound']=fourth['sufficient_limit'] if x<=s['lower'] else None
            assert row['upper']<=row['outer_bound']
            if row['inner_bound'] is not None:
                assert row['lower']==0. and row['upper']>row['inner_bound']
    return rows


def run():
    details={}
    for label,m in markets().items():
        d,Y,q,k=m
        rho=-d[0] if k[0]>=1 else min(np.diff(d))
        assert 3*q<=rho
        a=invert(*m,steps=9)
        b=invert(*m,steps=23)
        assert abs(a['opening_share']-b['opening_share'])<1.e-8
        assert a['contacts'].keys()==b['contacts'].keys()
        assert all(abs(a['contacts'][i]-v)<1.e-8 for i,v in b['contacts'].items())
        assert b['sampled_floor_ratio']>.5 and b['sampled_ceiling_loss']==0
        b['allocation_equation_error']=independent(m,b)
        assert b['allocation_equation_error']<1.e-8
        if label in ('direct','overlap','leader','narrow_inside'):
            assert b["sampled_min_margin"]>0
        else:
            assert b["sampled_min_margin"]<0
        details[label]=b
    assert set(details["direct"]["contacts"])=={"3","4","5"}
    assert details["overlap"]["largest_active"]==4
    assert 1.05<details["overlap"]["contacts"]["3"]<1.10
    assert 1.<details["leader"]["contacts"]["1"]<1.2
    return dict(aggregate_cases=aggregate_exact(),bounds=direct_bounds(),
                narrow=narrow_bounds(),sections=section_endpoints(),
                diagnostics=exercise_limits(),markets=details)


if __name__=="__main__":
    print(json.dumps(run(),indent=2,allow_nan=False))
