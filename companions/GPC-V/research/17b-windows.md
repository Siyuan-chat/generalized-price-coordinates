# 17b · 平方根在什么数量窗口可见？

**GPC5 研究札记 · 2026-12-16 · 撮合份额、普通净量与成交量时钟**

[主定理 E](17-signed-impact.md) · [混合优先级](15a-priority.md) · [库存解析解](16a-boundaries.md) · [核对](17-checks.md)

本篇先取总体市场。除特别说明外，起点在报价交界、两侧对称且窗口内按净量重出清。正量响应记为 $P(t)$，其奇延拓记为 $G(t)$，均为相对基准的位移。普通净量为 $B$。当任务方向独立且等概率时，

$$
J(q)=\frac12 E[G(B+q)-G(B-q)].
\tag{W1}
$$

本篇的 $P$ 省略了主定理中的价格基准 $m$。全部测试均需可成交。第 1、2 节取 $B$ 在 $[-w,w]$ 均匀，标准差为 $a=w/\sqrt3$，$w$ 是半宽。第 3–5 节放宽这个假设。

## 1　撮合规则给上界，普通流给下界

由 (W1) 换元并用奇性，

$$
J(q)=\frac1{2w}\int_{|q-w|}^{q+w}P(t)\,dt,\qquad q,w>0 .
\tag{W2}
$$

这里积分权重非负。若 $P(t)=K t^\delta$，则

$$
\frac{J(q)}{K q^\delta}=R_\delta(w/q),\qquad
R_\delta(v)=\frac{(1+v)^{1+\delta}-|1-v|^{1+\delta}}{2v(1+\delta)} .
\tag{W3}
$$

$R_\delta(0)=1$。当 $0<\delta<1$，$R_\delta$ 在正半轴严格递减，且 $R_\delta(v)\sim v^{\delta-1}$ 于无穷。事实上 $R_\delta(v)$ 是 $[g_\delta(1+t)+g_\delta(1-t)]/2$ 在 $0\le t\le v$ 的平均，该被积函数对 $t>0$ 严格递减，在 1 处连续。对任意与方向独立的普通量，(W1) 对纯幂响应的归一化值也是同一函数在 $t=|B|/q$ 上的期望。普通流分布固定时，$J(q)/(Kq^\delta)$ 非降。这也证明了主文高斯曲线的单调性。固定权重的正混合保留非降性。

### 推论 E.1　混合撮合的双边界

取 [15a 第 4 节](15a-priority.md) 的理想撮合模型，两侧分别按其成交向量准备，再按 [17a](17a-market.md) 双向交易。均匀目标量、首轮需求 $d=1/4$、$b=1$。这里研究的是 C 的一次配给实验，并未假设其目标分布是 D 的长期平稳分布。比例分配份额为 $\theta$，先由时间优先分配其余份额。记

$$
\lambda=1-(1+\theta)^{-1/2},\qquad
q_*(\theta)=\lambda^2/2,\qquad r_*=(1+\theta)/2 .
$$

对 $q,w>0$，若 $q+w\le q_*(\theta)$，则 $J(q)=\sqrt{2q}\,R_{1/2}(w/q)$ **精确成立**。特别地，给定 $0<\epsilon<1$，令 $v_\epsilon$ 是 $R_{1/2}(v_\epsilon)=1-\epsilon$ 的唯一正根，则

$$
\boxed{\quad w/v_\epsilon\le q\le q_*(\theta)-w\quad}
\tag{W4}
$$

是相对 $\sqrt{2q}$ 的误差不超过 $\epsilon$ 的保证区间。它非空恰当 $w(1+1/v_\epsilon)\le q_*(\theta)$。这里判断的是整个已证明区间是否存在，不把该充分区间当成所有满足容差的点集。

取容差 5%，直接代入得 $v_{0.05}=24/25$（$1\pm24/25$ 的平方根为 $7/5,1/5$）。因此保证区间和对应的份额条件为

$$
\frac{25w}{24}\le q\le q_*(\theta)-w,\qquad
q_*(\theta)\ge\frac{49w}{24}.
\tag{W4a}
$$

若右端条件在 $[0,1]$ 内可行，则 $\theta\ge(1-\sqrt{49w/12})^{-2}-1$ 恰好保证该区间非空。例如 $w=10^{-4}$ 时，下限份额约为 4.17%。若 $\theta=20\%$，则 $q$ 可从 $1.042\times10^{-4}$ 到 $3.6957\times10^{-3}$。这些比例的分母全为单侧初始容量，不能直接与日成交量占比相比。

