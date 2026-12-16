"""Exhaustive check of the best cross and its dissipation identity."""
from itertools import product
from ledger import holdings,hit,STATES,K,N,verify_sweep
from fractions import Fraction
import csv
def run(x):
    start=x; before=sum(z*z for z in x); profit=steps=0
    while max(x)-min(x)>1:
        i=x.index(min(x)); j=x.index(max(x))
        s,buy=hit(x,1,i)
        z,sell=hit(s,-1,j)
        assert sell-buy==max(x)-min(x)-1
        assert sum(v*v for v in x)-sum(v*v for v in z)==2*(sell-buy)>0
        profit+=sell-buy; steps+=1;x=z
    c,h=holdings(start); post,inv=holdings(x)
    assert inv[-1]==h[-1] and post[-1]==c[-1]+profit
    assert before-sum(z*z for z in x)==2*profit
    assert max(x)-min(x)<=1
    return x,steps,profit
def main():
    n=0; rows=[]
    for x in STATES:
        settled,steps,profit=run(x)
        rows.append([*x,*settled,steps,profit])
        spread=max(x)-min(x)
        for q in range(1,N*K-sum(x)+1):
            ticks=verify_sweep(x,1,q)
            assert Fraction(q,N)-1<=ticks<=Fraction(q,N)+spread
            n+=1
    print('Crossed states:',sum(row[-1]>0 for row in rows),'out of',len(STATES),'impact bounds:',n,'max total profit:',max(r[-1] for r in rows))
    with open('crossing.csv','w',newline='') as f:
        w=csv.writer(f);w.writerow(['x1','x2','x3','y1','y2','y3','steps','gain_ticks']);w.writerows(rows)
if __name__=='__main__':main()
