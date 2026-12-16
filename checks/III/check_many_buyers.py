"""Independent tests for the arbitrary-N results in GPC III.

The limiting scalar quadrature and the allocation ODE share only problem data.
The finite tests integrate the original interior ratios with nonlinear marginal
losses, stop at cap events, and invert total quantity at the bottom of the band.
"""
import argparse
from fractions import Fraction as F
from functools import lru_cache
import json
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize_scalar
from scipy.special import roots_jacobi

@lru_cache(None)
def jacobi(n, order):
    b = 1 - 1/(n-1)
    x, w = roots_jacobi(order, 0., b)
    return (x+1)/2, w/2**(b+1)

def scalar_step(d, x, y, order=40):
    """A new entrant is the last coordinate. Remove the fractional power at entry."""
    n = len(d)
    h = y - d[-1]
    s0 = d[-1] - d[:-1]
    if h == 0:
        p = x[:-1]/s0
        p = np.r_[p, p.sum()/(2*n-3)]
        return x.copy(), p, p.sum()/(n-1)
    s = y - d
    u, wt = jacobi(n, order)
    sv = s0 + h*u[:,None]
    f = np.exp(np.log(s[:-1]/sv).sum(axis=1)/(n-1))
    w = h*h/(n-1)*np.dot(wt, f * (x[:-1]/sv).sum(axis=1))
    dw = (w*(1/s).sum()+h*(x[:-1]/s[:-1]).sum())/(n-1)
    X = np.r_[x[:-1]*s0, 0.]/s + dw - w/s
    assert abs(X.sum()-x.sum()-dw)<2.e-11*max(1.,abs(dw))
    p = X/s
    return X, p, p.sum()/(n-1)

def quadrature_check():
    from check_equilibrium import segment
    err = 0.
    for n in (3,4,6,10,19,32):
        d = np.r_[-.7,0.,np.linspace(.11,.9,n-2)]
        x = np.r_[.7, np.zeros(n-1)]
        u = x.copy()
        for j in range(1,n):
            b = d[j+1] if j+1<n else 1.1
            sol,idx,rhs = segment(d[j],b,u,0.,list(range(j)),j,28,d=d)
            for y in np.linspace(d[j],b,8):
                X,p,D = scalar_step(d[:j+1],x[:j+1],y)
                ode = sol.sol(y)
                err = max(err, max(abs(X-ode[idx])), max(abs(D-p-rhs(y,ode)[idx])))
                assert min(p)>0 and max(np.diff(p))<5.e-12
                assert 2*min(p)>=D-5.e-12
            u = sol.sol(b)
            x[:j+1] = X
    assert err<2.e-9
    return {"counts":[3,4,6,10,19,32],"max_absolute_error":float(err)}

def limiting(delta, Y=4., order=48):
    # P=10, d_2=0, d_3=1 and d_4=1.05. Only the four-buyer piece can fail.
    d = np.array([-delta,0.,1.,1.05])
    x = scalar_step(d[:3], np.array([1+delta,1.,0.]), d[3], order)[0]
    x = np.r_[x,0.]
    def margin(y):
        _,p,D = scalar_step(d,x,y,order)
        return D/p[0]-1
    return margin

def sample_minimum(f, lo=1.05, hi=4.):
    grid=np.linspace(lo,hi,81)
    v=np.array([f(y) for y in grid])
    cand=[(v[0],lo),(v[-1],hi)]
    for k in np.where((v[1:-1]<=v[:-2]) & (v[1:-1]<=v[2:]))[0]+1:
        z=minimize_scalar(f,bounds=(grid[k-1],grid[k+1]),method="bounded",
                          options={"xatol":1.e-12})
        cand.append((z.fun,z.x))
    return min(cand)

