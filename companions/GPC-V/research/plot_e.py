"""Figure for note 17. Exact population window, clock comparison and published bins."""
import csv
import zipfile
import numpy as np
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.ticker import LogFormatterMathtext
from compare_e import ROOT, SOURCE, bins, predict
from verify_e import mixture

family='Noto Sans CJK JP'
font_manager.findfont(family,fallback_to_default=False)
ink, grey, teal, blue, rust, gold = '#122e42','#526779','#00796c','#345bb4','#bc4c23','#976100'
mpl.rcParams.update({'font.family': family,'font.size':10.5,'text.color':ink,'axes.labelcolor':grey,
                     'xtick.color':grey,'ytick.color':grey,'axes.edgecolor':'#96aab7',
                     'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.75,
                     'axes.unicode_minus':False})
fig,axs=plt.subplots(2,2,figsize=(13.8,9.25))
fig.subplots_adjust(top=.84,bottom=.135,left=.079,right=.965,hspace=.55,wspace=.22)
fig.text(.042,.934,'GPC5    /    从撮合规则到可观测的平均冲击',fontsize=20,weight='bold')
fig.text(.043,.89,'上排为指定制度与普通流的解析结果。下排为已发表图表的数字化分箱，各候选指数单独拟合水平与尺度。',color=grey,fontsize=11)
for ax in axs.ravel():
    ax.set_xscale('log')
    ax.set_axisbelow(True)
    ax.grid(which='major',lw=.75,color='#dee7ed')
    ax.minorticks_off()
    ax.tick_params(length=3,pad=4)
    ax.xaxis.set_major_formatter(LogFormatterMathtext())

def primitive(t,theta):
    p=mixture(t,theta)
    r=(1+theta)/2
    lam=1-1/np.sqrt(1+theta)
    lo=np.minimum(p,lam)
    # Integrate p dD(p) below and above the breakpoint.
    return lo**3/3+(1-r)*(p**3-lo**3)/3+r*(p*p-lo*lo)/2

def average(x,w,theta):
    return (primitive(x+w,theta)-primitive(abs(x-w),theta))/(2*w)

ax=axs[0,0]
ax.set_title("A    比例分配份额决定平方根窗口的上界",loc='left',fontsize=13.5,weight='bold',pad=11)
w=.0001
x=np.geomspace(1e-6,.04,600)
x1=25*w/24
x2=.5*(1-1/np.sqrt(1.2))**2-w
ax.axvspan(x1,x2,color='#d3eee7',alpha=.85)
ax.axhline(1.,color='#a0afbb',ls=':',lw=.7,xmin=.33)
for th,c,lab in [(1.,blue,'100%'),(.2,teal,'20%'),(.03,rust,'3%'),(0.,grey,'0%')]:
    ax.plot(x,average(x,w,th)/np.sqrt(2*x),color=c,lw=2.35,label=lab)
ax.text(np.sqrt(x1*x2)*1.55,.65,'20% 分配时\n误差不超过 5%\n的保证区间',color=teal,ha='center',fontsize=10)
ax.legend(loc='upper left',ncols=2,frameon=False,fontsize=9.5,columnspacing=1.2)
ax.set(xlim=(x[0],x[-1]),ylim=(0,1.09),ylabel=r'平均冲击  /  $\sqrt{2q}$',xlabel=r'任务量占单侧容量的比例  $q$    （普通净量半宽为 $10^{-4}$）')
ax=axs[0,1]
ax.set_title('B    同一机械响应，改变观察终点',loc='left',fontsize=13.5,weight='bold',pad=11)
xx=np.geomspace(1e-7,1e-2,501)
ax.set_yscale('log')
ax.plot(xx,np.sqrt(2*xx),color=grey,lw=1.6,ls='--',label='无背景流')
ax.plot(xx,average(xx,w,1),color=rust,lw=2.5,label='固定普通净量半宽')
ax.plot(xx,average(xx,xx,1),color=teal,lw=2.2,label='半宽等于任务量')
ax.set(xlim=(xx[0],xx[-1]),ylim=(8e-6,.25),ylabel='有符号平均冲击',xlabel=r'任务量占单侧容量的比例  $q$')
ax.minorticks_off()
ax.legend(loc='lower right',fontsize=9.5,frameon=False)
fitted=list(csv.DictReader((ROOT/'bins-e.csv').open()))
with zipfile.ZipFile(SOURCE) as zf:
    for ax,name,title,ylim in [(axs[1,0],'tokyo','C    东京  ·  Sato 与 Kanazawa，图 S17(b)',1.51),
                               (axs[1,1],'us_daily','D    美国  ·  Bucci 等，起止冲击图 1',.81)]:
        x,y=bins(zf,name,'base')
        ax.set_title(title,loc='left',fontsize=13.5,weight='bold',pad=11)
        ax.scatter(x,y,s=20,color=ink,alpha=.80,zorder=7,label='分箱均值',edgecolor='white',linewidth=.35)
        xs=np.geomspace(1e-5,.1,500)
        for d,c,lab,style in [(1/3,rust,'1/3','--'),(.5,teal,'1/2','-'),(2/3,blue,'2/3','-.')]:
            row=next(u for u in fitted if u['market']==name and u['window']=='base' and abs(float(u['delta'])-d)<1.e-8)
            ys=predict(xs,d,float(row['C']),float(row['B']))
            ax.plot(xs,ys,lw=2.5 if d==.5 else 1.6,color=c,label=lab,ls=style)
            assert max(ys)<ylim
        ax.set(xlim=(.83e-5,.12),ylim=(0,ylim),ylabel=r'图示冲击  /  $\sqrt{\phi}$',xlabel=r'任务量占日成交量的比例  $\phi$')
        ax.legend(loc='upper left',fontsize=9.2,ncols=4,frameon=False,columnspacing=1.1,handlelength=2.1)
fig.text(.047,.035,'每个市场均使用原图各自的价格归一化口径。下排只比较同一市场内的曲线形状，完整分段留出误差见 bins-e.csv。',color=grey,fontsize=10.5)
fig.savefig(ROOT/'e-windows.png',dpi=150)
