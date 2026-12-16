"""Persistent finite markets. Exact single-interval transitions, actual pulses.
All tests of the local square-root coefficient restrict lag to >=0.05.
"""
import csv
import numpy as np
from scipy.linalg import expm
from scipy.special import ive

def recover(rng,y,K,t):
    L=K+1; v=L*L*t
    w=(y+rng.poisson(v,len(y))-rng.poisson(v,len(y)))%(2*L)
    return np.minimum(w,2*L-1-w)

def endpoint(x,K,Q):
    """Aggregate fill via monotone inversion and random rationing at final tick."""
    hit=min(Q,int(K*len(x)-x.sum()))
    if not hit:return np.zeros(len(x),dtype=int),0,0
    h=np.bincount(x,minlength=K+1)
    D=np.cumsum(h[:-1].cumsum())
    k=int(D.searchsorted(hit))+1
    lo=np.maximum(k-1-x,0)
    return lo,k,int(hit-lo.sum())

def advance(rng,y,K,Q):
    before=int(y.sum())
    lo,k,last=endpoint(y,K,Q)
    x=y+lo
    if last:
        tie=np.flatnonzero(y<k)
        x[rng.choice(tie,size=last,replace=False)]+=1
    assert int(x.sum())-before==min(Q,K*len(y)-before) and max(x)<=K
    return x,k,int(x.sum())-before

def coefficient(y,K,t):
    # Discrete reflecting semigroup at site 0 multiplied by K+1.
    # r>16: bounded by sum 2 exp(-4*.05*r*r) < 2e-25.
    assert t>=.05
    L=K+1
    j=np.arange(1,min(16,K)+1)
    modes=np.pi*j/L
    weights=2*np.cos(modes/2)*np.exp(-4*t*L**2*np.sin(modes/2)**2)
    return 1+np.cos((y[:,None]+.5)*modes).mean(axis=0)@weights

def reference_checks():
    # Independently compare folded Skellam sum and cosine coefficient
    # with a matrix exponential. Check the pulse inverse against sorting.
    rng=np.random.default_rng(17191)
    for K in (4,9,32):
        L=K+1
        G=np.eye(L,k=1)+np.eye(L,k=-1)
        G-=np.diag(G.sum(axis=1)); G*=L**2
        for t in (.00001,.05,.2,1.):
            H=expm(t*G)
            for j in range(L):
                z=2*L*L*t
                d=np.arange(-50*L,50*L+1)
                r=(j+d)%(2*L)
                p=np.bincount(np.minimum(r,2*L-1-r),ive(np.abs(d),z),minlength=L)
                assert np.max(abs(H[j]-p))<2.e-12
                if t>=.05:assert abs(coefficient(np.array([j]),K,t)-L*H[j,0])<2.e-11
        for _ in range(200):
            a=rng.integers(K+1,size=12);Q=int(rng.integers(1,12*K+1))
            y,k,n=advance(rng,a,K,Q)
            handles=sorted(m for j in a for m in range(j+1,K+1))
            assert n==min(Q,len(handles)) and k==(handles[n-1] if n else 0)
    print('Folded kernel, independent matrix exponential, 600 sorted sweeps OK.')

def simulate(n,seed,steps=6000):
    rng=np.random.default_rng(seed)
    K=n
    x=np.full(n,K//2)
    ratios=[];short=0;tests=0
    for r in range(-250,steps):
        T=rng.exponential(1/5)
        pre=recover(rng,x,K,T)
        buy=rng.random()<.5
        probe=rng.random()<.5
        Q=K if probe else n*K//4
        z=pre if buy else K-pre
        out,k,vol=advance(rng,z,K,Q)
        if probe and r>=0:
            tests+=1;short+=int(vol<Q)
            if T>=.05 and vol==Q:
                a=coefficient(x if buy else K-x,K,T)
                ratios.append((k-z.min()-1)/K/np.sqrt(2*(Q/(n*K))/a))
        x=out if buy else K-out
    p=np.percentile(ratios,[10,50,90])
    return (n,K,seed,steps,1/n,tests,short,len(ratios),*p,np.mean(np.abs(np.array(ratios)-1)<=.2))

def main():
    reference_checks()
    with open('finite.csv','w',newline='') as out:
        writer=csv.writer(out)
        writer.writerow(['N','K','seed','steps','q','test_count','short','used','p10','p50','p90','share_within_20pct'])
        for i,N in enumerate((128,512,2048,8192)):
            row=simulate(N,25709+i)
            writer.writerow(row)
            print('N=%d tests=%d short=%d used=%d deciles %.5f %.5f %.5f within %.5f'%((N,)+row[5:]),flush=True)
if __name__=='__main__':main()