def critical_gap():
    data=[]
    for order in (48,96):
        z=brentq(lambda delta:sample_minimum(limiting(delta,order=order))[0],
                 .01,100.,xtol=3.e-12)
        value,y=sample_minimum(limiting(z,order=order))
        assert abs(value)<1.e-10
        data.append((z,y))
    assert abs(data[0][0]-data[1][0])<2.e-10
    grid=np.linspace(1.05,4.,120)
    tests=np.array([[f(y) for y in grid] for f in map(limiting,np.geomspace(.01,100.,24))])
    assert np.max(np.diff(tests,axis=0))<0
    f=limiting(100.)
    assert f(1.05)>0>f(4.)
    cross=brentq(f,1.05,4.)
    return {"sampled_critical_gap":float(z),"minimizer_y":float(y),
            "gap_100":{"entry_margin":float(f(1.05)),"first_crossing_y":float(cross),
                       "bottom_margin":float(f(4.))}}

def margins():
    # All displayed constants are exact rationals.
    a=F(1,100)
    p1=F("1.10")/(1-a*F("1.10"))
    p2=F("1.12")/(1-a*F("1.12"))
    assert p1<F("1.12") and p2<F("1.14")
    assert 2*F("1.12")**2/(1-F("1.12")*a)<4
    assert 4*a<F("0.10")
    assert 1-2*F(".04")>=F(".92")
    assert 1/(1-a)<F("1.02")
    assert F("1.8")>1+F(".5")/(1-a*F(".5"))
    assert F("1.12")+F("1.14")<3
    assert F(".9")+F(".5")>F("1.14")
    assert (F("1.8")+F(".5"))/2>=F("1.15")
    assert 2*F("1.14")<F("2.3")
    # A separated final price, d_N <= delta/20, d_{N-1} <= d_N/5.
    gamma = F(1,99)
    hi = F("1.05")/(F(".99")*(F(".80")-gamma))
    assert hi==F(525,391)<F("1.35")
    assert 4+gamma**2<F("2.001")**2
    assert 2/(2+gamma+F("2.001"))>F(".49")
    assert 2*F(2,3)*F(4,5)*F(6,7)==F(32,35)
    assert F("1.04")*4/(4-F("1.05"))<2
    assert (F(101,1)/F("101.05")+F(20,21))/3>F(".65")
    assert F(20,21)+F(".65")>F("1.5")
    # The finite four-buyer example, all 0 < r <= 0.001, all contact times.
    r,B,h,Y=map(F,[".001","1.02",".01",".0301"])
    def p(v):
        return v/(1-r*v)
    assert r*B**2<F(".0011")
    assert p(B)<F("1.04") and p((1+F("1.04")*Y)/(1+Y))<F("1.01")
    assert p(2*B/3)<F(".70") and p(F(".70"))<F(".702")
    assert F(".576")*3*h/Y>F(".56")
    assert p(B+F("1.04")*(Y-3*h)/(3*h))<F("1.04")
    assert 1+p(F(".50"))<F(".97")+F(".56")
    assert F("1.40")+p(F(".70"))>F("1.01")+F("1.04")
    assert F(".56")+F(".50")>F("1.01")
    assert F(".97")+F(".50")>F("1.04")
    assert F(".97")+F(".56")>F(".702")
    assert F(".02")*F(".05")==F(".051")-F(".05")
    return {"last_entry_upper":str(hi),"last_entry_lower_if_three":1.49,
            "cluster_factor":"32/35"}

def entry_bound(delta,a,b,e):
    """Verify (18) and the contradiction in (17) using exact rationals."""
    assert 0<a<=b/5 and b<=delta/20 and 0<e<=delta/100
    gamma=e/(delta+b-e)
    assert a/b+gamma<1
    upper=(delta+b)/((delta-e)*(1-a/b-gamma))
    assert upper<=F(525,391)
    assert 4+gamma**2<F('2.001')**2
    assert upper<F('1.49')<1+2/(2+gamma+F('2.001'))
    return upper


