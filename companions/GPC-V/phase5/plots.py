"""Diagnostic figures for the three-way example and induced values."""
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
import csv
def read(name):
    with open(name,encoding="utf-8") as f:
        return list(csv.DictReader(f))
T=read('transition.csv')
fig,(a,b)=setup()
fig.subplots_adjust(wspace=.36,bottom=.22,left=.089,top=.82)
heading(a,'两种冲击与各自理论主项之比')
heading(b,'临界配对下的缩放冲击')
R=read("markets.csv"); ms=np.array([int(t['m']) for t in R])
a.axhline(1,ls=":",color=slate)
for field,col,label,marker in [('ratio_z0',teal,'z = 0，平方根','o'),('ratio_z1',orange,'z = 1，线性','s')]:
    a.plot(ms,[float(t[field]) for t in R],lw=1.65,color=col,label=label,marker=marker,ms=4)
a.set(xscale='log',xlabel='市场参数 m',ylabel='冲击比值',ylim=(.69,1.05))
a.set_xticks(ms,[str(z) for z in ms]);a.minorticks_off()
legend(a,'lower right')
for m,col in [(8,orange),(32,teal)]:
    z=[t for t in T if int(t['m'])==m]
    u=[float(t['u']) for t in z]
    b.plot(u,[float(t['I_over_s']) for t in z],color=col,lw=1.8,label='m = '+str(m))
b.plot(u,[float(t['limit']) for t in z],color=ink,ls='--',lw=1.25,label='极限')
b.set(xlabel='测试量倍数 u',ylabel='冲击除以价格尺度',xticks=[0,1,2,3,4])
legend(b)
save(fig,'limits.pdf');plt.close(fig)

L=read("lab_bounds.csv")
fig,(a,b)=setup()
fig.subplots_adjust(wspace=.36,bottom=.22,left=.081,top=.82)
heading(a,'全部入样卖方轮次')
heading(b,'固定保留价的 19 个市场')
x=np.array([int(t['p']) for t in L])
for field,col,label in [('truth',ink,'揭开保留价'),('min_lb',teal,'轮内最低报价下界'),('first_lb',orange,'首报下界')]:
    a.plot(x,[100*int(t[field])/int(t['N']) for t in L],lw=1.65,color=col,label=label,marker='o',ms=3)
a.set(ylabel='保留价不超过阈值的比例（%）',xlabel='价格阈值',ylim=(-3,106))
legend(a)
tab=[t for t in read("seats.csv") if int(t['p'])==100]
for i,t in enumerate(tab):
    l,h=int(t['lower']),int(t['upper'])
    b.plot([l,h],[i,i],lw=4.1,color=teal if i==3 else '#86b8b3',solid_capstyle='round')
    b.text(l-1.2,i,str(l),va='center',ha='right',size=9)
    b.text(h+1.2,i,str(h),va='center',ha='left',size=9)
b.axvline(94,color=orange,lw=1.4,ls='--')
b.set(xlabel='保留价不超过 100 的卖方人数',yticks=range(4),xlim=(63,113),ylim=(3.45,-.85))
b.set_yticklabels(['仅名额','加首报','加首轮最低','加跨轮最低'])
b.set_xticks([70,80,90,100,110])
b.text(94,-.51,'真值 94',color=orange,size=9,ha='center',bbox={'facecolor':'white','edgecolor':'none','pad':1})
b.yaxis.grid(False)
save(fig,'lab.pdf');plt.close(fig)
