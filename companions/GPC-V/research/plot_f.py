"""Rebuild the three illustrations for theorem F. Synthetic states only."""
from pathlib import Path
from math import log1p
import numpy as np
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from verify_f import S, Q, exact, threshold


family = 'Noto Sans CJK JP'
font_manager.findfont(family, fallback_to_default=False)
ink, muted, teal, blue, rust = '#112E43','#49647A','#00786C','#3058AE','#AB4320'
mpl.rcParams.update({'font.family':family, 'font.size':10,'text.color':ink,
    'axes.labelcolor':muted,'xtick.color':muted,'ytick.color':muted,
    'axes.edgecolor':'#9BB0BB','axes.spines.right':False,'axes.spines.top':False,
    'axes.unicode_minus':False,'axes.linewidth':.75})
fig,axes = plt.subplots(1,3,figsize=(15.1,5.85))
fig.subplots_adjust(top=.71,bottom=.26,left=.061,right=.975,wspace=.32)
fig.text(.036,.90,'GPC5    /    定理 F     交易规则能排除哪些冲击指数？',fontsize=19,weight='bold')
fig.text(.037,.83,'左、中图使用收市竞价只剩两个相邻候选价的构造。右图比较集中流动性合约的两个初态。每条曲线在整个数量窗口使用同一个拟合系数。',color=muted,fontsize=10.7)
for a, title in zip(axes,('A   单一盘口和共同权重平均','B   实现平方根所需的概率差异','C   流动性变化对末端池价的影响')):
    a.set_title(title,loc='left',pad=15,fontsize=12.5,weight='bold')
    a.grid(axis='y',color='#E2E8EC',linewidth=.8)
    a.set_axisbelow(True)
    a.tick_params(length=3)
a=axes[0]
k=np.arange(17)
for j in range(1,17):
    a.step(k,(k>=j).astype(int),where='post',color='#B5C3D0',lw=1,alpha=.65)
a.step(k,(k>=10).astype(int),where='post',color=blue,lw=2.)
a.plot(k,np.sqrt(k/16),'o-',color=teal,ms=4.,lw=2.1)
a.text(2.6,.73,'加权均值',color=teal,weight='bold')
a.text(10.6,.24,'门槛为 10',color=blue)
a.set(xlim=(-.25,16.25),ylim=(-.035,1.06),xticks=[0,4,8,12,16],
      xlabel='新增买量（每单位 2 手）',ylabel='价格位移（跳）')
a=axes[1]
L=np.arange(2,65)
for eps,color in [(0.,blue),(.05,teal)]:
    y=np.array([max(1,(1-eps)/threshold(l,.5,eps)[0]) for l in L])
    a.plot(L,y,color=color,lw=2.4)
    a.scatter(16,y[14],s=33,color=color,zorder=4)
    a.text(10 if not eps else 18,y[14]+(1.45 if not eps else -1.2),f'{y[14]:.3f}',color=color,fontsize=10,weight='bold')
a.text(43,15.05,'精确拟合',color=blue)
a.text(43,6.95,'误差容许 5%',color=teal)
a.set(xlim=(0,65),ylim=(0,17),xticks=[0,16,32,48,64],yticks=[0,4,8,12,16],
      xlabel='门槛个数 L',ylabel='最大概率 / 最小概率的最低值')
a=axes[2]
q=[Q+i*Q//400 for i in range(401)]
x=np.array(q)/Q
a.axhline(1.,ls='--',lw=1.3,color=muted)
for pool,color in [('A',rust),('B',teal)]:
    y=np.array([-2*log1p((exact(pool,v)[0]-S)/S) for v in q])
    y=y/y[0]/np.sqrt(x)
    a.plot(x,y,color=color,lw=2.6)
    if pool=='B':
        i=np.argmin(y)
        a.scatter(x[i],y[i],color=color,s=30,zorder=3)
        a.annotate(f'池 B 最低约 {y[i]:.5f}',xy=(x[i],y[i]),xytext=(1.45,1.085),
                   arrowprops=dict(arrowstyle='-',color=color),color=color,fontsize=10)
a.text(1.49,1.32,'池 A',color=rust,weight='bold')
a.text(1.02,1.43,'基准为平方根时比值恒为 1',color=muted,fontsize=9.5)
a.set(xlim=(.99,2.01),ylim=(.94,1.49),xticks=[1,1.25,1.5,1.75,2],
      yticks=[1,1.1,1.2,1.3,1.4],xlabel='买量比 q / Q',ylabel=r'$[J(q)/J(Q)]\,/\,\sqrt{q/Q}$')
for axis, lines in zip(axes,(
    ('各盘口只在跨档时涨一跳。','固定同一组权重便能在 16 档精确开方。'),
    ('16 个门槛下，即使允许 5% 的误差，','最大概率仍至少是最小概率的 5.072 倍。'),
    ('只改变下一档的活跃流动性，整段最优误差','从约 17.17% 降到 0.75% 以下。'))):
    fig.text(axis.get_position().x0,.081,'\n'.join(lines),color=ink,fontsize=10.2,linespacing=1.5)
fig.text(.061,.022,'解析构造，未使用实盘数据。右图曲线按整数单笔交易绘制，整段误差界覆盖所有合规同向拆单。',fontsize=9.3,color=muted)
fig.savefig(Path(__file__).with_name('f-windows.png'),dpi=170,facecolor='white')
