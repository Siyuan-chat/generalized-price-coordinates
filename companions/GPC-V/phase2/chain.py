"""Enumerate all actions and both submission orders for each state of a
three-trader market. Matrix entries assembled in floating point. No sampling.
"""
import math, csv
from functools import lru_cache
from itertools import product
from collections import Counter
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
from market import State,call

def compositions(n):
    for a in range(n+1):
        for b in range(n-a+1):
            yield (a,b,n-a-b)

@lru_cache(None)
def menu(c,h,p):
    # (action,integer weight), one action is a side, a limit and a size
    out=[((),2)]
    for v,k,u in product((-1,1),(1,2),(1,2)):
        if (v==1 and c<k*u) or (v==-1 and h<u):continue
        w=(1+(k==p))*(1+(u==2)*((c+p*h)//5))*(1+(c if v==1 else h))
        out.append(((v,k,u),w))
    return out

def enumerate_market():
    states=[State(c,h,p) for c,h,p in product(compositions(6),compositions(4),(1,2))
           if all(x+y>0 for x,y in zip(c,h))]
    index={s:i for i,s in enumerate(states)}
    mat={r:np.zeros((len(states),len(states))) for r in ('time','pro')}
    # rows indexed by initial state, diagnostic conditional on starting there
    labels=['trade','volume','move','tie_changes_owner','any_3plus','price2']
    obs=np.zeros((len(states),len(labels)))
    ncheck=0
    for ix,s in enumerate(states):
        opts=[menu(c,h,s.last) for c,h in zip(s.cash,s.stock)]
        den=2*math.prod(sum(w for a,w in x) for x in opts)
        row={r:Counter() for r in mat}
        nums=[0]*4
        for selected in product(*opts):
            w=math.prod(t[1] for t in selected)
            # For three one-sided accounts any competing pair is equally
            # likely to act first. Reversing a total order integrates that tie.
            for seq in ((0,1,2),(2,1,0)):
                book=tuple(((*a,t),) if a else () for (a,_),t in zip(selected,seq))
                f,x,_=call(s,book,'time')
                g,y,_=call(s,book,'pro')
                ncheck+=1
                q=sum(max(0,d) for d in x)
                assert f.last==g.last and q==sum(max(0,d) for d in y)
                row['time'][index[f]]+=w; row['pro'][index[g]]+=w
                for j,v in enumerate((q>0,q,f.last!=s.last,x!=y)): nums[j]+=w*v
        for r in row:
            assert sum(row[r].values())==den
            for j,v in row[r].items(): mat[r][ix,j]=v/den
        obs[ix,:4]=np.asarray(nums)/den
        obs[ix,4:]=[max(s.stock)>=3,s.last==2]
    print('states, ordered profiles including both time orders:',len(states),ncheck)
    return states,mat,labels,obs

def solve(A):
    assert np.max(abs(A.sum(axis=1)-1))<2e-14
    graph=csr_matrix(A>0)
    n,id=connected_components(graph,directed=True,connection='strong')
    closed=set(range(n))
    x,y=graph.nonzero()
    for i,j in zip(id[x],id[y]):
        if i!=j:closed.discard(i)
    print('SCCs:',n,'closed class sizes:', [int((id==u).sum()) for u in closed])
    assert n==4 and len(closed)==1 and np.all(np.diag(A)>0)
    keep=id==next(iter(closed))
    assert sum(keep)==633
    T=A[np.ix_(keep,keep)]
    mat=T.T-np.eye(len(T)); mat[-1]=1
    rhs=np.zeros(len(T));rhs[-1]=1
    pi=np.zeros(len(A));pi[keep]=np.linalg.solve(mat,rhs)
    err=max(abs(pi@A-pi))
    print('stationary residual',err,'min mass on closed states',min(pi[keep]))
    assert err<1.e-12 and min(pi[keep])>0 and abs(sum(pi)-1)<1e-12
    return pi

def main():
    states,mat,labels,X=enumerate_market()
    assert len(states)==636
    pi={r:solve(A) for r,A in mat.items()}
    assert abs(pi['time']@X[:,4]-.3871646880486839)<1e-10
    assert abs(pi['pro']@X[:,4]-.3661874794637704)<1e-10
    with open('stationary.csv','w',newline='') as f:
        w=csv.writer(f);w.writerow(['rule']+labels)
        for r,d in pi.items():
            stats=d@X
            w.writerow([r,*stats])
            print(r,dict(zip(labels,stats)))
    print('stationary TV',sum(abs(pi['time']-pi['pro']))/2)
    with open('states.csv','w',newline='') as f:
        w=csv.writer(f);w.writerow(['cash1','cash2','cash3','h1','h2','h3','p','pi_time','pi_pro',*labels])
        for i,s in enumerate(states):
            w.writerow([*s.cash,*s.stock,s.last,pi['time'][i],pi['pro'][i],*X[i]])
if __name__=='__main__':main()