**更强的极限判据。** 允许 $\theta$ 随 $q$ 变化，$q,w\downarrow0$，约定 $q/0=+\infty$。有

$$
\boxed{
\frac{J(q)}{\sqrt{2q}}\to1
\quad\Longleftrightarrow\quad
w/q\to0\ \text{且}\ \limsup q/q_*(\theta)\le1 .
}
\tag{W5}
$$

**证明。** [15a](15a-priority.md) 的完整坐标在 $\lambda$ 以下为 $p^2/2$，以上斜率至少 $r_*\ge1/2$，且整个坐标不低于 $p^2/2$。故

$$
P(t)\le\min(\sqrt{2t},\lambda+2t),\qquad
P(t)\ge\min(\sqrt{2t},\lambda).
$$

由 (W2) 和 (W3)，比值至多 $R_{1/2}(w/q)$，趋于 1 必须有 $w/q\to0$。此时由单调性，比值被 $P(q\pm w)/\sqrt{2q}$ 夹住。若沿子列 $q/q_*\ge1+\epsilon$，上界至多 $(1+\epsilon)^{-1/2}+o(1)$。反向用下界直接夹逼。证毕。

由此存在宽度比发散的内部量级 $w\ll q\ll q_*$ 当且仅当 $w=o(q_*)$。在 $\theta\to0$ 时，$q_*\sim\theta^2/8$。若反而 $w\gg\theta^2$，则对任何趋零的任务量都有

$$
0\le \frac{J(q)}{\sqrt{2q}}
\le\frac{\lambda}{\sqrt{2w}}+\sqrt{2q}\ \longrightarrow\ 0.
$$

这是因为 (W2) 中常数项贡献 $\lambda\min(1,q/w)$，线性项贡献 $2q$。纯时间优先 $\theta=0$ 亦在此界内。这项极限否定指定的平方根首项，不排除随市场尺度改变的其他拟合系数。在有限市场还应核对 [15a 的首档反例](15a-priority.md)，不能只按比例份额判断。

## 2　由 D 的精确库存解得到有限误差

对 [16a 第 6 节](16a-boundaries.md) 的一半完全补齐、一半不补市场，$d=0.1$，$b=1$。在 $0<t<1/190$，

$$
P(t)=(\sqrt{t^2+8t}-t)/2,\qquad
\sqrt{0.95}\le P(t)/\sqrt{2t}\le1.
$$

由 (W2)，只要 $q+w<1/190$，有

$$
\sqrt{0.95}\,R_{1/2}(w/q)
\le J(q)/\sqrt{2q}
\le R_{1/2}(w/q).
\tag{W6}
$$

若再有 $q\ge2w$，则相对误差至多 $1-\sqrt{0.95}\,R_{1/2}(1/2)<3.61\%$。若 $q\ll w$ 且 $w\to0$，直接用连续场的区间平均得 $J(q)\sim q\sqrt{2/w}$。该模型的上界来自 D 的库存分布，与 (W4) 属于两个独立实验。在均匀比例回补的立方根例子中，$P(t)$ 与 $(2t/M)^{1/3}$ 的比值在保证窗口内介于 1 和 $e^{0.1/3}$，故在 $q+w<M e^{-0.1}/2000$ 时，归一化均值介于 $R_{1/3}(w/q)$ 与 $e^{0.1/3}R_{1/3}(w/q)$。

## 3　普通流在零点的分布决定小量端

### 推论 E.2　小量线性的精确条件

先取纯幂 $P(t)=K t^\delta$，$0<\delta<1$，普通净量为 $aZ$，$Z$ 的分布固定且与任务方向独立，$x=q/a\downarrow0$。此处 $a$ 是尺度参数。可取有界支撑且全部价格位于幂律窗口，也可对全域纯幂响应另要求 $E|Z|^\delta<\infty$，以保证原有符号期望存在。令 $Y=|Z|$，

$$
\psi_\delta(t)=\tfrac12[g_\delta(1+t)+g_\delta(1-t)] .
$$

由 (W1)，$J(q)=Kq^\delta E\psi_\delta(Y/x)$。该函数严格为正，$\psi_\delta(0)=1$，且 $\psi_\delta(t)\sim\delta t^{\delta-1}$ 于无穷。因而

$$
\boxed{\quad
0<\lim_{x\to0}\frac{J(q)}{K q a^{\delta-1}}<\infty
\quad\Longleftrightarrow\quad E|Z|^{\delta-1}<\infty.
\quad}
\tag{W7}
$$

