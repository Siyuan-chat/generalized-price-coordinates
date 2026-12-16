"""Independent accounts and exponent attribution. Run in the source directory."""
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
import csv
def title(a,s):a.set_title(s,loc='left',size=11,pad=9)
fig,(a,b)=setup()
fig.subplots_adjust(wspace=.32,bottom=.205,top=.825,left=.092,right=.97)
p=np.linspace(.1,1,401)
title(a,'单户线性响应时的冲击')
title(b,'不同机制可以有同一指数')
a.set(xlabel='相对测试量',xticks=[.1,.4,.7,1],ylim=(.193,1.027),xlim=(.096,1),yticks=[.2,.4,.6,.8,1])
a.set_ylabel('单位测试量归一后的冲击')
for gamma,color in [(.5,orange),(1,teal),(2,ink)]:
    a.plot(p,p**(1/(gamma+1)),lw=2,color=color,label='启动阶 '+str(gamma))
legend(a,'lower right')
v=np.linspace(.12,1.98,201)
b.fill_between(v,.12,2-v,where=(2-v>=.12),color='#faeee6')
b.fill_between(v,np.maximum(2-v,.12),1.98,color='#e8f5f2')
b.plot(v,2-v,lw=2,color=teal)
b.set(xlabel='启动阶 '+r'$\alpha$',ylabel='单户响应阶 '+r'$\gamma$',xlim=(.12,1.98),ylim=(.12,1.98),xticks=[.5,1,1.5],yticks=[.5,1,1.5])
b.scatter([.5,1,1.5],[1.5,1,.5],color=ink,zorder=5,s=20)
b.text(.25,.47,r'$\delta>1/2$',color=orange)
b.text(1.30,1.55,r'$\delta<1/2$',color=teal)
b.text(1.1,1.02,r'$\delta=1/2$',color=ink)
save(fig,'counterfactuals.pdf')
plt.close(fig)
with open('summary.csv') as f:rows=list(csv.DictReader(f))
def col(n):return np.array([float(v[n]) for v in rows])
fig,(a,b)=setup()
fig.subplots_adjust(wspace=.30,bottom=.21,top=.825,left=.08,right=.971)
title(a,'事前系数预测的平均误差')
title(b,'单个市场的偏差范围')
N=col('N')
for ax in (a,b):
    ax.set_xscale('log',base=4)
    ax.set_xticks(N)
    ax.set_xticklabels(['512','2,048','8,192','32,768','131,072'],fontsize=8)
    ax.set_xlabel('报价账户数')
    ax.minorticks_off()
a.axhline(0,ls=':',color=ink,lw=1.2)
for i,j,k in [('025','0.25',orange),('1','1',ink),('4','4',teal)]:
    a.plot(N,100*(col('mean_ratio'+i)-1),'-o',color=k,markersize=3.5,label='倍数 '+j)
a.set_ylim(-18,2)
a.set_yticks([-16,-12,-8,-4,0]);a.set_ylabel('相对误差（%）')
legend(a,'lower right')
b.fill_between(N,col('p10'),col('p90'),color='#c5e4df',label='10% 至 90% 分位')
b.axhline(1,ls=':',color=ink,lw=1.2)
b.plot(N,col('p50'),'-o',color=teal,markersize=4,label='中位数')
b.set_ylabel('冲击 / 理论预测')
b.set_ylim(.678,1.14)
legend(b,'lower right')
save(fig,'accounts.pdf')
