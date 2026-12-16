"""Vary test size only on three fixed n=512 stationary distributions."""
import csv
import numpy as np
from rank import solve,ladders

def main():
    n=512; M=2*n*n; P,_=ladders(n)
    def g(a):return np.sign(a)*np.sqrt(abs(a))
    with open('scale.csv','w',newline='') as out:
        w=csv.writer(out)
        w.writerow(['n','a','center','Q','q','fill','mean_I','theory','error_in_ticks','slope_across_factor_4'])
        for a in (0.,1/256,1/16):
            center=M//2+int(a*M)
            x,err=solve(n,2*n+1,center)
            points=2**np.arange(0,17)
            result=[]
            for Q in points:
                q=Q/M; h=x[:M-Q+1];p=h.sum()
                impact=h@(P[Q-1:]-P[:M-Q+1])/n/p
                approx=2*(g(a+q)-g(a))
                result.append([n,a,center,Q,q,p,impact,approx,(impact-approx)*n])
            assert result[0][6]==0
            worst=max(abs(row[-1]) for row in result)
            print('a=%.8f max error %.6f ticks'%(a,worst))
            assert worst<5
            for k,row in enumerate(result):
                slope=np.log(result[k+1][6]/result[k-1][6])/np.log(4) if 1<k<len(result)-1 else ''
                w.writerow(row+[slope])
                if k in [8,11,15]:
                    print('Q=%d I=%.6g prediction=%.6g slope=%.4g'%(row[3],row[6],row[7],slope))
if __name__=='__main__':main()
