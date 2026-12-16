"""GPC5 11–12 · analytic checks and diagnostics on digitized published bins only."""
import csv
import io
import zipfile
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.special import hyp1f1
from scipy.optimize import minimize_scalar
from scipy.stats import binom
from math import sqrt, gamma, pi, exp, log, log1p
from itertools import product

ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT.parent / "history/GPC_Crossover_Test_reproduction.zip"
a = gamma(.25)/(2**1.25*sqrt(pi))
zx = 1/a**2

def h(z):
    z=np.asarray(z,dtype=float)
    return a*np.sqrt(z)*hyp1f1(.25,1.5,-.5*z*z)

def check_h():
    for z in [.001,.05,.2,1.,zx,2.,5.,12.]:
        integrand=lambda t:sqrt(t)*(exp(-.5*(t-z)**2)-exp(-.5*(t+z)**2))/sqrt(2*pi*z)
        q=quad(integrand,0,z+14,epsabs=1e-12,points=[z])[0]
        assert abs(q-h(z))<3e-10
    assert np.diff(h(np.geomspace(1.e-6,1.e3,501))).min()>-1e-11

def market(x,m):
    """Invert the exact midpoint-grid cumulative offer. Symmetric reference at 0."""
    y=np.abs(x)
    k=np.maximum(1,np.ceil((np.sqrt(1+16*m*m*y)-1)/2))
    return np.sign(x)*(2*m*y/k+k/(2*m))

def discrete():
    for m in [7,16,83]:
        v=(np.arange(m)+.5)/m
        for q in np.linspace(0,.249,101):
            p=market(q,m)
            assert abs(np.maximum(p-v,0).sum()/(2*m)-q)<1.e-12
    for r in (16,63,64,255,256,1024,4096,16384):
        m=r
        s=np.arange(0,r+1)
        net=2*s-r
        prob=binom.pmf(s,r,.5)
        for k in (1,round(sqrt(r)),round(r**.75)):
            chi=.20/(r+k)
            x=chi*(k+net)
            actual=prob@market(x,m)
            limit=prob@(2*np.sign(x)*np.sqrt(abs(x)))
            denom=2*sqrt(k*chi)
            assert abs(actual-limit)<=(.5/m)*min(1,k*max(prob))+1e-12
            yield [m,r,k,k/sqrt(r),actual/denom,limit/denom,h(k/sqrt(r))]

def check_rules():
    # Exhaustive small-book checks of the sufficient auction gap condition.
    n=0
    for b0,b1,s0,s1 in product(range(4),repeat=4):
        if not b1*s0:continue
        B=np.array([b0+b1,b1])
        S=np.array([s0,s0+s1])
        V=np.minimum(B,S)
        gap=abs(V[1]-V[0])
        if not gap:continue
        i=np.argmax(V)
        for new_b,new_s in product(range(gap),repeat=2):
            for q in range(0,max(0,S[i]-B[i])+1):
                for x,y in product(range(new_b+1),range(new_s+1)):
                    W=np.minimum(B+np.array([new_b,x])+q,S+np.array([y,new_s]))
                    assert W[i]>W[1-i]
                    n+=1
    # Changed split patterns, fixed initial pool. Log response from the reserve recursion.
    def pool(q,k):
        X=Y=1.
        parts=np.arange(1.,k+1)
        for v in q*parts/sum(parts):
            Y+=Y*v/(.997*(X-v))
            X-=v
        return log(Y/X)
    c=3/997
    for q in np.geomspace(1.e-5,.49,60):
        small=max(pool(q,k) for k in (1,2,7,51))
        big=min(pool(2*q,k) for k in (1,2,7,51))
        assert small<=-(2+c)*log1p(-q)+1e-12
        assert big>=log1p(2*c*q)-2*log1p(-2*q)-1e-12
        assert big>=2*small-1e-12
    print("auction cases",n,"pool sizes",60)

def grab(z,key):
    return np.loadtxt(io.BytesIO(z.read("data/"+key+".csv")),delimiter=",",skiprows=1)
def read_bins(z,key):
    x,y=grab(z,key)[:,:2].T
    if key in ('tokyo','us_daily'):
        mask=(x>=1.e-5)&(x<=.1)
        x,y=x[mask],y[mask]/np.sqrt(x[mask])
    return x,y

def fit(x,y):
    def calc(log_scale):
        shape=h(x/exp(log_scale))
        C=(shape@y)/(shape@shape)
        return np.mean((C*shape-y)**2),C
    v=minimize_scalar(lambda u:calc(u)[0],bounds=(-20.,3.),method='bounded',
                      options={'xatol':1e-9})
    assert v.success
    err,C=calc(v.x)
    return exp(v.x),C,sqrt(err)

