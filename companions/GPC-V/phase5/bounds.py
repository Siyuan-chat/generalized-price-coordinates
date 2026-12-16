"""Theorem 3. 2x2x2 projections, exact price bounds, and random within-cell audits."""
from fractions import Fraction as F
from itertools import product, combinations
from pathlib import Path
import math, csv
import numpy as np
from scipy.optimize import linprog

BASE=Path(__file__).resolve().parent

def params(m):
    n=m**6
    k,r=F(1,m**3),F(1,m**5)
    return n,k,r,1+2*(k+r)

def depth(m,x,z):
    n,k,r,Z=params(m)
    assert 0<=x<=1 and 0<=z<=1
    j=int(n*x)
    ramp=(j*x-F(j*(j+1),2*n))/n
    A=k*x+min(r,x)
    B=min(k,x)+min(r,k*x)
    return (ramp+(1-z)*A+z*B)/Z

def inverse(m,q,z):
    # q is the actual normalized volume, not the multiple u.
    n=params(m)[0]
    assert 0<q<=depth(m,F(1),z)
    lo=0;hi=n
    while hi-lo>1:
        mid=(lo+hi)//2
        if depth(m,F(mid,n),z)<q:lo=mid
        else:hi=mid
    l,h=F(lo,n),F(hi,n)
    a,b=depth(m,l,z),depth(m,h,z)
    p=l+(h-l)*(q-a)/(b-a)
    assert a<q<=b and depth(m,p,z)==q
    return p

bits=list(product(range(2),repeat=3))
def pair_matrix():
    return np.array([[int((i[a],i[b])==u) for i in bits] for a,b in combinations(range(3),2)
        for u in product(range(2),repeat=2)],float)

def check_lp():
    A=pair_matrix();b=np.ones(12)
    assert np.linalg.matrix_rank(A)==7
    for mask in range(2):
        v=np.array([int(sum(h)%2==mask) for h in bits])
        assert np.all(A@v==1)
    count=0;res=0.
    for m in (2,4,8,16):
        n,k,r,Z=params(m)
        # columns (d=0 or 1, capacity k or r, slope 1 or k).
        for ratio in (F(1,m**6),r,F(1,m**4),k,F(1,m*m),F(1,2),F(1)):
            c=np.array([float(min([k,r][j],[1,k][h]*max(0,ratio-i))) for i,j,h in bits])
            scale=1/max(max(c),1e-10)
            for sign,z in [(1,0),(-1,1)]:
                obj=sign*c*scale
                sol=linprog(obj,A_eq=A,b_eq=b,bounds=(0,None),method='highs')
                assert sol.success
                dual=sol.eqlin.marginals
                assert max(A.T@dual-obj)<1e-8 and abs(obj@sol.x-b@dual)<1e-8
                idx=int(n*ratio)
                ramp=(idx*ratio-F(idx*(idx+1),2*n))/n
                matched=(float(ramp)+sign*sol.fun/scale)/float(Z)
                res=max(res,abs(matched-float(depth(m,ratio,z))))
                count+=1
    assert res<1.e-12
    print('2x2x2 rank 7. LP and dual checks:',count, 'max depth difference',res)

def check_discrete():
    # Independent direct counts of every price tick below x=1 for m=2,3,4.
    total=0
    for m in (2,3,4):
        n,k,r,Z=params(m);K=int(k*n);R=int(r*n)
        for tick in range(n):
            x=F(tick,n)
            cum=tick*(tick+1)//2
            for z in (0,F(1,m),1):
                # n accounts per (d,K), each reveals one lot, then replenishes.
                t1=1+tick; tk=1+tick//(m**3)
                quantity=cum+n*((1-z)*(min(K,tk)+min(R,t1))+z*(min(K,t1)+min(R,tk)))
                disc=quantity/(n*n*Z)
                assert 0<=disc-depth(m,x,z)<=F(5,n*Z)
                total+=1
    print('Exact grid checks',total)

def miss(m,h):
    # population n, count n/m. Use the product over the sample.
    n=m**6; positive=m**5
    if n-positive<h:return 0.0
    return math.exp(math.fsum(math.log1p(-positive/(n-i)) for i in range(h)))

def audit_min(m,alpha):
    n=m**6;lo=0;hi=min(n,math.ceil(-m*math.log(alpha)))
    while hi-lo>1:
        mid=(lo+hi)//2
        if miss(m,mid)>alpha:lo=mid
        else:hi=mid
    assert miss(m,lo)>alpha>=miss(m,hi)
    return hi

def main():
    check_lp();check_discrete()
    with (BASE/'markets.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow('m n q I_z0 I_z1 ratio_z0 ratio_z1 I_z1overm_over_s Pmiss_m minimum_5pct'.split())
        for m in (4,8,16,32,64,128,256):
            s=F(1,m*m);q=s*s
            high=inverse(m,q,0);low=inverse(m,q,1)
            mid=inverse(m,q,F(1,m))
            assert low<=mid<=high
            result=(m,m**6,q,high,low,float(high/s)*math.sqrt(.5),float(low/q),float(mid/s),miss(m,m),audit_min(m,.05))
            print(m,*result[5:]);w.writerow(result)
    with (BASE/'transition.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['m','u','z','I_over_s','limit'])
        for m in (8,16,32,64):
            s=F(1,m*m)
            for i in range(1,161):
                u=F(i,40)
                p=inverse(m,u*s*s,F(1,m))
                w.writerow([m,float(u),float(F(1,m)),float(p/s),math.sqrt(2*max(0,float(u)-1))])

if __name__=='__main__':main()
