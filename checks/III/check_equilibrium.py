"""Independent finite-anchor and deviation checks for GPC III."""
import json
from fractions import Fraction as F
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

D = np.array([-1.,0.,.01,.03])
Y = .0301
YC = .0299
R0 = .0005
# Uniform price is 2-y. The marginal value is 2-d_i-x.
# The equations below use X=x/r. A deviation is evaluated in unscaled quantities.


def rational_certificate():
    h, r, B = F(1,100), F(1,1000), F(51,50)
    assert F(101,100)/(1-r*F(101,100))<B
    for y in (F(0),h):
        assert (1+B*y)/(1+y-r*(1+B*y))<F(101,100)
    assert (1+r*B)/2<1
    P = (2*B/3)/(1-2*r*B/3)
    assert P<B
    Z = (B+2*P)/5
    P4 = Z/(1-r*Z)
    # Upper bound on normalized buyer 1 slope at the fourth entry.
    slope = (2*P+P4-2/(1+3*h))/3
    assert slope < -F(3,100)
    return {"worst_slope_bound":str(slope),"decimal":float(slope)}


def tight_certificate():
    """Check the scalar barriers of Proposition 13 using exact rational arithmetic."""
    r, h, yc, Y, B = map(F, ("0.0005", "0.01", "0.0299", "0.0301", "1.02"))
    pl, face, err = map(F, ("0.97", "0.48", "0.0011"))
    def ratio(u):
        return u/(1-r*u)
    def entry(z):
        return 2*z+ratio(z)

    # Before the freeze, p-U=r*p*U and U <= p <= B.
    assert r*B**2 < err and 1/(1+Y)>pl and 1/(1+h)>F("0.99")
    assert entry(face)<pl+F("0.99") and pl+face-err>3*face
    assert face+F("0.50")<F("0.99")
    # Square the positive radical bound 0.50/3**(3/2) > 0.576-0.48.
    assert F("0.50")**2 > 27*(F("0.576")-face)**2
    assert F("0.576")+face>B and pl+face>B

    # Enclose both incumbent ratios after contact, on both sides of entry.
    at_freeze=B*(1+h/yc)/2
    assert at_freeze<F("0.681") and ratio(at_freeze)<F("0.70")
    p1_high=ratio((1+B*Y)/(1+Y))
    p2_low=ratio(F("0.576")*yc/Y)
    p2_high=ratio((F("0.681")*yc+B*(Y-yc))/yc)
    assert p1_high<B and F("0.56")<p2_low<p2_high<F("0.70")
    assert entry(F("0.50"))<pl+F("0.56")
    assert entry(F("0.60"))>B+F("0.70")
    assert ratio(F("0.60"))<F("0.602")
    assert F("0.56")+F("0.50")>B and pl>F("0.70")
    assert r*(1+4*B*Y)<F("0.001")
    return dict(p1_upper=str(p1_high),p2_lower=str(p2_low),p2_upper=str(p2_high),
                anchor_upper=str(r*(1+4*B*Y)))


def entry_data(y,X,incumbents,new,r,d):
    old=np.array(incumbents,dtype=int)
    p=X[old]/(y-d[old]-r*X[old])
    k=len(old)
    rhs=np.sum(p)
    if k==1 or r==0:
        z=rhs/(2*k-1)
    else:
        # Solve for the new entrant's own slope. No limiting slope formula used at r>0.
        z=brentq(lambda a:k*a+(k-1)*a/(1-r*a)-rhs,0.,min(.9/r,rhs/k+1.e-6))
    assert 0<z and r*z<1.
    total=z+z/(1-r*z)
    val=np.zeros_like(X)
    val[old]=total-p
    val[new]=z
    return val


def segment(y0,y1,X,r,old,new=None,nstep=96,stop_at=None,d=D):
    active=list(old)
    initial=None
    if new is not None:
        initial=entry_data(y0,X,old,new,r,d)
        active.append(new)
    idx=np.array(active)
    def rhs(y,X):
        if y==y0 and initial is not None:
            return initial
        denom=y-d[idx]-r*X[idx]
        if min(denom)<=0: raise ArithmeticError("nonpositive surplus")
        R=X[idx]/denom
        out=np.zeros_like(X)
        out[idx]=R.sum()/(len(idx)-1)-R
        return out
    event=None
    if stop_at is not None:
        def event(y,x):
            return r*x[2]-stop_at
        event.terminal=True
        event.direction=1
    sol=solve_ivp(rhs,(y0,y1),X,dense_output=True,method="DOP853",rtol=1e-12,
                  atol=1e-14,events=event,max_step=(y1-y0)/nstep)
    assert sol.success
    if stop_at is not None: assert len(sol.t_events[0])==1
    return sol,idx,rhs


