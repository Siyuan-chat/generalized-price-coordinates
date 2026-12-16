"""Figure for GPC V G-H. Solve the local stationary CDF without rounding X."""
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import NullLocator
from verify_gh import marginal

def curves(beta,lam,n=32768):
    x=np.linspace(0.,1.,n+1)
    g=marginal(beta,lam,x)
    p=np.geomspace(1.e-7,.06,501)
    assert p[-1]<lam
    def F(v):
        return v*(2-v)
    def prob(t,D,J):
        r=np.interp(t,x,g)
        assert np.max(t+r)<1
        return (F(t+r)+2*((1-t-r)*D+J))/(2-F(r))
    def rhs(t,y):
        h=prob(t,*y)
        return h,t*h
    sol=solve_ivp(rhs,(0.,p[-1]),[0.,0.],t_eval=p,rtol=1.e-10,atol=[1.e-27,1.e-32],
                  method="DOP853",max_step=.0001)
    assert sol.success
    D,J=sol.y
    H=prob(p,D,J)
    assert np.all(np.diff(D)>0) and np.all(np.diff(H)>0)
    if beta:
        assert abs(D[0]/p[0]-F(g[0])/(2-F(g[0])))<1.e-6
    else:
        assert abs(D[0]/p[0]**2-1)<1.e-5
    return D,p,D/(p*H)

def plot():
    mpl.rcParams.update({"font.family":"DejaVu Sans","font.size":8,"pdf.fonttype":42,
                       "axes.edgecolor":"#80949c","axes.linewidth":.5,"text.color":"#142d40",
                       "axes.labelcolor":"#142d40","ytick.color":"#395465","xtick.color":"#395465"})
    fig,(a,b)=plt.subplots(1,2,figsize=(7.04,2.84),dpi=150)
    fig.subplots_adjust(left=.098,bottom=.287,right=.979,top=.865,wspace=.323)
    for beta,lam,color,dash in [(0,.08920288,"#526775",(0,(5,2))),(.05,.08964130,"#00736f","-"),(.5,.09491012,"#b1492c",(0,(3,1,1,1)))]:
        D,p,s=curves(beta,lam)
        a.loglog(D,p,color=color,linestyle=dash,linewidth=1.65,label=rf"$\beta={beta}$")
        b.semilogx(D,s,color=color,linestyle=dash,linewidth=1.65)
        xx=10.**np.arange(-8,-2,1.)
        print("beta",beta,"elasticities at q = 1e-8,...,1e-3:",
              " ".join("%.5f"%v for v in np.interp(np.log(xx),np.log(D),s)))
    a.set_title("A   Impact above the ask",loc="left",fontweight="bold",fontsize=9.2)
    b.set_title("B   Local impact exponent",loc="left",fontweight="bold",fontsize=9.2)
    a.set(ylim=(2e-7,.06),yticks=[1.e-6,1.e-5,1.e-4,1.e-3,.01],ylabel=r"Price change  $I(q)$")
    b.set(ylim=(.45,1.045),yticks=[.5,.6,.7,.8,.9,1.],ylabel=r"$d\log I\,/\,d\log q$")
    for ax in a,b:
        ax.set(xlim=(1e-8,.003),xticks=[1.e-8,1.e-6,.0001,.001],xlabel=r"Normalized quantity  $q$")
        ax.xaxis.set_minor_locator(NullLocator())
        ax.yaxis.set_minor_locator(NullLocator())
        ax.spines[["top","right"]].set_visible(False)
        ax.grid(linewidth=.4,color="#dae3e4")
        ax.set_axisbelow(True)
    fig.legend(*a.get_legend_handles_labels(),loc="lower center",ncol=3,frameon=False,
               fontsize=8.5,bbox_to_anchor=(.5,.003),columnspacing=3.)
    fig.savefig(Path(__file__).with_name("gh-impact.pdf"),metadata={"Title":"Stationary impact under forward-looking inventory choice","CreationDate":None})
if __name__=="__main__":
    plot()
