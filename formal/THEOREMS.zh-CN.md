# 定理与 Lean 声明对应表

[English](THEOREMS.md) · 简体中文

每行链接到论文的 LaTeX 标签和行号。“精确”限于列出的子命题，“有条件”需要额外输入，“特例”限于较窄的模型。完整的未覆盖范围见英文表。

## [I · 广义价格坐标](GPC/I.lean)

| 论文 | Lean 声明 | 证明范围 |
|---|---|---|
| Prop. 2.1 [thm:coordinates](../papers/I/paper.tex#L572) | `GPC.I.primitive` · `GPC.I.normalized` · `GPC.I.share_cash` | **精确**　假设价格域开且凸。两个积分具有规定的导数，在参考点为零且严格递增。归一化及导数唯一确定两个函数。 |
| Prop. 2.1 [eq:exact-increments](../papers/I/paper.tex#L581) | `GPC.I.increments` | **特例**　若可微的价格流与交易流满足给定速率关系，积分坐标与相应交易量的增量相同。 |
| Prop. 2.1 [eq:exact-increments](../papers/I/paper.tex#L581) | `GPC.I.step_error` · `GPC.I.bv_sweep` | **有条件**　权重一致连续、总变差有界且最大价格步长趋于零时，加权左端点和收敛到坐标差。连续时间交易规则如何转化为这些和需另行论证。 |
| Prop. 2.3 [prop:potential](../papers/I/paper.tex#L634) | `GPC.I.marginal` | **有条件**　假设股数坐标存在连续局部逆函数 P。其导数为 g(P)，复合现金势的导数为 P。 |

## [II · 交叉冲击下的临界恢复速率](GPC/II.lean)

| 论文 | Lean 声明 | 证明范围 |
|---|---|---|
| Thm. 3.1 [thm:A11](../papers/II/paper.tex#L418) | `GPC.II.minimax` · `GPC.II.remainder` · `GPC.II.credit` | **精确的二次计算**　在 3a−b=c 时，最大系数的最小值为 c/4。二维余项满足速率上界，高于阈值时首项计入成本非负。 |
| Thm. 3.1 [thm:A11](../papers/II/paper.tex#L418) | `GPC.II.local_infimum` | **仅有条件的序关系论证**　给定两条严格安全性蕴含，不必判定等号即可推出下确界。 |
| Thm. 4.4 [thm:A5](../papers/II/paper.tex#L796) | `GPC.II.radial_threshold` · `GPC.II.smooth_rate` | **有条件**　给定可达屏障与上确界，速率不等式等价于逐点角度条件。 |
| Thm. 4.4 [thm:A5](../papers/II/paper.tex#L796) | `GPC.II.circular_witness` · `GPC.II.repeated_loss` | **精确的子命题**　角度上严格宽松时，严格可行的速率允许负的径向现金成本。固定负成本回路可压过有限接入成本，反射库存相互抵消。 |

## [III · 统一价格拍卖中的容量区域](GPC/III.lean)

| 论文 | Lean 声明 | 证明范围 |
|---|---|---|
| Thm. 2.2 [thm:B2](../papers/III/paper.tex#L330) | `GPC.III.rival_gap` · `GPC.III.anchor` | **有条件**　在两条松弛不等式下比较对手速率。对导数可积的可微策略积分微分能量界。原文允许更一般的跳跃。 |
| Thm. 6.2 [thm:B10](../papers/III/paper.tex#L804) | `GPC.III.contact_order` · `GPC.III.capacity` | **有条件**　假设连续、单射、初值为零且内部取正。接触严格有序，且恰在半开容量区间上唯一。 |
| Thm. 9.1 [thm:quad](../papers/III/paper.tex#L1141) | `GPC.III.quadrature` | **精确局部恒等式**　在给定积分假设下，避开零点，对积分因子公式求导。 |
| Thm. 10.2 [thm:box](../papers/III/paper.tex#L1592) | `GPC.III.upper_face` · `GPC.III.projected_contacts` | **有条件**　链式估计给出上边界面的严格余量。相对面异号迫使投影不动点落入内部，所有残差因而为零。 |

## [IV · 趋于零的订单与不消失的强制抛售](GPC/IV.lean)

| 论文 | Lean 声明 | 证明范围 |
|---|---|---|
| Thm. 4.2 [thm:pulse](../papers/IV/paper.tex#L521) | `GPC.IV.pulse_limit` | **有条件**　对脉冲逐点连续、保证金严格恶化且采用首次恢复规则时，若零脉冲下保证金严格为正的集合存在实下确界，则相应结果收敛到该下确界。 |
| §4 [eq:quadratic](../papers/IV/paper.tex#L566) | `GPC.IV.quadratic` | **精确**　在线性订单簿中，成交收入和剩余抵押品化为文中的二次保证金函数。 |
| Cor. 4.4 [eq:finite](../papers/IV/paper.tex#L584) | `GPC.IV.finite_cure` · `GPC.IV.first_sale` | **特例**　杠杆大于二且脉冲为正时，可恢复合规当且仅当不超过给定界限。非空闭可行集上首次卖出量可取到。 |
| Cor. 4.4 [cor:linear](../papers/IV/paper.tex#L569) | `GPC.IV.jump` · `GPC.IV.forced_limit` · `GPC.IV.discontinuity` · `GPC.IV.no_cure` | **精确覆盖内部及上部区间**　两阈值之间，小正脉冲下可恢复合规，首次卖出量下确界收敛到明确的正极限。达到或超过上阈值时，任何正脉冲均无法恢复合规。 |

## [V · 市场冲击的稳定指数](GPC/V.lean)

| 论文 | Lean 声明 | 证明范围 |
|---|---|---|
| Prop. 4 [eq:exponent](../papers/V/paper.tex#L259) | `GPC.V.classification` · `GPC.V.regimes` | **代数核对**　判定给定指数何时等于二分之一，并计算三组参数。导出公式所需的概率假设另行处理。 |
| Prop. 4 [prop:general](../papers/V/paper.tex#L256) | `GPC.V.power_transfer` | **有条件**　从归一化深度与成本的幂次极限以及从正侧趋于零的逆函数，推出冲击指数之比和极限系数。 |
| Thm. S [eq:stable](../papers/V/paper.tex#L322) | `GPC.V.linear_depth` · `GPC.V.depth_limit` · `GPC.V.square_root` | **有条件**　若 H(p)/p 趋于 K，积分得到深度除以 p² 趋于 K/2。若 K 为正、边际成本渐近线性且存在局部逆，冲击除以 √q 趋于 b/√(K/2)。 |
| Thm. S [thm:stable](../papers/V/paper.tex#L316) | `GPC.V.stable_unique` · `GPC.V.exponent_order` · `GPC.V.stable_square` | **有条件**　正的有限系数唯一确定指数。平方根律的稠密性排除了所有其他局部稳定指数。 |
