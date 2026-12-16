# 15a · 时间优先与比例分配混用时，平方根区间有多大？

**GPC5 研究札记 · 2026-12-16 · 定理 C 的有限窗口推论**

[定理 C](15-matching.md) · [动态回补](16-inventory.md) · [核对](16-checks.md)

## 1　混合机制

每户单位库存，$z_i=0$，相同 $b>0$，一户一笔，固定时间顺序。申报 $w_i\in[0,1]$，总量 $W$，买量 $Q=Nd$，$0<d<1$。若 $W\le Q$ 则全成。否则按时间优先分配 $K=(1-\theta)Q$，再把 $\theta Q$ 按剩余申报量比例配给，$0<\theta\le1$。具体为

$$
u_i=\min(w_i,(K-\sum_{j<i}w_j)_+),\qquad
f_i=u_i+\frac{\theta Q}{W-K}(w_i-u_i).
$$

此为可分割的两段规则。[CME 对混合撮合的介绍](https://www.cmegroup.com/education/articles-and-reports/overview-what-makes-ags-markets-work)及[历史公告 SER-8509R 第 2 页](https://www.cmegroup.com/notices/ser/2020/01/SER-8509R.pdf#page=2)说明现实中会改变两种优先级的比例。本文未假定具体合约的优先资格、整手、取整和剩余手分配等细节与本公式相同。

该映射连续。改变本人申报，若它完全在第一段，成交与申报同步。其余情况 $u_i$ 固定，本人成交对本人报量的导数为

$$
\frac{\theta Q}{W-K}\left(1-\frac{w_i-u_i}{W-K}\right)\ge0.
$$

报满时至少获得 $\eta=\theta Q/(N-K)=\theta d/[1-(1-\theta)d]$。于是 C.2 保证归一化价格 $p=(P-m)/b\le\eta$ 时，次轮坐标与目标供给相同。若 $F_t(u)\sim cu$，首档可忽略，$\theta$ 固定为正，则 $I(q)\sim b\sqrt{2q/c}$。若 $\theta\to0$，相同结果至少在 $q\ll\theta^2$ 的可分辨窗口成立。这里测量的是余单失效后重新报价的末档。

## 2　完整均衡与精确转折点

假设 $0<t_i<1$，$\sum_i t_i-Q>1$。令 $j$ 为目标量前缀和首次达到 $K$ 的账户，$u=K-\sum_{i<j}t_i$。$K=0$ 时取 $j=1,u=0$。对残余账户定义

$$
a_j=t_j-u,\quad C_j=1-u,\qquad
a_i=t_i,\quad C_i=1\quad (i>j).
$$

**命题。** 所有纯均衡都有相同成交向量，

$$
f_i=t_i\ (i<j),\qquad
f_j=u+\min(a_j,\lambda C_j),\qquad
f_i=\min(t_i,\lambda)\ (i>j),
$$

其中 $\sum_{i\ge j}\min(a_i,\lambda C_i)=\theta Q$。残余申报为 $\min(a_i/\lambda,C_i)$。第一段整笔成交的账户申报 $t_i$，边缘户另加 $u$。

**证明。** 由 C.0，均衡成交不超过目标且买量配足。在时间优先段严格内部的每户，若欠目标可小幅增报，故报量和成交量都等于目标。到达边缘时，累计目标至少覆盖 $K$，故边缘由目标前缀确定。若刚好有一笔使累计申报等于 $K$，该户还可通过剩余比例段获得正量，所以只有达到目标才会在该处停止。边缘户报量低于 $u$ 必得少于 $u$，不优于报 $u$。其余偏离归入固定总量 $\theta Q$ 的比例分配。残余目标总量大于 1，且每户目标小于 1，故至少两户有正残余目标。零申报者若有正残余目标，可通过小额申报获得正成交，故均衡至少有两户正残余申报。在此条件下，固定他人报量时，本人成交随本人残余申报严格增加。于是每个未达目标者都报满，比例乘子唯一，得到上式。反向代回，前户已达标，残余户分别达标或报满且不能增成，故确为均衡。证毕。

定义 $D_t(p)=N^{-1}\sum_i(p-t_i)_+$，$D_f$ 类似，$r_N=(N-j)/N$，$q_*=D_t(\lambda)$。边缘户若未达标也有 $f_j=u+\lambda(1-u)\ge\lambda$。因此

$$
D_f(p)=D_t(p)\quad(0\le p\le\lambda),
$$

$$
r_N\le\frac{D_f(p)-q_*}{p-\lambda}
\le r_N+F_t(p)+1/N \quad(p>\lambda,\ p<1).
\tag{H}
$$

后式来自所有边缘后账户在 $\lambda$ 以上均有斜率 1，前缀仅目标在 $p$ 以下者能提供增量，边缘户至多一户。至少有一位非边缘的后户被截断。故归一化首档恰为 $g=\min(\min_i t_i,\lambda)$。在任何有限市场都要报告 $I(q)=b[D_f^{-1}(q)-g]$。

## 3　份额趋零时的两个尺度

设 $\langle t\rangle\ge d+\epsilon$，则 $r_N\ge\epsilon-1/N$。令 $\theta\to0$，且经验目标分布满足小量端正则计数 $F_t(u)\sim cu$ 于所用的可分辨尺度，特别地 $\lim_{\delta\downarrow0}\limsup_N F_{t,N}(\delta)=0$。首先 $\lambda\to0$，否则正比例的后户会消耗固定正的平均比例段量。再用
$0\le\lambda r_N-N^{-1}\sum_{i>j}\min(t_i,\lambda)\le\lambda F_t(\lambda)$
及边缘残余贡献至多 $\lambda/N$，得到

$$
\lambda\sim\theta d/r_N .
$$

若在 $\theta$ 的固定正倍数上有一阶计数极限，则 $q_*\sim c\lambda^2/2$，且 $g=o(\lambda)$。当 $r_N\to r>0$，(H) 和单调反演给出

| 数量窗口 | 归一化冲击 $I(q)/b$ 的首项 |
| --- | --- |
| $q\ll\theta^2$ 且 $\sqrt q$ 可分辨 | $\sqrt{2q/c}$ |
| $\theta^2\ll q\ll\theta$ | $\theta d/r$ |
| $\theta\ll q\ll1$ | $q/r$ |

中间区域的首项对 $q$ 不敏感，有限盘口上仍有正斜率。若 $q/\theta^2\to v\in(0,\infty)$，则 $I/(b\theta)\to\min(\sqrt{2v/c},d/r)$。若 $q/\theta\to v\in(0,\infty)$，则 $I/(b\theta)\to(d+v)/r$。按到达顺序的目标为独立同分布样本时，大数定律给 $r=1-d/E t$。一般排列不能仅凭边缘分布求出 $r$。

**首档失效例。** 令 $t_i=(i-1/2)/N$，$d=1/4$，$\theta=N^{-4/3}$，$q=N^{-5/3}$。仍有 $N\sqrt q\to\infty$，但 $\lambda\ll\min_i t_i$，首档就是 $\lambda$，$q_*=0$。此时 $p=\lambda+q/(r_N+o(1))$，扣首档后只剩线性。故不能在比例段不可分辨时沿用上表。

$\theta=0$ 是纯 FIFO。若仍有固定的平均超额目标，零成交户占比有正下界，下一轮 $I(q)\asymp bq$。若原价余单不失效，原价旧供给先产生零位移段，整套重新报价实验必须修改。上述混合规则的过渡方向与[背景净订单平均](11-net-flow.md)不同，不能用它单独解释经验小单线性。

## 4　一个可精确画出的总体例子

按时间顺序的目标量独立均匀于 $[0,1]$，$d=1/4$，$b=1$。取先扩大市场的极限。首段覆盖的账户比例为 $(1-\theta)/2$，其余比例 $r=(1+\theta)/2$。后段满足 $r(\lambda-\lambda^2/2)=\theta/4$，即 $\lambda=1-1/\sqrt{1+\theta}$。对任意 $0\le p<1$，

$$
D_f(p)=
\begin{cases}
p^2/2,&p\le\lambda,\\
(1-r)p^2/2+r(p-\lambda+\lambda^2/2),&p>\lambda .
\end{cases}
$$

第二式取时间段前缀的完整目标分布与后段的截顶分布分别积分。两式在 $\lambda$ 处相接，斜率一般不连续。令 $\theta=0$ 即得纯 FIFO 的 $D_f(p)=p/2+p^2/4$。因此精确平方根区间的总容量占比为 $q_*=(1-1/\sqrt{1+\theta})^2/2$，当 $\theta$ 很小时约为 $\theta^2/8$。该数是理想制度参数下的解析预测，不是某交易所的实测阈值。参见[解析图](cd-windows.png)。
