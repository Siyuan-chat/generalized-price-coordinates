# 17c · 固定比例补仓的精确首项与有限账户分辨率

**GPC5 研究札记 · 2026-12-16 · 定理 E 的独立推论**

[主定理](17-signed-impact.md) · [原命题](16a-boundaries.md) · [库存递推](16-inventory.md)

每期保留相同比例的缺仓时，极小的库存缺口需要一连串逐步缩小的资金需求。[原命题](16a-boundaries.md) 的 (D9) 给出了冲击的对数阶。下面求出价格首项的乘法常数，证明在有限账户市场中何时能观察到这一首项，再把它带入有背景净流的有符号平均。这里需要分别测量相对共同基准价的位移与扣除初始最佳卖价后的位移。

## 1　模型和结论

沿用 (D1)。每侧有 $N$ 个单位目标库存账户。$X_{i,j}\in[0,1]$ 是账户 $i$ 在第 $j$ 轮成交后的缺仓。初始状态任意，未来资金需求与之独立。各户各期资金需求 $L_{i,j}\in(0,1]$ 独立同分布，$F(v)=\Pr(L\le v)\sim cv$，$0<c<\infty$。固定 $0<\rho<1$，每轮补仓后保留 $\rho X_{i,j-1}$ 的缺仓。令

$$
\ell=\log(1/\rho),\qquad 0<\kappa\le1/2,\qquad A=1/\kappa-1>0 .
$$

固定当轮需求占比 $d\in(0,1)$，成交不超过理想量，欠目标户成交后的缺仓不低于 $d$。因而只需用到 (D1)、(D2) 的两个推论。省略账户下标，记 $X$ 和 $X'$ 为相邻两轮的状态，则

