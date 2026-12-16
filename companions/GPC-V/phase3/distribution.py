"""Finite conditional impact CDF with best quote subtraction and no-fill mass."""
import numpy as np
from itertools import product
from scipy.linalg import expm
import csv

def contact_kernel(K,t,cash_sensitive=False):
    j=np.arange(K+1)
    cash=4*K*j+j*(j+1)/2
    rate=.5+.5*cash/cash[-1] if cash_sensitive else np.ones(K+1)
    G=np.eye(K+1,k=1)+np.eye(K+1,k=-1)
    G-=np.diag(G.sum(axis=1))
    return expm((K+1)**2*t*rate[:,None]*G)

def joint_cdf(res,Q):
    """Entry r = P(full AND impact<=r ticks); final entry is fill probability.
    'res' contains the conditional probabilities of the different deficits.
    """
    N,L=res.shape; K=L-1
    assert Q>=1
    def tail(a,k):
        idx=np.maximum(k-np.arange(a,L),0)
        dist=np.ones(1)
        for row in res:
            v=np.bincount(idx,weights=row[a:])
            dist=np.convolve(dist,v)
        return dist[Q:].sum()
    arr=np.empty(K)
    for r in range(K):
        arr[r]=sum(tail(a,min(K,a+1+r))-tail(a+1,min(K,a+1+r)) for a in range(K))
    return arr

def brute(res,Q):
    n,L=res.shape; K=L-1; hist=np.zeros(K)
    for y in product(range(K+1),repeat=n):
        if n*K-sum(y)<Q:continue
        k=next(k for k in range(1,L) if sum(max(k-j,0) for j in y)>=Q)
        hist[k-1-min(y)]+=np.prod(res[np.arange(n),y])
    return np.cumsum(hist)

def main():
    count=0;err=0
    for y in ([0,1,3],[2,2,2],[1,4,4]):
        for t in (.001,.05,.5):
            for cash in (True,False):
                res=contact_kernel(4,t,cash)[y]
                for Q in range(1,14):
                    calc=joint_cdf(res,Q)
                    err=max(err,np.max(abs(calc-brute(res,Q))));count+=1
    print('Joint CDF brute-force checks:',count,'max error',err)
    assert err<1.e-12
    with open('distribution.csv','w',newline='') as f:
        w=csv.writer(f);w.writerow(['lag','Q','r','Pr_full','Pr_full_and_I_le_r_ticks','conditional_cdf'])
        for t in (.01,.05,.2):
            for Q in (1,3,6):
                c=joint_cdf(contact_kernel(4,t)[[4]*3],Q)
                for r,p in enumerate(c):w.writerow([t,Q,r,c[-1],p,p/c[-1]])
if __name__=='__main__':main()
