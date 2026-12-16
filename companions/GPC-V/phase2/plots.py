"""Use Python and matplotlib for the two figures. CJK typeface: Noto Sans CJK SC."""
import numpy as np
import io,fitz
def save(fig,path):
    buf=io.BytesIO()
    fig.savefig(buf,format="svg")
    with fitz.open("svg",buf.getvalue()) as svg:
        Path(path).write_bytes(svg.convert_to_pdf())
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from ladder import opening,levels
from cells import groups,construction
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
plt.rcParams.update({'pdf.fonttype':42,'font.family':cjk,'font.size':10,'xtick.labelsize':9,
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
fig,(a,b)=setup()
M=255
for rule,c,name in [('pro',teal,'按比例分配'),('time',orange,'时间优先')]:
    s=opening(M,rule);D=np.array(levels(M,s))
    f=np.array([2*M-h for h in s.stock[:-2]])
    x=np.arange(M+1)/M
    h=np.searchsorted(np.sort(f),np.arange(M+1),side='right')/(2*M)
    a.step(x,h,where='post',color=c,label=name,lw=2)
    Q=np.arange(1,M*(M-1)+1)
    k=np.searchsorted(D,Q)
    y=(k-k[0])/M
    b.plot(Q[y>0]/M**2,y[y>0],color=c,lw=1.75,label=name)
heading(a,'第一轮  /  首轮成交量的累积分布');heading(b,'第二轮  /  相对各自最优卖价的冲击')
a.set(ylim=(-.04,1.03),xlim=(0,1),xlabel='每户首轮成交量 / K',ylabel='累计账户占比')
a.set_yticks([0,.25,.5,.75,1.0]);legend(a,'lower right')
b.set(xscale='log',yscale='log',xlim=(1e-4,1),ylim=(.002,1.1),xlabel='标准化需求 q',ylabel='标准化冲击 I')
xx=np.geomspace(.0001,1,100)
b.plot(xx,np.sqrt(xx),ls='--',lw=.85,color=ink)
b.plot(xx[xx>=.002],xx[xx>=.002],ls='--',lw=.85,color=ink)
b.text(.0005,.082,'平方根',color=teal);b.text(.14,.037,'线性',color=orange)
save(fig,'priority.pdf');plt.close(fig)

fig,(a,b)=setup()
A,B,C,D=groups['individual'];M=255
for smooth,color,name in [(True,teal,'格内分散'),(False,orange,'格内集中')]:
    _,_,_,dep=construction((A,B,C,D),M,smooth)
    mm=1 if smooth else (M+1)//2
    ks=np.arange(mm,M+1)
    for ax,ret in [(a,False),(b,True)]:
        x=np.arange(0,M+1) if ret else ks
        y=np.array([dep(int(t),ret) for t in x])/(B*M*M)
        mask=(x-x[0])/M<=.47
        ax.plot((x[mask]-x[0])/M,y[mask],color=color,lw=2,label=name)
        ax.set_xlim(0,.47)
        ax.set_xlabel('离最低供给阈值的距离 / M')
        ax.set_ylabel('累计可卖量 / (B M²)')
heading(a,'仅触价组再次报价');heading(b,'未触价组也返回市场')
legend(a);legend(b)
save(fig,'within.pdf');plt.close(fig)