def finite_certificate(n):
    """Reconstruct all data from Table 2 before testing the float integration."""
    q,Y,b=map(F,['.006','.051','.05'])
    gaps=[F('.003')+F('.006')*i/max(n-4,1) for i in range(n-3)]+[b]
    for i in range(n):
        ai=F('.45')+F('.035')*((7*i+3)%11)
        bi=F('.1')+F('.025')*((5*i+2)%13)
        assert 0<ai and 0<bi and ai+q*bi<1
    upper=entry_bound(F(1),gaps[-2],b,q)
    assert Y<=F('.5') and Y-b<=F('.02')*b and q<=F('.01')
    R=q/(1+F('2.3')*Y)
    total=F(0)
    for left,right in zip(gaps,gaps[1:]):
        cap=F('.0085')*R*min(left,right-left)
        total+=cap
        assert 0<cap<=R*(right-left)/2 and total<=F('.02')*R*left
    return str(upper),float(total)


def finite_path(n, r, steps, omit=False, collect=False):
    """Use the actual nonlinear loss A_i=a_i*x+b_i*x**2.
    Each market has the same q, d_N and Y. Drop just the last middle cap
    on the control path and return the required slope at the next entry.
    """
    q, Y = .006,.051
    d = np.r_[-1.,0.,np.linspace(.003,.009,n-3),.05]
    idx = np.arange(n)
    a = .45+.35*((idx*7+3)%11)/10
    b = .1+.3*((idx*5+2)%13)/12
    assert max(a+q*b)<1.
    K = np.full(n,1.)
    R = q/(1+2.3*Y)
    eta = .02
    for j in range(2,n-1):
        # A concrete point in the sufficient capacity region.
        K[j]=R*eta*.85*min(d[j],d[j+1]-d[j])/2
        assert K[j]<=.5*R*(d[j+1]-d[j])
        assert K[2:j+1].sum()<=R*eta*d[j]
    assert Y-d[-1]<=eta*d[-1]+1.e-15 and Y<=.50
    if omit:
        K[-2]=1.
    X = np.zeros(n)
    X[0]=1.
    smallest=np.inf
    slack=np.inf
    frozen=[]
    hits=[]
    def ratios(y,X,I):
        z=X[I]
        return z/(y-d[I]-a[I]*r*z-b[I]*r**2*z**2)
    def evolve(left,right,active,new,cap):
        nonlocal X,smallest,slack
        I = np.array(active)
        if new is not None:
            old=I[:-1]
            k=len(old)
            p=ratios(left,X,old)
            z=brentq(lambda t:k*t+(k-1)*t/(1-a[new]*r*t)-p.sum(),0.,2.)
            entry=np.r_[z+z/(1-a[new]*r*z)-p,z]
            if omit and new==n-1:
                return float(entry[0])
        def fun(y,x):
            dx=np.zeros(n)
            if new is not None and y==left:
                dx[I]=entry
            else:
                v=ratios(y,x,I)
                dx[I]=v.sum()/(len(I)-1)-v
            return dx
        ev=None
        if cap:
            def ev(y,x):
                return r*x[new]-K[new]
            ev.terminal=True
            ev.direction=1
        sol=solve_ivp(fun,(left,right),X,method="DOP853",rtol=5.e-12,atol=1.e-15,
                      max_step=(right-left)/steps,events=ev,dense_output=collect)
        assert sol.success
        if cap:
            assert len(sol.t_events[0])==1 and left<sol.t[-1]<right
        if collect:
            for t in np.linspace(left,sol.t[-1],23):
                x=sol.sol(t)
                dx=fun(t,x)
                smallest=min(smallest,min(dx[I]))
                if frozen:
                    slack=min(slack,dx.sum()-max(ratios(t,x,np.array(frozen))))
        X=sol.y[:,-1]
        return sol.t[-1]
    for j in range(1,n):
        left=d[j]
        right=(d[j+1] if j+1<n else Y)
        active=[0,1] if j==1 else [0,1]+[i for i in range(2,j) if i not in frozen]+[j]
        cap=(K[j]<1.)
        t=evolve(left,right,active,j,cap)
        if omit and j==n-1:
            return t
        if cap:
            frozen.append(j)
            hits.append(t)
            evolve(t,right,[0,1],None,False)
    if collect:
        assert len(frozen)==n-3 and min(smallest,slack)>0.
        assert max(abs(r*X[2:-1]-K[2:-1]))<1.e-13
        return dict(r=float(r),total=float(r*sum(X)),contacts=len(hits),
                    min_active_slope=float(smallest),min_cap_slack=float(slack),
                    sum_middle_caps=float(sum(K[2:-1])))
    return float(r*sum(X)-q)

