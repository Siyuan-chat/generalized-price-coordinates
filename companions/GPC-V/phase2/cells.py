"""Observed cell weights as a constraint, NOT microdata or a structural estimate.
Reconstruct the relative-size median and both schedules with integer arithmetic.
"""
import csv
from collections import Counter
from fractions import Fraction
# From Tseng (2014), TER 42(4), Table 2, part 3, page 558.
# Rows: large touch, small touch, large away, small away. Raw printed
# percentages times 1000. Normalize by column total, retaining rounding.
groups={'individual':(26071,36185,12385,25358),'institution':(10192,28915,39060,21833)}

def construction(weights,M,smooth):
    A,B,C,D=weights
    assert M%2==1 and M>=3
    # keys: (touches opening bid, desired HALF-size); values: counts
    actors=Counter({(True,2*M):M*A,(False,2*M):M*C,(False,M):M*D})
    if smooth:
        for j in range(1,M+1):actors[True,j]+=B
    else:
        actors[True,(M+1)//2]+=M*B
    n=sum(actors.values())
    assert sum(cnt for (t,j),cnt in actors.items() if j<M)*2<n
    assert sum(cnt for (t,j),cnt in actors.items() if j<=M)*2>n
    observed=tuple(sum(cnt for (t,j),cnt in actors.items() if (j>M)==large and t==touch)
                   for touch in (True,False) for large in (True,False))
    assert observed==tuple(M*x for x in weights)
    # Sell offers are 2*j lots. Only touching ones fill, all by exactly half.
    R=sum(j*cnt for (t,j),cnt in actors.items() if t)
    assert R==2*M*M*A+M*B*((M+1)//2)
    total=sum(2*j*cnt for (t,j),cnt in actors.items())
    assert max(2*j for _,j in actors)<=4*M
    def depth(k,return_all):
        return sum(cnt*max(0,k-(j if t else 0)) for (t,j),cnt in actors.items() if t or return_all)
    return R,total,observed,depth

def main():
    with open('cells.csv','w',newline='') as fp:
        w=csv.writer(fp);w.writerow(['group','M','case','k','Q1','Q2_available','relative_Q2'])
        for name,weights in groups.items():
            A,B,C,D=weights
            print(name,'printed sum',sum(weights)/1000,
                  'small conditional on touch',float(Fraction(B,A+B)))
            for M in (7,31,127,255):
                smooth=construction(weights,M,True)
                atom=construction(weights,M,False)
                assert smooth[:3]==atom[:3]
                for k in range(1,M+1):
                    for tag,exp,ref in [('spread',smooth,B*k*(k-1)//2),
                                        ('pooled',atom,B*M*max(0,k-(M+1)//2))]:
                        for back in (False,True):
                            y=exp[-1](k,back)
                            assert y==ref+back*M*(C+D)*k
                            w.writerow([name,M,tag+('_all' if back else ''),k,exp[0],y,y/(B*M*M)])
    print('Both groups: identical cells, median, aggregate submission and opening volume. All depth formulas verified.')
if __name__=='__main__':main()