def profile(r,cap=None,nstep=96):
    a=segment(0,D[2],np.array([1.,0.,0.,0.]),r,[0],1,nstep)
    b=segment(D[2],D[3],a[0].y[:,-1],r,[0,1],2,nstep,cap)
    parts=[a,b]
    if cap is None:
        return parts,entry_data(D[3],b[0].y[:,-1],[0,1,2],3,r,D)
    c=segment(b[0].t[-1],D[3],b[0].y[:,-1],r,[0,1],None,nstep)
    e=segment(D[3],Y,c[0].y[:,-1],r,[0,1],3,nstep)
    return parts+[c,e],entry_data(D[3],c[0].y[:,-1],[0,1],3,r,D)


def graph(parts,r,step=120):
    y=[np.zeros(step)]
    x=[np.outer(np.linspace(0.,1.,step,endpoint=False),[r,0.,0.,0.])]
    for j,(sol,idx,fun) in enumerate(parts):
        grid=np.linspace(sol.t[0],sol.t[-1],step+(j==len(parts)-1),endpoint=(j==len(parts)-1))
        y.append(grid)
        x.append(r*sol.sol(grid).T)
    return np.concatenate(y),np.vstack(x)


def deviations(y,x,cap):
    q=x.sum(axis=1)
    worst=0.
    total=0
    for i in range(4):
        K=cap if i==2 else 1.
        rivals=q-x[:,i]
        r=q[:,None]-rivals[None,:]
        gain=(y[None,:]-D[i])*r-.5*r*r
        own=(y-D[i])*x[:,i]-.5*x[:,i]**2
        feasible=(r>=-2e-16)&(r<=K+2e-16)
        total+=int(feasible.sum())
        worst=max(worst,float((gain-own[:,None])[feasible].max()))
    assert worst<1.e-14
    return total,worst


def check_many():
    # Adversarial search for a failure of the three-buyer positivity claim.
    # Resolve logarithmically disparate scales in price space.
    min_slope=np.inf
    for h in np.geomspace(.002,2.,11):
        d=np.array([-1.,0.,h])
        for m in (.2,2.,20.,100.):
            # Limiting two-buyer allocation at the third entry is exact.
            sol,idx,rhs=segment(h,h*(1+m),np.array([1+h,h,0.]),0.,[0,1],2,100,d=d)
            slopes=np.stack([rhs(t,sol.sol(t)) for t in np.linspace(h,h*(1+m),351)])
            min_slope=min(min_slope,slopes.min())
    assert min_slope>0
    return float(min_slope)


def run():
    out={"loose_cap_certificate":rational_certificate(),"tight_cap_barriers":tight_certificate(),
         "three_buyer_min_slope":check_many()}
    base,_=profile(R0)
    cap=float(R0*base[1][0].sol(YC)[2])
    out["fixed_tight_cap"]=cap
    records=[]
    prior=None
    for r in (R0*.999,R0,R0*1.001):
        parts,v=profile(r,cap)
        _,loose=profile(r)
        fine,fv=profile(r,cap,192)
        assert np.max(abs(v-fv))<1.e-9
        assert abs(parts[1][0].t[-1]-fine[1][0].t[-1])<1.e-10
        assert loose[0]<-.03 and min(v[[0,1,3]])>0
        mn=float("inf")
        slack=float("inf")
        for sol,idx,rhs in parts:
            for y in np.linspace(sol.t[0],sol.t[-1],301):
                X=sol.sol(y)
                slope=rhs(y,X)
                mn=min(mn,float(min(slope[idx])))
                if 2 not in idx and y>D[2]:
                    slack=min(slack,float(sum(slope)-X[2]/(y-D[2]-r*X[2])))
        assert mn>0 and slack>0
        y,x=graph(parts,r)
        qb=x[-1].sum()
        assert qb<.001 and np.min(np.diff(x,axis=0))>=-1e-15
        count,worst=deviations(y,x,cap)
        if prior is not None:
            yy,xx=prior
            # Compare allocations at common prices and common fractions of the block.
            assert np.min(x[y==0]-xx[yy==0]) >= -1.e-13
            pos=np.unique(np.r_[y,yy])
            diff=np.stack([np.interp(pos,y,x[:,i])-np.interp(pos,yy,xx[:,i]) for i in range(4)])
            assert np.min(diff)>-1e-13
            assert diff.sum(axis=0).max() <= qb-xx[-1].sum()+1.e-13
        prior=y,x
        records.append(dict(opening=float(r),anchor=float(qb),cap_price_gap=float(parts[1][0].t[-1]),
                     loose_first_slope=float(loose[0]),tight_first_slope=float(v[0]),
                     min_slope=mn,min_cap_slack=slack,tests=count,max_sampled_gain=worst))
    out["profiles"]=records
    assert abs(records[1]["cap_price_gap"]-YC)<1e-10
    return out


if __name__=="__main__":
    print(json.dumps(run(),indent=2,allow_nan=False))
