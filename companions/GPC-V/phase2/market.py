"""Integer call market. An order is (side, price, lots, time), side +1 buy, -1 sell.
Every account offers a one-sided schedule, possibly at many ticks. Python >=3.10.
"""
from collections import defaultdict
from dataclasses import dataclass

@dataclass(frozen=True)
class State:
    cash: tuple
    stock: tuple
    last: int

def feasible(s, book):
    if not (len(book)==len(s.cash)==len(s.stock) and s.last>0
            and all(type(x) is int and x>=0 for x in (*s.cash,*s.stock,s.last))):
        return False
    for orders,c,h in zip(book,s.cash,s.stock):
        if len({v[0] for v in orders})>1: return False
        for side,p,n,t in orders:
            if not(side in (-1,1) and p>0 and n>0 and t>=0
                   and all(type(x) is int for x in (side,p,n,t))): return False
        if sum(p*n for b,p,n,t in orders if b==1)>c: return False
        if sum(n for b,p,n,t in orders if b==-1)>h: return False
    return True

def amend(s, book, commands, now):
    """Tuple of commands. None keeps old priority, () cancels all, a
    replacement is a tuple of (side,price,qty) receiving a fresh timestamp.
    Caller must give strictly increasing event times across batches.
    """
    assert len(commands)==len(book) and feasible(s,book)
    assert now>max((t for row in book for _,_,_,t in row),default=-1)
    out=tuple(old if u is None else tuple((*v,now) for v in u)
              for old,u in zip(book,commands))
    if not feasible(s,out): raise ValueError('unfunded or two-sided amendment')
    return out

def ration(sizes, q, rule):
    """Sizes sorted by time then owner and within-owner sequence.
    Pro-rata uses largest remainders, with the same priority for ties.
    """
    tot=sum(sizes)
    assert 0<=q<=tot and rule in ('time','pro')
    if q==tot: return list(sizes)
    if rule=='time':
        out=[]
        for n in sizes:
            r=min(q,n); out.append(r); q-=r
        return out
    div=[divmod(q*n,tot) for n in sizes]
    out=[b for b,r in div]
    for i in sorted(range(len(out)),key=lambda i:-div[i][1])[:q-sum(out)]: out[i]+=1
    return out

def call(s, book, rule, expire=True):
    """Uniform clearing, max matched quantity, previous close projected
    onto the interval between the two marginal limits. No principal inventory.
    """
    if not feasible(s,book): raise ValueError("infeasible book")
    n=len(book)
    levels={1:defaultdict(list),-1:defaultdict(list)}
    for i,row in enumerate(book):
        for j,(side,p,num,t) in enumerate(row):
            levels[side][p].append((t,i,j,num))
    prices={v:sorted(levels[v],reverse=(v==1)) for v in (1,-1)}
    def series(v):
        for p in prices[v]:
            yield p,sum(r[-1] for r in levels[v][p])
    bid,ask=series(1),series(-1)
    b,u=next(bid,(0,0)); a,w=next(ask,(0,0))
    vol=0; mark=s.last
    while u and w and a<=b:
        d=min(u,w); vol+=d; u-=d; w-=d
        mark=max(a,min(s.last,b))
        if not u: b,u=next(bid,(0,0))
        if not w: a,w=next(ask,(0,0))
    filled=defaultdict(int); signed=[0]*n
    for v in (1,-1):
        rem=vol
        for p in prices[v]:
            if not rem: break
            assert v*(p-mark)>=0
            queue=sorted(levels[v][p])
            sizes=[r[-1] for r in queue]
            take=min(rem,sum(sizes))
            for (_,i,j,u),z in zip(queue,ration(sizes,take,rule)):
                assert 0<=z<=u
                signed[i]+=v*z; filled[i,j]=z
            rem-=take
        assert rem==0
    assert sum(signed)==0 and sum(abs(x) for x in signed)==2*vol
    c=tuple(a-mark*b for a,b in zip(s.cash,signed))
    h=tuple(a+b for a,b in zip(s.stock,signed))
    post=State(c,h,mark)
    assert min(c)>=0 and min(h)>=0 and sum(c)==sum(s.cash) and sum(h)==sum(s.stock)
    residual=((),)*n if expire else tuple(
        tuple((v,p,u-filled[i,j],t) for j,(v,p,u,t) in enumerate(row) if u>filled[i,j])
        for i,row in enumerate(book))
    assert feasible(post,residual)
    return post,tuple(signed),residual
