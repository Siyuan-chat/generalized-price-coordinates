"""Build the exact finite-market example plot on page 13."""
import numpy as np
def save(fig,path):
    fig.savefig(path,format="pdf")
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from pathlib import Path
cjk='Noto Sans CJK SC'
try: font_manager.findfont(cjk,fallback_to_default=False)
except ValueError:
    from fontTools.ttLib import TTFont
    import tempfile
    fontfile=Path('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
    if not fontfile.exists():raise RuntimeError("Install Noto Sans CJK SC or use included figures.")
    tmpdir=tempfile.TemporaryDirectory(); fname=Path(tmpdir.name)/'Noto-Regular.otf'
    TTFont(fontfile,fontNumber=2).save(fname)
    font_manager.fontManager.addfont(str(fname))
ink='#153449';slate='#455d6b';teal='#007469';orange='#b35325'
plt.rcParams.update({'pdf.fonttype':3,'font.family':cjk,'font.size':10,'xtick.labelsize':9,
                     'ytick.labelsize':9,'axes.labelcolor':ink,'text.color':ink,'axes.titlecolor':ink,
                     'xtick.color':slate,'ytick.color':slate,'axes.unicode_minus':False,'mathtext.fontset':'dejavusans'})
def setup():
    fig,axes=plt.subplots(1,2,figsize=(8.1,3.02))
    for a in axes:
        for s in a.spines.values():s.set_visible(False)
        a.grid(True,which='major',color='#d6e4e5',lw=.65)
        a.tick_params(which='both',length=0,pad=4);a.set_axisbelow(True)
    fig.subplots_adjust(left=.082,right=.983,bottom=.198,top=.825,wspace=.32)
    return fig,axes
def legend(a,loc='upper left'):
    a.legend(frameon=False,fontsize=8.8,loc=loc,handlelength=1.7,borderpad=.05)
def heading(a,s):a.set_title(s,loc='left',fontsize=11.5,pad=9)

from check import depth, F, inverse
fig,(a,b)=setup()
fig.subplots_adjust(left=.086,right=.984,top=.826,bottom=.212,wspace=.34)
heading(a,'两组账户各能交付多少')
heading(b,'相同市场的两种冲击区间')
n=4096; e=1/64
x=np.arange(1,n+1)/n
q=np.array([float(depth(n,F(i,n))) for i in range(1,n+1)])
first=np.minimum(x,e)/2
for ax in a,b:
    ax.set(xscale='log',yscale='log')
    ax.minorticks_off()
a.plot(x,first,color=teal,label='初始内点户',lw=1.85)
a.plot(x[1:],(q-first)[1:],color=orange,label='陆续进入的满仓户',lw=1.85)
a.axvline(e,ls=':',lw=1.05,c=slate)
a.set(xlabel='涨价幅度 x',ylabel='新增供给占比',xlim=(5e-4,1),ylim=(2e-7,.55))
a.set_xticks([.001,.01,.1,1],['0.001','0.01','0.1','1'])
a.set_yticks([1e-6,1e-4,1e-2,1e-1])
legend(a,'lower right')
b.plot(q,x,color=ink,lw=2.4,label='精确反演')
qs=np.geomspace(.0002,.22,100)
b.plot(qs,2*qs,ls='--',label='线性主项',lw=1.35,color=teal)
b.plot(qs,2*np.sqrt(qs),ls='--',label='平方根主项',lw=1.35,color=orange)
b.set(xlim=(.0002,.24),ylim=(.0003,1.2),xlabel='净买量占比 q',ylabel='冲击 I')
b.set_xticks([.001,.01,.1],['0.001','0.01','0.1'])
b.set_yticks([.001,.01,.1,1],['0.001','0.01','0.1','1'])
b.axvline(float(depth(n,F(1,64))),ls=':',lw=1.05,c=slate)
for test in [F(1,512),F(1,8)]:
    b.scatter(float(test),float(inverse(n,test)),color=ink,edgecolor='white',s=26,linewidth=.65,zorder=4)
legend(b,'lower right')
save(fig,'regimes.pdf')
