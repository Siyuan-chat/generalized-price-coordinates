"""Stationary rank for non-crossed books. No Monte Carlo or dense square matrices."""
from itertools import product
import numpy as np
from scipy.linalg import solve_banded
import csv

def ladders(n):
    counts=np.r_[np.arange(1,n+1),np.arange(n-1,0,-1)]
    half=np.repeat(np.arange(1,2*n),counts)
    return np.r_[half,2*n+half],np.repeat(np.arange(1,n+1),2*n)

def check():
    count=0
    for n in (2,3):
        N,K=2*n,n
        for flat in (True,False):
            a=np.arange(1,n+1)
            offsets=np.zeros(N,dtype=int) if flat else np.r_[a-1,2*n+a-1]
            p=offsets[:,None]+a
            P=ladders(n)[int(flat)]
            assert np.array_equal(P,np.sort(p.ravel()))
            for x in product(range(n+1),repeat=N):
                mask=np.arange(n)[None,:]<np.array(x)[:,None]
                used=p[mask]; left=p[~mask]
                crossed=(len(left)>0 and len(used)>0 and used.max()>left.min())
                assert crossed != np.array_equal(np.sort(used),P[:sum(x)])
                if not crossed:
                    assert np.array_equal(np.sort(left),P[sum(x):])
                    count+=1
    print('All 2- and 3-level states, both books. Non-crossed cases:',count)

def solve(n,Q,center,lam=5.,v=.5):
    # Ordinary birth-death generator L, column law x. Block clock of rate lam.
    # B=M with prob 1/2 and B=Q otherwise. Signs equiprobable.
    # Let D be block update on laws. Iterate x <- lam*(lam I-L.T)^(-1) D x.
    # Full reset with probability 1/2 gives a total variation contraction.
    M=2*n*n; r=4.*n*(n+1)**2
    z=np.arange(M+1); b=(1+v*np.sign(center-z))*.5; d=1-b
    b[-1]=0; d[0]=0
    mat=np.zeros((3,M+1))
    mat[1]=lam/r+b+d;mat[0,1:]=-d[1:];mat[2,:-1]=-b[:-1]
    x=np.zeros(M+1);x[center]=1
    def sweep(x):
        a=np.zeros_like(x)
        a[Q:]+=x[:-Q]*.25; a[:-Q]+=x[Q:]*.25
        a[0]+=(1+x[:Q].sum())*.25; a[-1]+=(1+x[-Q:].sum())*.25
        return a
    assert Q>1
    for i in range(65):
        y=solve_banded((1,1),mat,lam/r*sweep(x))
        assert y.min()>-1.e-10 and abs(y.sum()-1)<2.e-6
        y=np.maximum(y,0);y/=y.sum()
        step=np.abs(y-x).sum()
        x=y
        if step<5.e-13:break
    assert step<1.e-10
    res=-x*(b+d)+lam/r*(sweep(x)-x)
    res[1:]+=b[:-1]*x[:-1]; res[:-1]+=d[1:]*x[1:]
    err=np.abs(res).sum()
    assert err<1.e-12
    if center==M//2:assert np.abs(x-x[::-1]).sum()<2.e-7
    return x,err

def main():
    check()
    with open('rank.csv','w',newline='') as out:
        w=csv.writer(out)
        w.writerow(['n','M','Q','q','center','P_full_buy','I_heterogeneous','ratio_2sqrtq','ratio_q','I_common','common_ratio_q','E_sqrt_rank_offset','L1_stationary_residual_per_attempt'])
        for n in (8,32,128,512):
            M=2*n*n; Q=2*n+1; q=Q/M
            P,P0=ladders(n)
            assert np.all(P[Q-1:]-P[:-Q+1]==(P[Q-1:]-P[:-Q+1])[::-1])
            for center in (M//2,n*n//2):
                x,err=solve(n,Q,center)
                ok=x[:M-Q+1];p=ok.sum()
                def impact(A):
                    return np.sum(ok*(A[Q-1:]-A[:M-Q+1]))/n/p
                h,c=impact(P),impact(P0)
                assert abs(c-1/n)<1.e-12
                offset=np.sum(x*np.sqrt(np.abs(np.arange(M+1)-center)))
                row=(n,M,Q,q,center,p,h,h/(2*np.sqrt(q)),h/q,c,c/q,offset,err)
                print('n=%3d center=%7d fill=%.7f I/(2sqrtq)=%.6f I/q=%.6f common/q=%.6f E sqrt offset=%.6f residual=%.2g'%(n,center,p,*row[7:9],row[10],offset,err))
                w.writerow(row)
if __name__=='__main__':main()
