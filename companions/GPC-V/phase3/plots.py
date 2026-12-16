"""Use Python and matplotlib for the three figures. CJK typeface: Noto Sans CJK SC."""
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
import csv

def data(source):
    with open(source+'.csv') as f:
        return [dict((k,float(v)) for k,v in row.items()) for row in csv.DictReader(f)]
fig,(a,b)=setup()
heading(a,'同样的耗尽起点，不同的恢复时间')
heading(b,'边界密度随恢复时间变化')
x=np.linspace(0,1,301)
def kernel(t,x):
    return sum(np.exp(-(x-j)**2/(4*t)) for j in range(-23,24,2))/np.sqrt(np.pi*t)
for t,color in [(.02,orange),(.08,'#53749e'),(.25,teal)]:
    a.plot(x,kernel(t,x),label='T = '+str(t),color=color,lw=1.9)
a.set(xlabel='库存缺口比例',ylabel='概率密度',xlim=(0,1),ylim=(0,4.2))
legend(a)
t=np.geomspace(.02,1.,200)
b.plot(t,kernel(t,0),color=teal,lw=2.1)
b.set(xlabel='距离上笔扫单的时间 T',ylabel='最低缺口处的密度',xscale='log',yscale='log',xlim=(.02,1),ylim=(1.e-5,1.6))
b.set_xticks([.02,.05,.1,.2,.5,1.],['0.02','0.05','0.1','0.2','0.5','1'])
save(fig,'recovery.pdf');plt.close(fig)

d=data('average')
fig,(a,b)=setup()
heading(a,'同一市场，按上一笔方向分组');heading(b,'均值乘以对数后的极限检验')
few=d[:9]; xs=np.array([r['L'] for r in few])
for col,label,cc in [('after_buy','耗尽卖盘后',orange),('mean_filled','全部',ink),('after_sell','补满卖盘后',teal)]:
    a.plot(xs,[r[col] for r in few],color=cc,marker='o',ms=3.5,label=label,lw=1.7)
a.set(yscale='log',ylabel='足额成交的平均冲击',xlabel='L = log(1/q)',xlim=(3,33))
legend(a,'lower left')
s=[r for r in d if r['L']>=20];x=[r['L'] for r in s]
b.plot(x,[r['ratio_to_asymptote'] for r in s],marker='o',color=teal,lw=1.8,ms=3.5)
b.axhline(1,lw=1.3,color=orange,ls='--')
b.set(xscale='log',xlabel='L = log(1/q)',ylabel='24 × L × 平均冲击',ylim=(.961,1.50),xlim=(17,600))
b.set_xticks([20,40,80,160,320,512],['20','40','80','160','320','512'])
save(fig,'mixture.pdf');plt.close(fig)

with open('scale.csv') as f:
    allq=[{k:(float(v) if v else np.nan) for k,v in r.items()} for r in csv.DictReader(f)]
fig,(a,b)=setup()
heading(a,'平均冲击与解析主项')
heading(b,'四倍区间的局部斜率')
for offset,color,label in [(0,teal,'a = 0'),(1/256,orange,'a = 1/256'),(1/16,'#53749e','a = 1/16')]:
    rr=[r for r in allq if r['a']==offset and r['Q']>=256]
    x=np.geomspace(256,65536,180)
    a.plot(x,2*(np.sqrt(offset+x/524288)-np.sqrt(offset)),color=color,lw=1.7,label=label)
    a.scatter([r['Q'] for r in rr],[r['mean_I'] for r in rr],s=15,color=color,lw=.6,edgecolor='white',zorder=3)
    if offset<.01:
        z=rr[:-1]
        b.plot([r['Q'] for r in z],[r['slope_across_factor_4'] for r in z],lw=1.4,ms=4,marker='o',color=color,label=label)
a.set(xscale='log',yscale='log',ylabel='足额买入的平均冲击',xlabel='测试买量 Q（手）')
b.set(xscale='log',ylim=(.42,1.09),ylabel='对数斜率',xlabel='区间中心 Q（手）')
for ax in a,b:
    ax.set_xticks([256,1024,4096,16384] if ax==b else [256,1024,4096,16384,65536],['256','1024','4096','16384'] if ax==b else ['256','1024','4096','16384','65536'])
    ax.minorticks_off()
b.set_yticks([.5,.6,.7,.8,.9,1])
b.axvline(2048,ls=':',color='#91999c',lw=.95,zorder=-1)
legend(a,'upper left');legend(b,'upper right')
save(fig,'scale.pdf');plt.close(fig)