若负矩有限，$x^{\delta-1}\psi_\delta(Y/x)$ 在 $Y>0$ 趋于 $\delta Y^{\delta-1}$，由常数乘 $Y^{\delta-1}$ 支配。若负矩发散，Fatou 引理给比值趋于正无穷，零点原子按正无穷处理。若零点有质量 $\pi>0$，则由有界收敛立即得 $J(q)\sim\pi Kq^\delta$。

还有一个直接把该结论用于 C、D 总体价格图的办法。若 $P$ 凹、递增、$P(0)=0$，且 $P(t)\sim Kt^\delta$，取 $Y$ 有界、$a\to0$，则上述各结论仍成立。证明如下。任取 $0<\epsilon<1$，用 $[(1-\epsilon)t,t]$ 和 $[t,(1+\epsilon)t]$ 上的割线夹住左右导数。先令 $t\to0$ 再令 $\epsilon\downarrow0$，导数均渐近等于 $K\delta t^{\delta-1}$。凹函数在任意远离零的紧区间绝对连续，在零点由连续性取极限。因此给定任意小容差，充分小窗口内任意两个价格的正差均被对应纯幂差的 $1\pm$ 该容差倍夹住，跨零时把两侧相加即可。此法避免了小量差分时相对误差被放大，适用范围为总体凹逆价。有限首档跳跃仍用 (E7)。

### 零点附近有大量抵消时的其他指数

若 $Y$ 在零点无原子，且某个正邻域中有密度 $f_Y(y)\sim C_0\alpha y^{\alpha-1}$，$\alpha>0$，则

| 条件 | $J(q)/(K q^\delta)$ 的首项 |
| --- | --- |
| $0<\alpha<1-\delta$ | $C_0\alpha x^\alpha \int_0^\infty \psi_\delta(t)t^{\alpha-1}dt$ |
| $\alpha=1-\delta$ | $C_0\alpha\delta x^{1-\delta}\log(1/x)$ |
| $\alpha>1-\delta$ | $\delta E Y^{\delta-1}x^{1-\delta}$ |

**证明。** 固定小正数 $s$，$Y\ge s$ 的贡献为 $O(x^{1-\delta})$。在 $Y<s$ 换元 $y=xt$，用密度首项的两侧界。新积分的尾部被积函数渐近为 $\delta t^{\alpha+\delta-2}$。第一种情形积分收敛，第二种产生 $\delta\log(s/x)$。令 $s\downarrow0$ 消去密度近似误差。第三种直接用 (W7)。例如机械指数 $1/2$、$\alpha=1/4$ 时，小量端在固定普通流尺度下呈 $3/4$ 次幂。即使没有零点原子，线性仍然可能失败。

## 4　从成交量时钟到参与率

每单位为 $v$ 股，单侧容量为 $M$ 股，$\chi=v/M$。令 $\mathcal D=V_{\rm day}/v$，窗口成交量时间 $T=(r+k)/\mathcal D$，日成交量占比 $\phi=k/\mathcal D$，参与率 $\eta=k/(r+k)=\phi/T$。由 [17a 的 (M4)](17a-market.md)，

$$
z=\frac{\eta\sqrt{\mathcal D T}}{\sqrt{1-\eta}},\qquad
q=\frac{V_{\rm day}}{M}\phi .
$$

固定分母和状态环境后，主定理在高斯极限下给

$$
\mathcal I\simeq K(V_{\rm day}/M)^\delta \phi^\delta H_\delta(z).
\tag{W8}
$$

对 $0<\delta<1$，令两端首项交于 $z_\times=A_\delta^{-1/(1-\delta)}$。若 $\mathcal D T\to\infty$，则

$$
\eta_\times=
\frac{2z_\times}{\sqrt{4\mathcal D T+z_\times^2}+z_\times}
\sim\frac{z_\times}{\sqrt{\mathcal D T}},
\qquad
\phi_\times\sim z_\times\sqrt{T/\mathcal D}.
$$

这里的 $-1/2$ 与 $+1/2$ 有不同来源。即使 $\delta=1/3$，独立等量普通单位仍给 $\eta_\times\propto T^{-1/2}$。更一般地，若普通净量以日成交量计的条件尺度为 $A T^\xi$，形状不变、不随参与率变，且 (W7) 适用，则 $\eta_\times\propto T^{\xi-1}$。该近似只适用于可满足 $M|B|/V_{\rm day}\le(1-\eta)T$ 的窗口。特别地，固定 $A>0,\xi<1$ 时不能把不变形状假设延伸至任意短时长或任意接近一的参与率。将十个同向碎单当作十次独立交易会错误缩小该尺度。若沿样本 $a\sim c q^\zeta$ 且 $0<\zeta<1$，则小量端的观测指数为 $1-\zeta(1-\delta)$。例如 $\delta=1/3$ 且 $\zeta=3/4$ 也可给 $1/2$。仅凭混合时长的平方根曲线无法反推出机械指数。

