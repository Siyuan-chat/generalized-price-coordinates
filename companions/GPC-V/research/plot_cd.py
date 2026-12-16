"""Plot the two analytic finite-window comparisons. No fit or market data."""
from pathlib import Path
import numpy as np
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager, ticker

family = "Noto Sans CJK JP"
font_manager.findfont(family, fallback_to_default=False)
mpl.rcParams.update({"font.family": family, "font.size": 11, "text.color":"#142f43",
                     "axes.labelcolor":"#263c50","ytick.color":"#45596c",
                     "xtick.color":"#45596c","axes.unicode_minus":False,
                     "axes.spines.top":False,"axes.spines.right":False,
                     "axes.edgecolor":"#a0acb6","axes.linewidth":.7})
ink, blue, green, rust = "#183451","#3864b2","#007d72","#bf542d"
fig, (ax, bx) = plt.subplots(1,2,figsize=(13.6,5.3))
fig.subplots_adjust(left=.069, bottom=.199, top=.747, right=.969, wspace=.255)
fig.text(.029,.91,"GPC5    /    撮合顺序与库存回补如何影响价格",weight="bold",fontsize=19)
fig.text(.029,.845,"两项独立的解析实验    ·    所有曲线均由出清方程直接计算",fontsize=11,color="#4c6376")
for a in (ax,bx):
    a.grid(True,which="major",lw=.75,color="#dfe7ec")
    a.set_axisbelow(True)
    a.tick_params(axis='both',length=3,pad=5)
    a.minorticks_off()
ax.set_title("A    增加比例分配份额，平方根区间向右延伸",loc="left",fontsize=14,weight="bold",pad=12)
q=np.geomspace(1.e-7,.03,1500)
for idx,(theta, color, label) in enumerate([(1.,ink,"纯比例"),(.20,green,"20% 比例"),(.03,rust,"3% 比例"),(0.,blue,"纯 FIFO")]):
    r=(1+theta)/2
    ell=1-1/np.sqrt(1+theta)
    q0=ell**2/2
    p=np.sqrt(2*q)
    above=q>q0
    # Solve the upper branch in p-ell to avoid cancellation.
    B=(1-r)*ell+r
    v=q[above]-q0
    p[above]=ell+2*v/(B+np.sqrt(B*B+2*(1-r)*v))
    d=np.where(p<=ell,p*p/2,(1-r)*p*p/2+r*(p-ell+ell**2/2))
    assert np.max(abs(d/q-1))<1e-9
    ax.loglog(q,p,lw=2.35,color=color,label=label,zorder=6-idx)
    if idx in (1,2):
        ax.scatter([q0],[ell],s=40,color=color,edgecolor='white',zorder=8)
ax.set_xlim(q[0],q[-1]); ax.set_ylim(1.e-7,.4)
ax.set_xlabel("测试量占初始总容量的比例  q");ax.set_ylabel("末价冲击  I(q)")
ax.set_xticks(10.**np.arange(-7,-1))
ax.set_yticks(10.**np.arange(-7,0))
ax.minorticks_off()
ax.legend(ncol=2,loc='upper left',fontsize=9,framealpha=.95,edgecolor='none',columnspacing=1.35)
bx.set_title("B    近似幂律在已证明窗口内偏离多少",loc="left",fontsize=14,weight="bold",pad=12)
p=np.linspace(.000001,.1,1001)
for ratio,col,label in [(np.exp(p/3),rust,"均匀保留，比较立方根首项"),(np.sqrt(1-p/2),green,"半数补齐，比较平方根首项")]:
    err=100*(ratio-1)
    bx.plot(p,err,lw=2.6,color=col,label=label)
bx.axhline(0,color=ink,lw=.8)
bx.set_xlim(0,.10);bx.set_ylim(-3,4.5)
bx.set_xlabel("相对共同基准价的位移  p");bx.set_ylabel("精确响应 / 渐近首项 − 1")
bx.yaxis.set_major_formatter(ticker.FuncFormatter(lambda y,_: f"{y:g}%"))
bx.legend(loc="upper left",fontsize=9,edgecolor='none')
bx.text(.098,3.67,"+3.39%",ha='right',color=rust,weight='bold',fontsize=10)
bx.text(.098,-2.05,"−2.53%",ha='right',color=green,weight='bold',fontsize=10)
fig.text(.069,.037,"圆点表示两种混合制度的精确转折点。各市场的目标成交量同分布。",fontsize=9,color="#4c6376")
fig.text(.575,.037,"两种稳态的平均成交量与平均缺仓相同。右端取窗口边界的极限。",fontsize=9,color="#4c6376")
fig.savefig(Path(__file__).with_name("cd-windows.png"),dpi=149)
