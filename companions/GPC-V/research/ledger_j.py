"""Exact cash, shares, direction leakage and risk checks, two simultaneous calls."""
from fractions import Fraction as F
from itertools import product

# Opposite task sizes Q=1/4. Irrevocable signed trader orders v1,v2.
# One active pair with x=1/4 carries both matched fills. Inactive pair unchanged.
# A linear test quote P=m+sgn(n)(1/8+|n|/2), n the net call buy.
m, Q, c = F(3), F(1,4), F(1)
V=[F(k,16) for k in range(-3,4)]
def price(n):
    return m + (1 if n>0 else -1)*(F(1,8)+abs(n)/2)

n=0
for v1,v2 in product(V,repeat=2):
    timing=0
    for switch in [1,-1]:
        B=[switch*Q,-switch*Q]
        v=[v1,v2]
        P=[price(t+w) for t,w in zip(B,v)]
        d=[-t-w for t,w in zip(B,v)]
        held=min(map(abs,d))
        keep=[-switch*held,switch*held]
        excess=[k-y for k,y in zip(keep,d)]
        assert sum(keep)==0 and sum(excess)==sum(v)
        assert F(1,4)+max(map(abs,d))<=1
        assert sum(-t for t in B)==0
        # After both physical offsets, the passive reserve has change -sum(v).
        assert sum(excess)-sum(v)==0
        timing+=sum(w*(p-m) for w,p in zip(v,P))/2
        total=0
        expected=[0]*6
        for a,b in product([-c,c],repeat=2):
            n+=1
            xi=[a,b]
            prob=F(1)
            for x,p in zip(xi,P):
                prob*= (1+(p-m)/x)/2
            assert 0<prob<1
            total+=prob
            gains=[]
            for i in range(2):
                # After marking at m, contractual reversals have zero additional gain.
                gains.extend([k*(xi[i]-(P[i]-m)) for k in (B[i],d[i])])
            gains.append(sum(t*x for t,x in zip(v,xi)))
            gains.append(sum(t*(m-p) for t,p in zip(v,P)))
            assert sum(gains)==0
            expected=[x+prob*y for x,y in zip(expected,gains)]
        assert total==1 and expected[:4]==[0]*4 and expected[4]+expected[5]==0
    assert timing==(v1*v1+v2*v2)/2
print('Paired calls: %d cases, exact ledger, tilted conditional cash and timing cost passed.'%n)
# If fixed quantities become conditional offers, both legs trade on opposite calls.
e=F(1,16)
sure=2*e*(price(Q-e)-m)
assert sure>0
print('Two contingent orders per venue, before risk adjustment: flat cash profit',sure)