def compare(z):
    old=list(csv.DictReader(io.StringIO(z.read("results/fits.csv").decode())))
    for name in ['tokyo','us_daily','us_all','us_short','us_long']:
        x,y=read_bins(z,name)
        B,C,rmse=fit(x,y)
        scores=[]
        for nf in (4,8,16):
            if name in ('tokyo','us_daily'):
                g=np.floor((np.log10(x)+5)*nf/4).astype(int).clip(0,nf-1)
            else:
                g=np.arange(len(x))*nf//len(x)
            p=np.empty_like(x)
            for i in np.unique(g):
                tr=g!=i
                b,c,_=fit(x[tr],y[tr])
                p[~tr]=c*h(x[~tr]/b)
            scores.append(sqrt(np.mean((y-p)**2)))
        refs={r['model']:float(r['cv8']) for r in old if r['series']==name}
        yield [name,len(x),C,B,B*zx,rmse,*scores,refs['sqrt'],refs['static'],refs['dynamic']]

def save(name,header,rows):
    with (ROOT/name).open("w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(header.split())
        for row in rows:
            w.writerow([x if isinstance(x,str) else format(x,'.9g') for x in row])

def figure(z):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.right':False,
        'axes.spines.top':False,'text.color':'#183247','axes.labelcolor':'#183247',
        'axes.edgecolor':'#8d9ea8','ytick.color':'#3b5261','xtick.color':'#3b5261'})
    fig,ax=plt.subplots(1,3,figsize=(13,4.2))
    c='#007a71'
    orange='#a65327'
    for j,name in enumerate(['tokyo','us_daily']):
        x,y=read_bins(z,name)
        B,C,_=fit(x,y)
        xx=np.geomspace(1e-5,.1,401)
        a1=ax[j]
        a1.axhline(1,color='#8998a6',ls=':',lw=1.3)
        a1.scatter(x,y/C,s=13,alpha=.74,color='#385672',label='Published bins',zorder=3)
        a1.plot(xx,h(xx/B),color=c,lw=2.3,label='Net-flow model')
        a1.axvline(B*zx,color=orange,ls='--',lw=1.3,label='Asymptote crossing')
        a1.set(xscale='log',xlim=(.84e-5,.125),ylim=(-.05,1.35),xlabel=r'Daily volume fraction  $\phi$')
        a1.set_title(('Tokyo','United States')[j],loc='left',fontweight='bold')
        a1.set_ylabel(r'$I\,/\,(C\sqrt{\phi})$')
    ax[0].legend(loc='lower right',fontsize=8.7,frameon=False)
    x,y,w=grab(z,'us_inset').T
    xx=np.geomspace(.006,.9,200)
    level=exp(np.mean(np.log(y)+.5*np.log(x)))
    ax[2].plot(xx,level*xx**(-.5),color=c,label=r'Fixed slope $-1/2$',lw=2.3)
    ax[2].errorbar(x,y,yerr=w,fmt='o',color='#385672',ms=5,capsize=3,label='Published fits')
    ax[2].set(xscale='log',yscale='log',xlabel='Duration in volume time  T',ylabel=r'Participation scale  $\eta_\ast$')
    ax[2].set_title('US duration groups',loc='left',fontweight='bold')
    ax[2].legend(loc='upper right',fontsize=8.7,frameon=False)
    for aa in ax:
        aa.grid(True,axis='y',lw=.5,color='#d8e1e4')
        aa.set_axisbelow(True)
    fig.subplots_adjust(left=.061,right=.988,bottom=.21,top=.884,wspace=.37)
    fig.text(.061,.044,'GPC5   /   Published figure coordinates. Each market has its own fitted level and scale. The duration panel tests the exponent only.',fontsize=9,color='#4b6275')
    fig.savefig(ROOT/'regimes.png',dpi=156)
    plt.close(fig)
if __name__=="__main__":
    check_h()
    check_rules()
    save('grid.csv','m_each_side background task z finite_H continuous_H normal_H',discrete())
    with zipfile.ZipFile(ARCHIVE) as z:
        save('regimes.csv','series n C B crossing train cv4 cv8 cv16 sqrt_cv8 static_cv8 dynamic_cv8',compare(z))
        x,y,w=grab(z,'us_inset').T
        print("duration log slope", np.polyfit(np.log(x),np.log(y),1)[0])
        figure(z)
    print("a, z*, H(z*)",a,zx,h(zx))
