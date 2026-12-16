"""Checks of paper 07. No financial data required. Run without -O."""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt, sqrt
import numpy as np
import csv
root=Path(__file__).resolve().parent
def save(filename,header,rows):
    with (root/filename).open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f);w.writerow(header.split());w.writerows(rows)

def ledgers():
    checks=[0]*4
    for n in (3,4,5,8,16,32,64):
        # Initial cash deficit is 2j, first fill differs by rule.
        fifo=[2*j for j in range(1,n+1)]+[0]*n
        prorata=[j for j in range(1,n+1)]*2
        assert sum(fifo)==sum(prorata)==n*(n+1)
        for k in range(1,n+1):
            assert sum(max(0,k-f) for f in fifo)==n*k+(k-1)**2//4
            assert sum(max(0,k-f) for f in prorata)==k*(k-1)
            checks[0]+=2
        # A marginal bid or ask is evaluated in units of price per share.
        step=F(1,n)
        def u(v,z,h):return v*h-(h-z)**2/2
        asks=[]
        for i in range(1,n+1):
            v=F(2*i-1,2*n)
            for j in range(1,n+1):
                a=(u(v,1,1-(j-1)*step)-u(v,1,1-j*step))/step
                b=(u(-v,0,j*step)-u(-v,0,(j-1)*step))/step
                assert a==-b==F(i+j-1,n)
                asks.append(a)
                checks[1]+=2
        asks.sort()
        for Q in range(1,n*(n+1)//2+1):
            k=(isqrt(8*Q-1)+1)//2
            assert (k-1)*k//2<Q<=k*(k+1)//2
            assert asks[Q-1]-asks[0]==F(k-1,n)
            checks[2]+=1
        # Aggregate depth and two-sided finite rates in the dynamic example.
        for t in (1,n,n*n):
            for x in (F(1,16),F(1,8),F(1,4),F(1,2)):
                def clip(v):return min(1,max(0,v))
                A=[F(2*j+1,2*n) for j in range(-n,n)]
                d=F(1,2)-sum(clip(clip(F(1,2)+a*t)+a-x) for a in A)/(2*n)
                rhs=x/(2*(t+1))+F(t,4*(t+1))*max(0,x-F(1,2*t))**2
                assert abs(d-rhs)<=x/(2*n)
                checks[3]+=1
    print('exact ledger counts, individual schedules, inversions, dynamic checks',checks)

def rootprice(v,b,S,upper):
    # Each demand equals clip((v_i-p)/b_i,0,1). On a plateau,
    # the equality branch selects its upper or lower endpoint.
    left=v.min()-b.max()-1
    right=v.max()+1
    for step in range(58):
        middle=(left+right)/2
        h=np.clip((v-middle)/b,0,1)
        tot=h.sum()
        if tot>S or (tot==S and upper):left=middle
        else:right=middle
    return (left+right)/2

def independent():
    # Three lots experimentally evaluated at each fixed state. No estimation of c.
    seed=20261216
    rng=np.random.default_rng(seed)
    nrep=128
    c=.5*(1+1/4)
    table=[];summary=[]
    for N in (512,2048,8192,32768,131072):
        s=N**(-.6)
        vals=[]
        for rep in range(nrep):
            b=gamma=1.+rng.integers(0,2,N)
            v=gamma*(rng.random(N)-rng.random(N))
            rho=gamma/N
            # Only a handful near the middle can ever be interior in long-run clearing.
            lo,hi=np.partition(v,[N//2-1,N//2])[N//2-1:N//2+1]
            mid=(lo+hi)/2
            active=(v>=lo-4/N)&(v<=hi+4/N)
            S=N//2-(v>hi+4/N).sum()
            p=rootprice(v[active],rho[active],S,True)
            z=np.clip((v-p)/rho,0,1)
            assert abs(z.sum()-N/2)<2e-8
            # The upper endpoint of all supporting prices is the first ask.
            ask=(v-rho*z)[z>1.e-8].min()
            assert abs(ask-p)<1e-8
            A=((v>mid)&(v<=mid+s)) @ (1/b)/N
            mask=(v>p-3/N-1e-9)&(v<p+12*s+3/N)
            w=(v+b*z)[mask];sl=(rho+b)[mask]
            ratios=[]
            for u in (.25,1.,4.):
                target=N*s*s*u
                last=rootprice(w,sl,z[mask].sum()-target,False)
                assert p < last < p+12*s
                calc=(z-np.clip((v+b*z-last)/(rho+b),0,1)).sum()
                assert abs(calc-target)<1.e-7
                ratios.append((last-p)/(s*sqrt(2*u/c)))
            vals.append([A/s,*ratios])
            table.append([N,rep,s,N*s*s,A/s,*ratios])
        ar=np.array(vals)
        item=[N,s,N*s*s,*ar.mean(axis=0),*np.quantile(ar[:,2],[.1,.5,.9])]
        summary.append(item)
        print('sample',*['%.6g'%x for x in item])
    save('accounts.csv','N replication s Q A_over_s ratio025 ratio1 ratio4',table)
    save('summary.csv','N s Q mean_A_over_s mean_ratio025 mean_ratio1 mean_ratio4 p10 p50 p90',summary)
if __name__=='__main__':
    ledgers()
    independent()
