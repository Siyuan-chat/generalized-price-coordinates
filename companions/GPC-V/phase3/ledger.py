"""Enumerate a small closed market with repeated local and common order flow.

Run python3 -B ledger.py. No randomness or external data. All rates are in
calendar time. The CSV reports pre-pulse statistics because the pulse process
is independent Poisson. P_short means strictly less than the requested size.
P_exhaust means no capacity remains on that side, including exact fills.
"""
import csv
from collections import defaultdict
from functools import lru_cache
from itertools import product
from pathlib import Path

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components

N, K = 3, 4
M, LAM = 4*K, 3
SIZES = (3, 6)
STATES = list(product(range(K+1), repeat=N))
INDEX = {s:i for i,s in enumerate(STATES)}
SIGNS = (1,-1)  # active buy, active sell


def cash(x):
    return M*x + x*(x+1)//2


def holdings(s):
    """Passive accounts followed by the single active account."""
    c = tuple(cash(x) for x in s) + (sum(cash(K)-cash(x) for x in s),)
    h = tuple(K-x for x in s) + (sum(s),)
    assert min(c)>=0 and min(h)>=0
    assert sum(c)==N*cash(K) and sum(h)==N*K
    return c,h


@lru_cache(None)
def hit(s,side,i):
    """A directed contact. Return state and per-lot execution price."""
    x=s[i]
    if not 0<=x+side<=K:
        return s,None
    p=M+x+(side==1)
    target=s[:i]+(x+side,)+s[i+1:]
    c,h=map(list,holdings(s))
    h[i]-=side; h[-1]+=side
    c[i]+=side*p; c[-1]-=side*p
    assert holdings(target)==(tuple(c),tuple(h))
    return target,p


def effective(s,side):
    # Mirroring the depletion axis gives the bid analogue of the ask formula.
    return s if side==1 else tuple(K-x for x in s)


@lru_cache(None)
def sweep(s,side,q):
    """All price-priority paths, uniform random permutation at each tie.

    The state at the end, the filled quantity and final execution price are
    kept jointly. This recursion aggregates identical paths, with no sampling.
    """
    x=effective(s,side)
    if q==0 or min(x)==K:
        return {(s,0,None):1.}
    first=[i for i,a in enumerate(x) if a==min(x)]
    dist=defaultdict(float)
    for i in first:
        mid,p=hit(s,side,i)
        for (post,vol,price),prob in sweep(mid,side,q-1).items():
            dist[post,1+vol,p if vol==0 else price]+=prob/len(first)
    assert abs(sum(dist.values())-1)<1.e-13
    return dict(dist)


def verify_sweep(s,side,q):
    x=effective(s,side)
    amount=min(q,N*K-sum(x))
    # Direct inversion of the frozen depth; a partially filled order takes
    # the final actually available lot, not a synthetic price beyond K.
    if amount:
        k=next(k for k in range(1,K+1) if sum(max(k-a,0) for a in x)>=amount)
        price=M+k if side==1 else M+K+1-k
    else:
        price=None
    for (post,n,p),prob in sweep(s,side,q).items():
        assert prob>0 and n==amount and p==price
        assert sum(post)-sum(s)==side*n
    return 0 if not amount else k-min(x)-1


def pulses():
    n=len(STATES)
    A=np.zeros((n,n))
    # Short of requested amount, exhausted, executed volume, complete impact.
    stats=np.zeros((n,4))
    w=1/(len(SIGNS)*len(SIZES))
    count=0
    for i,s in enumerate(STATES):
        for side in SIGNS:
            for q in range(1,N*K+2):  # include one larger than initial stock
                ticks=verify_sweep(s,side,q)
                count+=1
                if q not in SIZES:
                    continue
                cap=N*K-sum(effective(s,side))
                stats[i]+=w*np.array([cap<q,cap<=q,min(q,cap),ticks/K if cap>=q else 0.])
                for (post,nfilled,price),p in sweep(s,side,q).items():
                    A[i,INDEX[post]]+=w*p
    assert np.max(abs(A.sum(axis=1)-1))<1.e-13
    print('pre-states / signs / quantities checked:',count)
    return A,stats


def ordinary(policy):
    """Treatment applies only to ordinary one-lot contacts."""
    A=np.zeros((len(STATES),len(STATES)))
    for i,s in enumerate(STATES):
        for side in SIGNS:
            if policy=='global':
                for (post,vol,price),p in sweep(s,side,1).items():
                    A[i,INDEX[post]]+=p/2
            else:
                assert policy in ('local','cash_local')
                for j,x in enumerate(s):
                    post,_=hit(s,side,j)
                    a=1 if policy=='local' else (1+cash(x)/cash(K))/2
                    A[i,INDEX[post]]+=a/(2*N)
                    A[i,i]+=(1-a)/(2*N)
    assert np.max(abs(A.sum(axis=1)-1))<1.e-13
    return A


def stationary(A):
    assert np.max(abs(A.sum(axis=1)))<1.e-10
    graph=csr_matrix(A>0)
    n,labels=connected_components(graph,directed=True,connection='strong')
    row,col=graph.nonzero()
    closed=set(range(n))-set(labels[row][labels[row]!=labels[col]])
    assert len(closed)==1
    mask=(labels==next(iter(closed)))
    G=A[np.ix_(mask,mask)]
    B=G.T.copy(); B[-1]=1
    rhs=np.zeros(len(B)); rhs[-1]=1
    pi=np.zeros(len(STATES)); pi[mask]=np.linalg.solve(B,rhs)
    err=max(abs(pi@A))
    assert min(pi[mask])>0 and err<1.e-11 and abs(sum(pi)-1)<1.e-12
    return pi,n,mask,err


def main():
    common,stats=pulses()
    d=np.array([max(s)-min(s) for s in STATES])
    near=d<=1
    I=np.eye(len(STATES))
    rate=2*N*(K+1)**2
    rows=[]
    for policy in ('local','cash_local','global'):
        G=rate*(ordinary(policy)-I)
        # A separate check without pulses uses the reversible product law.
        if policy!='global':
            a=np.ones(K+1) if policy=='local' else np.array([(1+cash(x)/cash(K))/2 for x in range(K+1)])
            base=np.prod(1/a[np.array(STATES)],axis=1)
            base/=sum(base)
            assert max(abs(base@G))<1.e-12
        A=G+LAM*(common-I)
        pi,components,mask,err=stationary(A)
        if policy=='global':
            assert np.array_equal(mask,near)
            assert sum(mask)==1+K*(2**N-1)
        else:
            assert mask.all()
        short,exhaust,vol,impact=pi@stats
        row=dict(policy=policy,states=len(STATES),SCCs=components,
                 closed_size=int(sum(mask)),P_spread_le_one=float(pi[near].sum()/pi.sum()),
                 mean_spread_lots=float(pi@d),P_short=float(short),
                 P_exhaust=float(exhaust),mean_filled_lots=float(vol),
                 mean_I_full=float(impact/(1-short)),max_stationary_residual=float(err))
        print(row)
        rows.append(row)
    with Path(__file__).with_suffix('.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys())
        w.writeheader();w.writerows(rows)


if __name__=='__main__':
    main()
