"""GPC5 E: exploratory checks on published figure coordinates only."""
import io
import csv
import zipfile
from pathlib import Path
import math
import numpy as np
from scipy.special import hyp1f1, erf
from scipy.optimize import minimize_scalar
from scipy.integrate import quad

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent/"history"/"GPC_Crossover_Test_reproduction.zip"


def coeff(d):
    return 2**((1+d)/2)*math.gamma(1+d/2)/math.sqrt(math.pi)


def H(x,d):
    z = np.asarray(x, dtype=float)
    if d == 1:
        return np.ones_like(z)
    if d == 0:
        return erf(z/np.sqrt(2))
    return coeff(d)*z**(1-d)*hyp1f1((1-d)/2,1.5,-z*z/2)


def read(z, name):
    return np.loadtxt(io.BytesIO(z.read('data/'+name+'.csv')),delimiter=',',skiprows=1)


def bins(z,name,variant):
    x,y = read(z,name)[:,:2].T
    mask = (x>=1e-5) & (x<=.1)
    if variant=='trim':
        mask &= x<=.01
    if variant=='visible' and name=='us_daily':
        mask &= y>=1e-4
    x,y = x[mask],y[mask]
    return x,y/np.sqrt(x)


def predict(x,d,C,B):
    return C*x**(d-.5)*H(x/B,d)


def fit(x,y,d):
    def at(l):
        shape = predict(x,d,1.,math.exp(l))
        C = shape@y/(shape@shape)
        return np.mean((C*shape-y)**2),C
    # Check a grid and refine the best bracket including both endpoints.
    if d==1:
        mse,C = at(0.)
        return C,1.,np.sqrt(mse)
    grid = np.linspace(-20.,3.,161)
    values = predict(x[None,:], d, 1., np.exp(grid[:,None]))
    C = (values@y)/(values**2).sum(axis=1)
    best = np.argmin(((C[:,None]*values-y)**2).mean(axis=1))
    sol = minimize_scalar(lambda l:at(l)[0], bounds=(grid[max(best-1,0)], grid[min(best+1,len(grid)-1)]),
                          method="bounded", options={'xatol':1.e-10})
    assert sol.success
    l = min([grid[best],sol.x], key=lambda v:at(v)[0])
    mse,c = at(l)
    return c,math.exp(l),np.sqrt(mse)


def score(x,y,d,nfold,xmax):
    group=np.floor((np.log10(x)+5)*nfold/(np.log10(xmax)+5)).astype(int).clip(0,nfold-1)
    fitted = np.empty(len(y))
    for fold in np.unique(group):
        tr = group!=fold
        c,b,_=fit(x[tr],y[tr],d)
        fitted[~tr]=predict(x[~tr],d,c,b)
    return np.sqrt(np.mean((fitted-y)**2))


def main():
    with zipfile.ZipFile(SOURCE) as z:
        old = {row['series']:row for row in csv.DictReader((ROOT/'regimes.csv').open())}
        out=[]
        for name in ('tokyo','us_daily'):
            for spec in (['base','trim'] if name=='tokyo' else ['base','visible','trim']):
                x,y=bins(z,name,spec)
                for d in (1/3,.5,2/3,1.):
                    c,b,rms=fit(x,y,d)
                    errors=[score(x,y,d,f,.01 if spec=='trim' else .1) for f in (4,8,16)]
                    if d==.5 and spec=='base':
                        assert abs(errors[1]-float(old[name]['cv8']))<1.e-7
                    out.append([name,spec,len(x),d,c,b if d<1 else '',rms,*errors])
                    print(name,spec,len(x),round(d,4),*(f'{v:.6g}' for v in errors))
        with open(ROOT/'bins-e.csv','w',newline='') as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow('market window n delta C B training cv4 cv8 cv16'.split())
            for row in out:
                w.writerow([x if isinstance(x,str) else f'{x:.10g}' for x in row])
        t,y,_=read(z,'us_inset').T
        slopes=[np.polyfit(np.log(np.delete(t,i)),np.log(np.delete(y,i)),1)[0] for i in range(len(t))]
        print('slope, range omitting one group', *(f'{v:.7f}' for v in
              [np.polyfit(np.log(t),np.log(y),1)[0],min(slopes),max(slopes)]))
    for d in (0.,1/3,.5,2/3,1.):
        for z in (.01,.25,1.,3.,10.):
            val=quad(lambda x:x**d*(np.exp(-.5*(x-z)**2)-np.exp(-.5*(x+z)**2)),
                     0,z+14,epsabs=1e-12,epsrel=1e-12)[0]/(np.sqrt(2*np.pi)*z**d)
            assert abs(val-H(z,d)) < 1e-10
    print('25 independent quadratures passed')


if __name__=='__main__':
    main()
