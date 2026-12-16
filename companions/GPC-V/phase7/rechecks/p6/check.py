"""Finite checks for notes 06. No third-party dependencies. No market data."""
from fractions import Fraction as F
import csv, random
from pathlib import Path
root=Path(__file__).resolve().parent
def write(name,headers,rows):
    with (root/name).open("w",newline="") as f:
        w=csv.writer(f);w.writerow(headers.split());w.writerows(rows)

def clip(x):return max(0,min(1,x))
def offers(m,case):
    n=m*m
    s=F(1,m)
    # h(pstar+x)=clip((a+rho/2+z-x)/(1+rho)), a=v-p0.
    # Here pstar=p0-rho/2 is the symmetric clearing price.
    rho={'weak':s,'fixed':F(1,4)}.get(case,0)
    result=[]
    for j in range(-n,n):
        a=F(2*j+1,2*n)
        if rho:
            z=clip(F(1,2)+a/rho)
        elif case=='reset' and abs(a)<=s:z=F(1,2)
        elif case in ('settled','reset'):z=int(a>0)
        else:z=clip(F(1,2)+int(case)*a)
        result.append(a+rho/2+z)
    return result,1+rho

def inverse(m,case):
    """Sweep the breakpoints of every exact individual demand."""
    p,b=offers(m,case)
    N=len(p);q=F(1,m*m);need=N*q
    assert sum(clip(a/b) for a in p)==N//2
    # After x=0, h_i declines with slope -1/b on [p_i-b,p_i].
    events={}
    for a in p:
        if a<=0: continue
        for x,sign in [(max(0,a-b),1),(a,-1)]:
            events[x]=events.get(x,0)+sign
    prev=F(0);d=0;count=0
    for x,step in sorted(events.items()):
        new=d+count*(x-prev)/b
        if new>=need:
            y=prev+(need-d)*b/count
            assert sum(clip((a-y)/b) for a in p)==N//2-need
            return y
        prev=x;d=new;count+=step
    raise ValueError(case)

def exact():
    rows=[];bounds=0
    for m in [4,8,16,32,64]:
        s=F(1,m);q=s*s;n=m*m;N=2*n
        cases=['settled','weak','fixed',0,m,m*m,'reset']
        ys=[inverse(m,c) for c in cases]
        rows.append([m,N,str(q),*map(str,ys),*[float(y/s) for y in ys]])
        print(m,'price/s',*[round(float(y/s),7) for y in ys])
        for case in cases:
            p,b=offers(m,case);rho=b-1
            if case=='reset':
                g2=sum(a*a for a in [F(2*j+1,2*n) for j in range(-m,m)])/N
                assert g2==s**3/F(3)-s/F(12*n*n)
                continue
            for x in (s/2,s,2*s,F(1,3)):
                actual=F(1,2)-sum(clip((a-x)/b) for a in p)/N
                if type(case)==int:
                    t=case
                    theo=x/(2*(1+t))+(F(t,4*(1+t))*max(0,x-F(1,2*t))**2 if t else 0)
                    assert abs(actual-theo)<=x/N
                else:
                    theo=rho*x/(2*b)+x*x/(4*b*b)
                    assert abs(actual-theo)<=x/(N*b)
                bounds+=1
    names='equilibrium weak_risk fixed_risk t0 tm tm2 reset'.split()
    write('finite.csv','m N q '+' '.join(names)+' '+' '.join(i+'_over_s' for i in names),rows)
    print('Exact demand inversions',len(rows)*len(cases),'quadrature checks',bounds)

def asynchronous():
    """Check envelope descent for correlated partial resets. No shocks."""
    rng=random.Random(20261216)
    n=50;N=2*n
    v=[(j+.5)/n for j in range(-n,n)]
    b=[.6+.8*rng.random() for _ in v]
    top=sum(v[n:])
    def solve(z):
        l=-4;u=4
        for _ in range(70):
            p=(l+u)*.5
            h=[clip(zi+(a-p)/bi) for zi,a,bi in zip(z,v,b)]
            if sum(h)>n:l=p
            else:u=p
        assert abs(sum(h)-n)<1e-10
        g=sum(bi*(hi-zi)**2 for bi,hi,zi in zip(b,h,z))/N
        W=(top-sum(a*t for a,t in zip(v,h)))/N+g/2
        return p,h,g,W
    res=[];num=0
    for mode in ('full','individual','blocks'):
        z=[rng.random() for _ in v]
        p,h,g,W=solve(z)
        for t in range(301):
            if t in [0,1,2,4,8,16,32,64,100,150,200,300]:res.append([mode,t,p,g,W,sum(abs(a-bb) for a,bb in zip(z,h))/N])
            if t==300:break
            if mode=='full':lams=[1.]*N
            elif mode=='individual':lams=[rng.random() for _ in v]
            else:
                flip=rng.randrange(2)
                lams=[float(i%2==flip) for i in range(N)]
            drop=sum((2*tau-tau*tau)*bi*(x-y)**2 for tau,bi,x,y in zip(lams,b,z,h))/(2*N)
            z=[x+tau*(y-x) for tau,x,y in zip(lams,z,h)]
            p,h,gg,WW=solve(z)
            assert WW<=W-drop+1e-12
            if mode=='full':assert gg<=g+1e-12
            g=gg;W=WW;num+=1
    write('dynamics.csv','mode t p G2 W mean_abs_plan_gap',res)
    print('One-step energy checks',num)
if __name__=='__main__':
    exact()
    asynchronous()