$$
X'\le\max\{\rho X,\kappa(\rho X+L)\}\le\max\{\rho X,L\},
\qquad
\{X'\le u\}=\{\rho X\le u,\ L\le u/\kappa-\rho X\}
\quad(0<u<d).
\tag{F1}
$$

$u$ 为标准化价格位移。卖侧价格为 $m+bu$，$b>0$。用一侧的 $N$ 单位总目标容量归一化股数。记总体稳态累计分布为 $H$，相应股数坐标为 $D(u)=\int_0^u H(v)\,dv$，正量逆为 $p(q)=D^{-1}(q)$。第 $n$ 轮后的有限市场对应量为

$$
H_N(u)=\frac1N\sum_i \mathbf1_{\{X_{i,n}\le u\}},\qquad
D_N(u)=\frac1N\sum_i(u-X_{i,n})_+,\qquad
p_N(q)=\inf\{u\in[0,1]:D_N(u)\ge q\},\quad q>0.
$$

若集合为空，仅在估计概率和矩时把 $p_N(q)$ 延拓为 1。实际没有足量成交时不赋予成交价，第 5 节给出所有测试路径都能成交的条件。

**独立推论。** 定义

$$
p_*(q)=\frac{e^{3\ell/2}}{cA}
\exp\!\left[-\sqrt{2\ell\log(1/q)}\right].
\tag{F2}
$$

总体稳态的正量逆满足 $p(q)\sim p_*(q)$。总体最佳卖价为 $m$，故冲击为 $b p(q)$。

设 $q$ 为测试量，$a$ 为背景净量尺度，$h=\max(a,q)\downarrow0$。无背景时取 $a=0$。令

$$
w=p_*(h),\qquad B=\log(1/w),\qquad
\Gamma_N=\frac{\log(Nh/w)}{B}.
$$

有限市场取稳态，或使历史长度满足 $n-B/\ell\to+\infty$。对任一固定 $t>0$，有

$$
\boxed{\quad \frac{p_N(ht)}{p_*(h)}\ \xrightarrow{\Pr}\ 1
\quad\Longleftrightarrow\quad
\liminf \Gamma_N\ge0 .\quad}
\tag{F3}
$$

条件成立时，对每个 $s>0$，$E|p_N(ht)/w-1|^s\to0$。特别地有 $L^1$ 收敛。$Nh$ 有正下界是一个便利的充分条件。

令 $g_N=\min_i X_{i,n}$。若 $\Gamma_N\to\gamma\in[0,+\infty]$，则

$$
\frac{g_N}{w}\longrightarrow e^{-\ell\gamma},\qquad
\frac{p_N(ht)-g_N}{w}\longrightarrow 1-e^{-\ell\gamma}
\tag{F4}
$$

也对每个有限正阶绝对误差矩成立，约定 $e^{-\infty}=0$。在 (F3) 的可分辨区间内，扣除首档后保留完整首项的充要条件为 $\Gamma_N\to+\infty$。例如 $Nh$ 趋于正常数时，$\gamma=1$，扣除首档后的系数只剩 $1-\rho$。

## 2　从逐户递推得到比对数阶更精细的估计

记 $x=\log(1/u)$，并取

$$
\omega(s)=\sup_{0<v\le s/\kappa}\left|F(v)/(cv)-1\right|.
$$

固定充分小的 $\tau>0$，使 $\tau/\rho<d$ 且 $\omega(\tau/\rho)<1/2$。对小 $u$，取最小的非负整数 $J$ 使 $u\rho^{-J}\ge\tau$。记 $u_j=u\rho^{-j}$，则 $u_J\in[\tau,\tau/\rho)$，$J=x/\ell+O(1)$。

以下构造对任意一户都有效。令 $K$ 为上一轮该户的分布函数，$K'$ 表示下一轮的分布函数。由 (F1) 与本期资金需求的独立性，

$$
K'(v)=E[\mathbf1_{\{\rho X\le v\}} F(v/\kappa-\rho X)]
\le c v(1+\omega(v))\left[A K(v/\rho)+\int_0^1 K(tv/\rho)\,dt\right].
\tag{F5}
$$

方括号中的积分来自 $E(v-\rho X)_+=\int_0^v K(y/\rho)\,dy$。此式允许分布含原子。逐轮展开上界，每往前追溯一步，所用自变量至多增加到原来的 $1/\rho$ 倍。第 $j$ 步的误差由 $1+\omega(u_j)$ 控制。在最早一轮以常数 1 控制分布函数。对幂函数 $v^k$，(F5) 的方括号给出 $(v/\rho)^k[A+1/(k+1)]$，乘外面的 $v$ 后次数增加一。因此只要 $n\ge J$，就有逐户上界

$$
\Pr(X_{i,n}\le u)\le U(u)
=\left(\prod_{j=0}^{J-1}c A u_j\right)
\prod_{j=0}^{J-1}\left[(1+\omega(u_j))
\left(1+\frac{1}{(j+1)A}\right)\right].
\tag{F6}
$$

下界需要保留跨账户独立性。取固定 $J_0$ 使 $\rho^{J_0}\le\tau$。在紧邻最后 $J$ 轮之前的连续 $J_0$ 轮要求本户 $L\le\tau$，由 (F1) 先把缺仓降至不超过 $\tau\le u_J$。再对 $j=J-1,\ldots,0$，在第 $n-j$ 轮要求 $L_{i,n-j}\le A u_j$。若轮前 $X\le u_{j+1}$，则 $\rho X\le u_j$，故轮后 $X'\le u_j$。记整段事件为 $E_i(u)$。只要 $n\ge J+J_0$，有

$$
E_i(u)\subseteq\{X_{i,n}\le u\},\qquad
\Pr(E_i(u))\ge V(u)
=F(\tau)^{J_0}\prod_{j=0}^{J-1}c A u_j(1-\omega(u_j)).
\tag{F7}
$$

各 $E_i(u)$ 只使用本户的独立资金需求。即使各户成交因共同乘子相关，这些充分事件仍相互独立。平稳初态可以向前取任意长的一段历史。上述两界在总体稳态中同样成立。

对固定的任意小 $\epsilon>0$，只有有界多个 $u_j$ 大于 $\epsilon$，故 $\sum_{j<J}\omega(u_j)=o(J)$。在 (F6) 中，额外的对数和不超过 $A^{-1}\sum_{j<J}1/(j+1)=O(\log J)$。两个界共享的乘积满足

$$
\log\prod_{j<J}c A u_j
=J\log(cA)-Jx+\frac{\ell J(J-1)}2
=-\frac{x^2}{2\ell}+
\left(\frac{\log(cA)}{\ell}-\frac12\right)x+O(1).
$$

因此对于 $W=U,V,H$，均有

$$
\log W(u)=-\frac{x^2}{2\ell}+
\left(\frac{\log(cA)}{\ell}-\frac12\right)x+o(x).
\tag{F8}
$$

这个线性修正决定了逆函数的乘法常数。只给出 $O(x)$ 的余项无法确定它。

## 3　总体坐标反演

由 (F7)，任意小的正 $u$ 都有 $H(u)>0$，故总体最佳卖价为 $m$。用单调性夹住积分，

$$
\frac{u}{\sqrt{x}}H\!\left((1-x^{-1/2})u\right)
\le D(u)\le u H(u).
$$

下界把 $x$ 改变 $O(x^{-1/2})$，对 (F8) 的影响为 $o(x)$。于是

$$
\log D(u)=-\frac{x^2}{2\ell}+
\left(\frac{\log(cA)}{\ell}-\frac32\right)x+o(x).
\tag{F9}
$$

代入 $q=D(u)$，完成平方得到

$$
\log\frac1{p(q)}
=\sqrt{2\ell\log(1/q)}+\log(cA)-\frac{3\ell}{2}+o(1).
$$

这就证明了 (F2)。对任意固定 $t>0$，$p_*(ht)/p_*(h)\to1$。故尺度趋零时，同一侧两个固定正倍数量的价格比趋于 1，价格位移本身仍趋于零。

## 4　有限账户的精确分辨率

取任意固定 $v>0$，(F8) 在 $u=vw$ 处适用。因为 $J=B/\ell+O(1)$，假定的历史长度足以覆盖 (F6)、(F7)。由 $B=\sqrt{2\ell\log(1/h)}+\log(cA)-3\ell/2$，有

$$
\log W(vw)=\log(h/w)+\frac{B}{\ell}\log v+o(B)
\quad(W=U,V).
\tag{F10}
$$

**下方估计。** 取 $0<v<1$。由 $D_N(vw)\le vw H_N(vw)$ 及 Markov 不等式，

$$
\Pr(p_N(ht)\le vw)\le\frac{vw U(vw)}{ht}
=\frac vt\exp\!\left[\frac{B}{\ell}\log v+o(B)\right]\to0.
$$

**上方估计。** 设 $\liminf\Gamma_N\ge0$。取 $1<v'<v$。由 (F7) 可独立计数的充分事件期望户数至少为

$$
N V(v'w)=\exp\!\left[B\left(\Gamma_N+\frac{\log v'}{\ell}+o(1)\right)\right]
\ge \exp(c_1 B)
$$

