"""Limit curves under risk and finite recovery time in GPC note 06."""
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
fig,(a,b)=setup()
u=np.linspace(0,4,1201)
for ax in [a,b]:
    ax.set(xlabel='测试量倍数 u', xlim=(0,4.05),ylim=(0,4.13),xticks=range(5),yticks=range(5))
    ax.plot(u,2*np.sqrt(u),color=teal,lw=2.2,label='平方根极限')
for l,col in [(.5,ink),(2,orange)]:
    a.plot(u,np.sqrt(l*l+4*u)-l,color=col,lw=1.8,label='风险比 '+str(l))
for t,col in [(1,ink),(.5,orange)]:
    thresh=1/(4*t*t)
    b.plot(u,np.where(u<=thresh,2*t*u,2*np.sqrt(u)-1/(2*t)),color=col,lw=1.8,label='恢复尺度 '+str(t))
    b.plot(thresh,1/(2*t),marker='o',markersize=4,color=col)
a.set_ylabel('冲击除以价格尺度')
for ax,title in [(a,'持仓风险对冲击的影响'),(b,'恢复轮数对冲击的影响')]:
    ax.set_title(title,pad=10,loc='left',size=11)
    legend(ax,'lower right')
save(fig,'limits.pdf')
