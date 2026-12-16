"""Reproduce the transition figure from the limiting curves in Appendix E."""
from pathlib import Path
import numpy as np
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import NullLocator

def transition(x, j):
    """Limiting H(p*x)/H(p*) and its integral. Positive x, j in 1,2,3."""
    if j == 1:
        return (2*x+3*x**2)/5, (x**2+x**3)/5
    if j == 2:
        y = 4*x/(np.sqrt(1+8*x)+1)
        return y, y*y/4+y**3/3
    if j != 3:
        raise ValueError(j)
    z = np.sqrt(np.maximum(0.,x-1))
    theta = np.arctan2(1.,z)
    return (2/np.pi)*(z+x*theta), (2/np.pi)*((x-.5)*z-z**3/6+x*x*theta/2)

def reference(e, j):
    """Exact reference price, depth and active fraction in the three experiments."""
    if j == 1:
        return 2*e/(1-e), 8*e**3/(1-e)**2, 10*e**2/(1-e)
    if j == 2:
        return 2*e**2, (7/6+2*e)*e**3, 2*e**2+e
    if j != 3:
        raise ValueError(j)
    c = 1+np.arctan(1/np.sqrt(e))/np.sqrt(e)
    p = e/(1+e)
    return p,c*p*p/2,c*p

def render():
    ink = '#172F42'
    mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':8.4,'pdf.fonttype':42,
        'text.color':ink,'axes.edgecolor':ink,'axes.labelcolor':ink,'xtick.color':ink,
        'ytick.color':ink,'axes.linewidth':.65,'xtick.labelsize':8,'ytick.labelsize':8})
    fig,(left,right) = plt.subplots(1,2,figsize=(6.22,2.93))
    fig.subplots_adjust(left=.081,right=.966,bottom=.32,top=.85,wspace=.37)
    for ax,title in zip((left,right),['A   Local impact exponent','B   Active accounts at transition']):
        ax.set_title(title,loc='left',size=9.2,weight='bold',pad=8)
        ax.set_xscale('log')
        ax.spines[['top','right']].set_visible(False)
        ax.tick_params(length=2.4,width=.6,pad=3)
        ax.grid(color='#D9E3E8',linewidth=.55)
        ax.set_axisbelow(True)
    right.set_yscale('log')
    left.axvline(1,lw=.8,color='#99A9B4',zorder=1)
    right.axhspan(1e-5,1,color='#F1F3F5',zorder=0)
    right.axhline(1,lw=.8,color='#99A9B4')
    x = np.geomspace(1e-5,1e5,2500)
    e = np.geomspace(1e-6,.01,550)
    for j,(color,ls,name) in enumerate([('#B2490E','-','Full reset'),('#1566A1',(0,(4,1.3)),'Quadratic penalty'),
                                       ('#00765F',(0,(1.4,1.15)),'Risk floor')],1):
        v,d = transition(x,j)
        qt = transition(1.,j)[1]
        left.plot(d/qt,d/(v*x),color=color,ls=ls,lw=1.65,label=name)
        right.plot(e,1e6*reference(e,j)[2],color=color,ls=ls,lw=1.65)
    left.set(xlim=(1e-5,1e5),ylim=(.30,.70),xticks=[1e-4,.01,1,100,1e4],
             yticks=[1/3,.5,2/3],yticklabels=['1/3','1/2','2/3'],xlabel=r'Order size  $q/q_*$')
    right.set(xlim=(1e-6,.01),ylim=(1e-5,1e6),xticks=[1e-6,1e-5,1e-4,1e-3,.01],
              yticks=[1e-4,.01,1,100,1e4,1e6],xlabel=r'Perturbation size  $e$')
    right.text(6e-5,.00020,'Fewer than one\nin expectation',fontsize=7.1,color='#566575')
    for ax in (left,right):
        ax.xaxis.set_minor_locator(NullLocator())
        ax.yaxis.set_minor_locator(NullLocator())
    fig.legend(*left.get_legend_handles_labels(),loc='lower center',ncol=3,frameon=False,
               fontsize=8.0,columnspacing=2.,bbox_to_anchor=(.5,.002))
    fig.savefig(Path(__file__).with_name('stability.pdf'),
                metadata={'Title':'Impact elasticity and finite account resolution','CreationDate':None})

if __name__=='__main__':
    render()