其中 $c_1>0$ 固定。二项下尾界表明，除去概率不超过 $\exp[-\exp(c_1 B)/8]$ 的事件，有 $H_N(v'w)\ge V(v'w)/2$。再用

$$
D_N(vw)\ge(v-v')wH_N(v'w),\qquad
\frac{wV(v'w)}h\to\infty,
$$

知 $p_N(ht)\le vw$。由于延拓价格满足 $p_N(ht)/w\le e^B$，该例外概率乘以 $e^{sB}$ 仍趋于零，对每个固定 $s>0$ 均成立。两项估计合并，再令 $v$ 趋于 1，得到所有有限正阶绝对误差矩的收敛。

**必要性。** 若有子序列 $\Gamma_N\le-\epsilon$，取 $1<v<e^{\ell\epsilon}$。依 (F10) 和并集界，

$$
\Pr(g_N\le vw)\le N U(vw)\to0 .
$$

此时 $p_N(ht)\ge g_N$，故比值不可能依概率趋于 1。至此证明 (F3)。

**首档。** 若 $\Gamma_N\to\gamma\in[0,+\infty]$，对 $0<v<e^{-\ell\gamma}$，上式仍给 $\Pr(g_N\le vw)\to0$。对 $v>e^{-\ell\gamma}$，(F7) 给

$$
\Pr(g_N>vw)\le\exp[-N V(vw)]\to0.
$$

因 $0\le g_N\le p_N(ht)$，(F3) 的矩界同时给出 (F4)。若 $\liminf\Gamma_N\ge0$ 但 $\Gamma_N$ 不趋于正无穷，总有一条有限极限的子序列，沿它首档不能忽略。

**供平均使用的包络。** $D_N$ 为凸函数，正量逆 $p_N$ 为非减凹函数，取右极限 $p_N(0+)=g_N$ 并在容量末端截平到 1 后仍有

$$
0\le\frac{p_N(ht)}w\le(1+t)\frac{p_N(h)}w,\qquad t>0.
\tag{F11}
$$

由单调性和 (F3)，在任意 $0<t_1<t_2<\infty$ 上，$p_N(ht)/w$ 到 1 的最大绝对误差也在每个有限正阶矩中趋于零。这里没有对包含零的闭区间声称一致收敛。

## 5　独立背景交易下的平均冲击

用共同价格 $m$ 连接两侧。令两侧均满足上述条件，参数相同，两侧盘口状态可以相关。窗口内计划冻结，按累计净成交量重出清，允许恢复此前交付的库存。以 $P_N(0)=m$，并令

$$
P_N(y)-m=b\,\mathrm{sgn}(y)\,p_N^{\mathrm{sgn}(y)}(|y|),\qquad y\ne0.
$$

这里 $+$ 为卖方交付，$-$ 为买方承接。假定 $m>b>0$。初始参考价只要给定盘口状态后与测试方向独立，在等概率方向的有符号均值中也会抵消。该价格图含首档，和 (F4) 中扣除首档的位移分开使用。

若两侧首档不同，零量时的可执行中价是 $m+b(\min_i X_i^+-\min_i X_i^-)/2$。以它替换零点选定价格时，起点修正乘 $E\epsilon=0$，终点在零处的修正乘 $[\Pr(S_r=-k)-\Pr(S_r=k)]/2=0$。在以下方向独立与对称条件下，平均结论保持不变。

令 $r$ 为独立背景单数，$S_r$ 为独立等概率正负号之和，每单位相对量为 $\chi$。任务有 $k\ge1$ 个同向单位，方向独立等概率，背景、方向均独立于初始盘口状态。写 $q=k\chi$，$a=\chi\sqrt r$，$h=\max(a,q)$，$z=k/\sqrt r$。给定两侧盘口状态后，任务方向和背景平均为

$$
I_N=\tfrac12 E_S[P_N(\chi(S_r+k))-P_N(\chi(S_r-k))].
$$

为保证可成交，固定小 $u_0\in(0,\tau)$，取 $0<v_0<u_0 V(u_0/2)/4$，要求 $(r+k)\chi\le v_0$。由 (F7) 和二项集中，两侧都满足 $D_N(u_0)\ge v_0$ 的概率至少为 $1-2e^{-c_2N}$，其中 $c_2>0$。这个条件只筛选初始状态，保留的每个窗口中全部路径都能出清。以下结果对上述数学延拓在全体状态上的均值成立，也对给定这一可成交事件的真实均值成立。后者由全体状态的 $L^1$ 收敛及事件概率趋于 1 得到。

在 (F3) 条件下，令 $r\to\infty$，$h\downarrow0$，以 $\Phi_{\rm G}$ 表示标准正态分布函数。则对盘口状态取 $L^1$，有

$$
\begin{array}{ll}
\displaystyle\frac{I_N}{b w z}\longrightarrow\sqrt{2/\pi},
&z\to0,\\[5pt]
\displaystyle\frac{I_N}{b w}\longrightarrow2\Phi_{\rm G}(z_0)-1,
&z\to z_0\in(0,\infty),\\[5pt]
\displaystyle\frac{I_N}{b w}\longrightarrow1,
&z\to\infty .
\end{array}
\tag{F12}
$$

**证明。** 记 $R_N(t)=[P_N(ht)-m]/(bw)$。由 (F3)、(F11)，在离零有正距离的任意紧集上 $R_N$ 在 $L^1$ 中一致趋于 $\mathrm{sgn}$。且 $|R_N(t)|\le (1+|t|)M_N$，其中 $M_N$ 为两侧 $p_N^\pm(h)/w$ 的和，具有一致有界的各固定正阶矩。若 $z$ 有有限正极限，两个缩放输入依分布趋于 $(Z\pm z_0)/\max(1,z_0)$，$Z$ 为标准正态。若 $z\to\infty$，两者分别趋于 $\pm1$。在两种情形下，极限在零处均无原子。截掉零附近和远尾后用一致收敛，零附近用上述包络与极限无原子，远尾用归一化二项和的有界四阶矩。由此在 $L^1$ 中得到后两式。

对 $z\to0$，仅控制 $o(w)$ 的误差不够。令 $\pi_r(l)=\Pr(S_r=l)$，在支撑外取零。二项系数直接给出

$$
\pi_r(l)-\pi_r(l+2)=\frac{2(l+1)}{r+1}\pi_{r+1}(l+1).
$$

沿 $k$ 个格点差分相加，将价格函数的平移转移到概率质量上，得精确恒等式

$$
I_N=\frac1{r+1}\sum_{j=0}^{k-1}
E_S[S_{r+1}(P_N(\chi(S_{r+1}+k-1-2j))-m)] .
$$

此时 $h=a$。令 $Y=S_{r+1}/\sqrt{r+1}$，则 $I_N/(b w z)$ 为下列 $k$ 项的算术平均再乘 $\sqrt{r/(r+1)}$，

$$
E_S\!\left[Y R_N\!\left(Y\sqrt{1+1/r}+\frac{k-1-2j}{\sqrt r}\right)\right].
$$

所有平移的绝对值至多为 $z\to0$。用前述截断论证及 $E Y^4\le3$，对任意 $j$ 序列，上式均在 $L^1$ 中趋于 $E[Z\,\mathrm{sgn}(Z)]=\sqrt{2/\pi}$。故对 $j$ 一致成立，连同 $k=1$ 也得到第一式。证毕。

背景净量能使小任务的平均冲击在 $q/a\to0$ 时以 $b\sqrt{2/\pi}\,p_*(a)q/a$ 为首项，即使该市场自身的机械响应没有固定的正幂律。大任务端仍保留 (F2) 的缓变位移。该结论限于指定的独立方向、冻结计划、共同基准和可成交样本。它不识别真实市场的回补比例或日波动率。