def finite_checks():
    rows=[]
    for n in (4,5,8,16,32):
        upper,cap_sum=finite_certificate(n)
        low,high=.006/(1+2.3*.051),.006/(1+1.15*.051)
        r=brentq(lambda v:finite_path(n,v,7),low,high,xtol=5.e-15)
        row=finite_path(n,r,18,collect=True)
        assert abs(row["total"]-.006)<1.e-12
        assert abs(row["sum_middle_caps"]-cap_sum)<1.e-18
        row["upper_at_last_entry"]=upper
        row["n"]=n
        row["omit_one_at_same_opening"]=finite_path(n,r,14,omit=True)
        assert row["omit_one_at_same_opening"]<0
        rows.append(row)
    return rows

def threshold_example():
    from check_equilibrium import segment, D, Y
    # Freeze exactly at the entry price. The inverse fixes q, not the opening.
    def at(r,c,steps):
        first=segment(0.,D[2],np.array([1.,0.,0.,0.]),r,[0],1,steps)[0]
        x=first.y[:,-1]
        if c>D[2]:
            x=segment(D[2],c,x,r,[0,1],2,steps)[0].y[:,-1]
        if c<D[3]:
            x=segment(c,D[3],x,r,[0,1],None,steps)[0].y[:,-1]
        end=segment(D[3],Y,x,r,[0,1],3,steps)[0].y[:,-1]
        return end.sum(),end[2]
    rows=[]
    for q in (.0001,.0005217170077194065,.001):
        caps=[]
        for c in np.linspace(.01,.03,9):
            root=brentq(lambda r:r*at(r,c,28)[0]-q,.75*q,q,xtol=5.e-16)
            total,X=at(root,c,64)
            assert abs(root*total-q)<1.e-13
            caps.append(float(root*X))
        assert min(np.diff(caps))>0
        rows.append(dict(q=q,opening_at_boundary=float(root),K_max=caps[-1],
                         cap_share=caps[-1]/q))
    total,X=at(0.,D[3],64)
    assert 0<5.606026388573304e-6<rows[1]["K_max"]
    return {"limiting_share":float(X/total),"fixed_anchors":rows}


