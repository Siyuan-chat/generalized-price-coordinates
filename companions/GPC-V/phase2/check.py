"""Independent checks of the market and the two resolution scales."""
from market import State,call,amend,ration,feasible
from itertools import product
from ladder import inverse
import csv, math

def check_amend():
    s=State((0,0,40),(2,3,0),10)
    b=amend(s,((),)*3,(((-1,10,2),),((-1,10,3),),((1,10,1),)),0)
    t,d,r=call(s,b,'time',False)
    assert d==(-1,0,1) and r==(((-1,10,1,0),),((-1,10,3,0),),())
    for bad in [(((-1,10,2),),None,None),(None,None,((1,11,3),)),(None,((1,1,1),(-1,1,1)),None)]:
        try:amend(t,r,bad,1)
        except ValueError:pass
        else:raise AssertionError()
    keep=amend(t,r,(None,None,((1,10,1),)),1)
    new=amend(t,r,(((-1,10,1),),None,((1,10,1),)),1)
    assert call(t,keep,'time')[1]==(-1,0,1)
    assert call(t,new,'time')[1]==(0,-1,1)
    cancel=amend(t,r,((),None,None),1)
    assert call(t,cancel,'pro',False)==(t,(0,0,0),cancel)
    print('Partial fills, priority loss, cancellation, overcommitment and side checks passed')

def check_lots():
    for n in range(1,5):
        for row in product(range(1,6),repeat=n):
            for q in range(sum(row)+1):
                for rule in ('time','pro'):
                    r=ration(row,q,rule)
                    assert sum(r)==q and all(0<=x<=y for x,y in zip(r,row))
                    if rule=='pro':
                        assert all(abs(x*sum(row)-y*q)<sum(row) for x,y in zip(r,row))
    print('Priority checks passed')

def check_resolution():
    # n pairs of sellers, K=n*L. Verify all prices and all quantities
    # in the analytical window, using direct integer depth throughout.
    nbound=0
    with open('scales.csv','w',newline='') as stream:
        w=csv.writer(stream)
        w.writerow(['pairs','K','L','rule','Q','q','I','limit','abs_error'])
        for n,L in product((2,4,8,16,32,64,128),(1,3,9)):
            K=n*L; m=4*K
            ask=[2*L*j for j in range(1,n+1)]*2
            R=K*(n+1)
            s=State(tuple(m*(2*K-t) for t in ask)+(R*m,), (2*K,)*(2*n)+(0,),m)
            book=tuple(((-1,m,u,i),) for i,u in enumerate(ask))+(((1,m,R,0),),)
            for rule in ('time','pro'):
                _,d,_=call(s,book,rule)
                f=[-x for x in d[:-1]]
                D=[sum(max(k-v,0) for v in f) for k in range(K+1)]
                for k,v in enumerate(D):
                    x=k/K
                    if rule=='time':lo,hi=x,x+x*x/4
                    else:lo,hi=max(0,x-1/n)**2,x*x
                    assert lo-1e-12<=v/(n*K)<=hi+1e-12
                for Q in range(1,D[-1]+1):
                    k=inverse(D,Q);I=(k-inverse(D,1))/K;q=Q/(n*K)
                    if rule=='time':
                        lo=2*(math.sqrt(1+q)-1)-1/K;hi=q
                    else:
                        lo=math.sqrt(q)-1/n-1/K;hi=math.sqrt(q)
                        if Q<=2*L:assert k-inverse(D,1)==(Q-1)//2
                    assert lo-1e-12<=I<=hi+1e-12
                    nbound+=1
                    if Q&(Q-1)==0:w.writerow([n,K,L,rule,Q,q,I,hi,abs(I-hi)])
    print('All price inequalities and inverse intervals passed for',nbound,'integer quantities')



def envelope():
    """The perturbed criterion on page 8, checked over nonuniform allocations."""
    from fractions import Fraction
    count=0
    for n in (3,7,15,31):
        K=n*3
        # Perturb each paired target by small integer amounts, preserving the
        # total and the same preparation inventory per seller.
        for shift in (0,1,2):
            f=[j*3+t*shift for j in range(1,n+1) for t in (-1,1)]
            f0=min(f)
            jumps=[Fraction(y-f0,K) for y in f]
            # For a step CDF minus a line the extrema occur on one side of a jump.
            e=max(abs(Fraction(sum(q<x if left else q<=x for q in jumps),2*n)-x)
                  for x in set(jumps+[Fraction(0),Fraction(1)]) for left in (True,False))
            D=[sum(max(0,k-v) for v in f) for k in range(2*K+1)]
            for Q in range(1,n*K+1):
                q=Q/(n*K); r=float(e); mid=math.sqrt(q+r*r)
                if mid+r>1:break
                k=inverse(D,Q)
                # Continuous inverse of the linearly interpolated depth.
                x=(k-1+(Q-D[k-1])/(D[k]-D[k-1])-f0)/K
                I=(k-inverse(D,1))/K
                assert mid-r-1e-12<=x<=mid+r+1e-12
                assert abs(I-math.sqrt(q))<=2*r+1/K+1.e-12
                count+=1
    print('Nonuniform threshold envelope passed for',count,'cases')

if __name__=='__main__':
    check_amend();check_lots();check_resolution();envelope()