### 等量等待的观察

给定单笔任务 $q$，等到此后普通成交总量恰好为 $q$ 才测量。此时 $|B|\le q$。该不等式由逐笔结算给出，无须普通交易相互独立。令 $U=\epsilon B/q\in[-1,1]$。从报价交界出发，对两侧相同的机械首项有

$$
\frac{E[\epsilon(P_{\rm end}-m)]}{Kq^\delta}=E(1+U)^\delta+o(1).
$$

因为缩放后的价格在 $[0,2]$ 上一致趋于对应的幂函数。若 $E U=0$，由弦线下界与 Jensen 不等式，

$$
\boxed{2^{\delta-1}\le E(1+U)^\delta\le1.}
\tag{W9}
$$

若最后一笔使额外量一致为 $o(q)$，先以有符号函数 $g_\delta(1+U)$ 表示位移。将 $U$ 截至 $[-1,1]$，一致连续性保证代价为 $o(1)$。再对截断变量应用弦线和 Jensen 界。这里仍需 $EU=o(1)$。若有限市场使用 (E5)，需起始状态在该抽样条件下仍有同一极限和矩界。若 $U=-1$ 几乎必然，全部抵消，正下界失效。该时钟能保留平方根阶，无法单独解释零即时响应后出现延迟冲击。见 [实证对照](17-checks.md)。

### 随机分母与条件抽样

设 $\mathcal C$ 表示用来分组的规模、时间、容量、参考价和状态变量。条件于该信息，所用价格图、起点、$a$ 与 $q$ 均须确定，否则先扩充条件信息再分层平均。正分母 $S$ 例如日内波幅。即使 $S$ 与普通净量有关，若对 $\epsilon=\pm1$ 两个方向都有

$$
E[S^{-1}\mathbf1_{\{Z\in dz,\,\text{方向}=\epsilon\}}\mid\mathcal C]
=\tfrac12\mu_{\mathcal C}(dz)
$$

且 $\mu_{\mathcal C}$ 是有限正测度，则有符号均值恰等于 (W1) 中用 $\mu_{\mathcal C}$ 代替概率、令 $B=aZ$ 的积分。两端相同的起始价格项精确抵消。纯幂且测度在所用序列中固定时，小量首项系数为 $K\delta\int |z|^{\delta-1}\mu_{\mathcal C}(dz)$，大单为 $K\mu_{\mathcal C}(\mathbb R)$，需相应可积性。中价改用对数时，局部首项再除以 $m$，见 [17a](17a-market.md)。若 $S$ 为常数，该测度总质量就是 $1/S$。若 $\mathcal C$ 本身随样本变化，则应先在组内使用所需的条件极限，再按该组分布平均。需要相应的一致可积性。以日量作分母时 $q=\phi V_{\rm day}/M$ 的换算也应在这一步内完成。日内最高、最低价格及成交量均可能受被观测任务影响，给定这些量后的方向对称性不能从无条件独立推出。

## 5　条件选择和方向相关性的反例

- 若 $B=\epsilon a$，起点仍在零，固定 $a>0$ 时 $q\to0$ 得 $J\to P(a)>0$。此时 (W1) 所需的方向独立性失效。
- 若初始累计净量固定在某个正常内点，价格图在该点可微且导数连续，普通流支撑趋零，则即使 $q\gg a$ 也只量到局部线性。见 [17a 的 (M7)](17a-market.md)。
- 固定抽样权重时，每种背景流和纯平方根响应给出的 $J/\sqrt q$ 都非降。若样本分为两类，均无普通流、系数分别为 2 和 1，让小任务只来自前一类，大任务只来自后一类，就会观察到归一化回落。这个构造仅证明选择效应可能改变结论，没有识别任何现实市场的选择机制。
- 每个状态单独排除平方根也不排除均值恰好开方。数量 $(1,4)$ 下两个状态响应分别为 $(1,1)$ 与 $(1,3)$，等权平均为 $(1,2)$。相反，若同一状态及其两种执行都满足共同的线性不等式，如 $J(2q)>2J(q)$，同样权重取平均仍满足。参见 [16b](16b-rule-limits.md)。

这些边界把三个问题分开。库存和交付规则选择机械价格图。普通流与观察时钟决定在何处看见该图。分箱方式决定哪些状态实际进入均值。