def certified_dip(M=1024):
    """Rational enclosures for D-p_1, including both endpoints of the last piece."""
    from sympy import integer_nthroot
    def point(x):
        return F(x), F(x)
    def plus(a,b):
        return a[0]+b[0],a[1]+b[1]
    def times(a,c):
        return tuple(sorted([c*a[0],c*a[1]]))
    def dot(coef,A):
        z=point(0)
        for c,u in zip(coef,A):
            z=plus(z,times(u,c))
        return z
    def leg(d,X,b):
        m=len(X)
        h=b-d[-1]
        s=[b-v for v in d]
        s0=[d[-1]-v for v in d[:-1]]
        scale=10**10
        def factor(j,bound):
            u=F(j,M)**m
            den=[z+h*u for z in s0]
            ratio=F(1)
            for j,z in enumerate(den):
                ratio*=s[j]/z
            val=ratio*(scale*sum(v[bound]/z for v,z in zip(X,den)))**m
            return int(integer_nthroot(val.numerator//val.denominator,m)[0])+bound
        power=2*m
        W=tuple(h*h*sum(((j+1)**power-j**power)*factor(j+1-i,i)
                   for j in range(M))/(scale*power*M**power) for i in (0,1))
        # Reconstruct X_i(b) from X_i(a) and W(b) with rational coefficients.
        L=sum(1/z for z in s)/m
        base=dot([h/(m*z) for z in s],X)
        A=[plus(base,times(W,L-1/z)) for z in s]
        for i in range(m):
            A[i]=plus(A[i],times(X[i],s0[i]/s[i]))
        assert min(v[0] for v in A)>0
        return A
    d=list(map(F,[-1,0,1,"1.05"]))
    x=leg(d[:3],[point(2),point(1)],d[3])
    R=[times(u,1/(d[3]-di)) for u,di in zip(x,d)]
    vals=[dot([F(-3,5),F(2,5),F(2,5)],R)]
    for y in (F(5,3),F(4)):
        X=leg(d,x,y)
        vals.append(dot([F(-2 if i==0 else 1,3)/(y-di) for i,di in enumerate(d)],X))
    assert vals[0][0]>0>vals[1][1] and vals[2][0]>0
    # Round endpoints outwards to six decimals for reporting.
    def outer(v):
        return [int(v[0]*10**6//1)/1.e6, -int(-v[1]*10**6//1)/1.e6]
    return {"cells":M,"y":["21/20+","5/3","4"],"D_minus_p1":[outer(v) for v in vals]}

def map_certificate():
    """Check the constants of the finite contact map with exact fractions."""
    eta = F('.01')
    assert F('1.04')**2 / (1-F('1.04')*eta)<F('1.1')
    assert 1/(1+F('.10'))>F('.9')
    assert (1+F('1.052')*F('.10'))/(1+F('.10'))<F('1.02')
    assert F('1.02')+F('1.1')*eta<F('1.032')<F('1.04')
    assert F('1.04')+F('1.1')*eta<F('1.052')
    assert F('.75')+F('1.1')*eta<F('.762')<F('.9')
    assert F('1.032')+F('1.052')<F('2.1')<3*F('.75')
    assert (F('1.052')+F('.762'))/2<F('1.5')*F('.9')
    assert F('.9')+F('.45')>F('1.052')
    assert F('.9')-F('1.052')/10>0
    assert F('.39')*100-F('1.1')/3>38
    q,h,a,b,Y=map(F, ['.00005','.002','.01','.05','.051'])
    assert q**2 <= (F('.01')**2)*(h/Y)**3
    for left,right in [(h,a),(a,b)]:
        assert 2*right+3*left/right<1
        entry_bound(F(1),left,right,q)
    return [float(F('.45')*diff/(1+F('2.1')*Y)) for diff in [a-h,b-a]]


def contact_pair(u, v, steps=12):
    """Fixed positive supply, A_i=x. u and v are fractions of the contact intervals."""
    from check_equilibrium import segment
    d=np.array([-1.,0.,.002,.010,.050])
    q,Y=.00005,.051
    def at(r, resolution):
        x=np.array([1.,0.,0.,0.,0.])
        pieces=[]
        def add(start,stop,new):
            nonlocal x
            if start==stop:
                return
            old = [0] if new==1 else [0,1]
            sol,idx,rhs=segment(start,stop,x,r,old,new,resolution,d=d)
            x=sol.y[:,-1]
            pieces.append((sol,idx,rhs))
        add(0.,d[2],1)
        for j,t in [(2,u),(3,v)]:
            c=d[j] if t==0 else (d[j+1] if t==1 else d[j]+t*(d[j+1]-d[j]))
            add(d[j],c,j)
            add(c,d[j+1],None)
        add(d[4],Y,4)
        return x,pieces
    r=brentq(lambda r:r*at(r,steps)[0].sum()-q,q/(1+2.1*Y),q,xtol=1.e-17)
    x,pieces=at(r,2*steps)
    assert abs(r*x.sum()-q)<2.e-14
    assert (x[2]==0)==(u==0) and (x[3]==0)==(v==0)
    for sol,idx,rhs in pieces:
        for y in np.linspace(sol.t[0],sol.t[-1],9):
            z=sol.sol(y)
            dx=rhs(y,z)
            assert min(dx[idx])>0.
            for i in (2,3):
                if i not in idx and z[i]>0.:
                    assert dx.sum()>z[i]/(y-d[i]-r*z[i])
    return np.array([x[2],x[3]])*r/q


def region_table(n=24):
    """Two outer edges of the closure with a simultaneous cap and entry."""
    region=map_certificate()
    print('fraction x3 y3 x4 y4')
    for t in np.linspace(0.,1.,n+1):
        a=contact_pair(1.,t)
        b=contact_pair(t,1.)
        assert a[0]>region[0] and b[1]>region[1]
        if t==1.:
            assert np.array_equal(a,b)
        print(f"{t:.7f}", *(f"{x:.8f}" for x in 1000*np.r_[a,b]))


def region_check():
    bounds=map_certificate()
    pts={}
    for u,v in [(1.,0.),(0.,1.),(1.,1.),(.5,.5)]:
        a=contact_pair(u,v)
        b=contact_pair(u,v,steps=36)
        assert np.max(abs(a-b))<1.e-11
        if u==1.:
            assert a[0]>bounds[0]
        if v==1.:
            assert a[1]>bounds[1]
        pts[f"{u:g},{v:g}"]=a.tolist()
    # Keep c_3=d_4 and the original terminal quantity, then invert the fourth
    # capacity on that face. The earlier third capacity is now too large.
    # This path is an illustration. Corollary 23 excludes all other paths.
    k3,k4=pts["1,1"]
    target=.99*k4
    v=brentq(lambda t:contact_pair(1.,t)[1]-target,.5,1.,xtol=1.e-12)
    reduced=contact_pair(1.,v,steps=36)
    assert abs(reduced[1]-target)<1.e-12 and reduced[0]<k3
    assert pts["1,0"][0]<k3 and pts["0,1"][1]>k4
    low=pts["0.5,0.5"][0]
    for first,second in [(.5,1.),(1.,.5)]:
        assert low<contact_pair(first,second)[0]<k3
    return {"q":.00005,"inner_box_shares":bounds,"shares_by_contact_fractions":pts,
            "one_percent_cut_on_c3_face":{"new_fourth_share":target,
                "required_third_share":float(reduced[0]),
                "original_third_share":k3, "fourth_contact_fraction":v}}


def run():
    return dict(rational=margins(),scalar=quadrature_check(),
                dip=certified_dip(),transition=critical_gap(),finite=finite_checks(),
                threshold=threshold_example(),region=region_check())


def figure_table():
    """Recreate the PGFPlots table for Figure 1, including the fitted gap."""
    critical = critical_gap()["sampled_critical_gap"]
    margins = [limiting(delta) for delta in (.2, critical, 1.)]
    print("gap small critical large")
    for y in np.r_[np.linspace(1.05, 1.8, 51), np.linspace(1.8, 4., 41)[1:]]:
        print(f"{y:.5f}", *(f"{f(y):.7f}" for f in margins))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    tables = parser.add_mutually_exclusive_group()
    tables.add_argument("--region", action="store_true",
                        help="print the outer boundary data embedded in Figure 2")
    tables.add_argument("--figure", action="store_true",
                        help="print the data embedded in Figure 1 instead of the JSON checks")
    args = parser.parse_args()
    if args.figure:
        figure_table()
    elif args.region:
        region_table()
    else:
        print(json.dumps(run(), indent=2, allow_nan=False))
