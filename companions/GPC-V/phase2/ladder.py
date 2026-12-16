"""Two-stage discrete policy. Units of money and price are one tick.
Seller groups 0,1 are identical in endowments. Both buyers are in the market.
"""
import csv, math
from collections import Counter
from market import call, State

def initial(M, equal=False, reverse=False):
    assert M>=2 and (not equal or M%2)
    m=4*M
    short=([M+1]*M if equal else [2*j for j in range(1,M+1)])*2
    # One opening buyer, one future buyer. Prefund the latter for any demand
    # up to the total number of residual shares at prices <=10M.
    R=M*(M+1); n=2*M
    c=tuple(m*(2*M-x) for x in short)+(R*m,10*M*(4*M*M-R))
    s=State(c,(n,)*n+(0,0),m)
    orders=[((-1,m,(2*M*m-c[i])//m,n-i if reverse else i),) for i in range(n)]
    orders.extend([((1,m,R,n+1),),()])
    return s,tuple(orders)

def opening(M, rule, equal=False, reverse=False):
    s,B=initial(M,equal,reverse)
    a,d,_=call(s,B,rule)
    f=tuple(-u for u in d[:-2])
    assert a.last==4*M and d[-2:]==(M*(M+1),0)
    if rule=='pro':
        assert f==tuple(row[0][2]//2 for row in B[:-2])
    else:
        assert f.count(0)==M
    return a

def levels(M,s):
    """Histogram then cumulative available lots for *every* tick."""
    counts=Counter(2*M-h for h in s.stock[:-2])
    active=0; total=0; out=[0]
    for k in range(1,2*M+1):
        active+=counts[k-1]
        total+=active; out.append(total)
    assert total==sum(s.stock[:-2])
    return out

def inverse(D,Q):
    import bisect
    if Q<=0 or Q>D[-1]:raise ValueError("demand outside the ladder")
    return bisect.bisect_left(D,Q)

def formula(M,k,rule):
    assert 1<=k<=M
    return M*k+(k-1)**2//4 if rule=='time' else k*(k-1)

def batch(M,s,Q,base,rule):
    n=2*M
    orders=[tuple((-1,base+n-h+j,1,i) for j in range(1,h+1))
            for i,h in enumerate(s.stock[:-2])]
    orders.extend([(),((1,base+n,Q,n),)])
    t,d,_=call(s,tuple(orders),rule)
    assert d[-1]==Q
    return t

def split(M,rule,pieces,alpha_numer,alpha_denom=1):
    s=opening(M,rule)
    base=s.last; D=levels(M,s); sold=0; trace=[]
    for Q in pieces:
        sold+=Q
        s=batch(M,s,Q,base,rule)
        k=inverse(D,sold)
        assert s.last==base+k
        trace.append(s.last-4*M)
        base+=alpha_numer*k//alpha_denom
    return trace

def other_checks():
    # Fully execute each integer Q via the auction (independent of formulas).
    count=0
    for M in (3,4,7,10):
        for rule in ('time','pro'):
            for eq in ([False,True] if M%2 else [False]):
                s=opening(M,rule,eq); D=levels(M,s)
                for Q in range(1,D[-1]+1):
                    assert batch(M,s,Q,s.last,rule).last==s.last+inverse(D,Q)
                    count+=1
                # Any sequence of unit-size purchases has the same terminal
                # tick at a fixed anchor. Check every prefix, including depletion.
                h=s
                for i in range(1,D[-1]+1):
                    h=batch(M,h,1,s.last,rule)
                    assert h.last==s.last+inverse(D,i)
                assert sum(h.stock[:-2])==0
                try:inverse(D,D[-1]+1)
                except ValueError:pass
                else:raise AssertionError()
    print('Direct auction checks (plus equal number of incremental calls):',count)
    for M in (3,7,31,127,511):
        for rule in ('time','pro'):
            D=levels(M,opening(M,rule,True))
            assert all(inverse(D,q)-inverse(D,1)==(q-1)//(M if rule=='time' else 2*M)
                       for q in range(1,M*(M-1)+1))
    print('Equal-size controls verified for M = 3,7,31,127,511')
    with open('split.csv','w',newline='') as f:
        w=csv.writer(f);w.writerow(['rule','anchor_weight','lots','premiums','one_call'])
        for r in ('time','pro'):
            for a,b in ((0,1),(1,2),(1,1)):
                parts=(16,)*4
                trace=split(15,r,parts,a,b); one=split(15,r,[sum(parts)],a,b)[0]
                if a==0: assert trace[-1]==one
                print(r,a/b,trace,'single',one)
                w.writerow([r,a/b,' '.join(map(str,parts)),' '.join(map(str,trace)),one])

def main():
    ticks=0
    with open('depth.csv','w',newline='') as f,open('impact.csv','w',newline='') as g:
        w=csv.writer(f);w.writerow(['M','rule','k','volume','q','normalized_tick'])
        v=csv.writer(g);v.writerow(['M','rule','Q','k','above_best_ticks','q','above_best_normalized'])
        for M in (3,7,15,31,63,127,255,511,1023):
            for rule in ('time','pro'):
                s=opening(M,rule);D=levels(M,s)
                assert D==levels(M,opening(M,rule,reverse=True))
                for k in range(1,M+1):
                    assert D[k]==formula(M,k,rule)
                    ticks+=1
                    w.writerow([M,rule,k,D[k],D[k]/(M*M),k/M])
                for Q in (1,16,64,256,1024,4096,16384,65536,262144):
                    if Q>D[M]:continue
                    k=inverse(D,Q); best=inverse(D,1)
                    if rule=='pro':assert k==math.ceil((1+math.sqrt(1+4*Q))/2)
                    v.writerow([M,rule,Q,k,k-best,Q/(M*M),(k-best)/M])
                    if M==255:print(M,rule,Q,k,k-best)
    print('Exact depth checks',ticks)
    other_checks()
if __name__=='__main__':main()
