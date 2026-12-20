# Lean correspondence for the five RC3 manuscripts

English · [简体中文](THEOREMS.zh-CN.md)

[Build and audit](README.md) · [Collection](../README.md)

Each row points to a LaTeX label in the frozen paper and names the declarations checked by Lean. **Exact** refers to the stated subclaim. **Conditional** identifies an input from the paper that this library does not derive. **Special case** narrows the model. No row certifies the rest of a paper.

## I · Coordinates and transaction accounting

[Lean source](GPC/I.lean)

| Paper | Lean declarations | Proven statement and scope |
|---|---|---|
| Prop. 2.1 [thm:coordinates](../papers/I/paper.tex#L572) | `GPC.I.primitive` · `GPC.I.normalized` · `GPC.I.share_cash` | **Exact** on an open convex price domain. The integrals of 1/g and price/g have the specified derivatives, vanish at the reference and increase strictly. Normalization and those derivatives determine the functions on the domain. |
| Prop. 2.1 [eq:exact-increments](../papers/I/paper.tex#L581) | `GPC.I.increments` | **Special case.** Differentiable price and trade flows with the specified rate relation have identical increments in the integrated coordinate. |
| Prop. 2.1 [eq:exact-increments](../papers/I/paper.tex#L581) | `GPC.I.step_error` · `GPC.I.bv_sweep` | **Conditional.** The weighted left sums converge to the coordinate difference for arbitrary meshes of bounded total variation and vanishing maximum price step, with uniform continuity of the weight. The translation from a continuous-time trading protocol to these sums is separate. |
| Prop. 2.3 [prop:potential](../papers/I/paper.tex#L634) | `GPC.I.marginal` | **Conditional** on a continuous local inverse P of the share coordinate. Its derivative is g(P), and the derivative of the composite cash potential is P. |

The global inverse construction, general Stieltjes path model, pricing PDE and strategic clearing are outside this proof set.

## IV · Forced sales

[Lean source](GPC/IV.lean)

| Paper | Lean declarations | Proven statement and scope |
|---|---|---|
| Thm. 4.2 [thm:pulse](../papers/IV/paper.tex#L521) | `GPC.IV.pulse_limit` | **Conditional.** Pointwise continuity in the pulse, strict margin deterioration and the first-cure rule imply convergence to the infimum of the strictly positive zero-pulse margins when that real greatest lower bound exists. |
| §4 [eq:quadratic](../papers/IV/paper.tex#L566) | `GPC.IV.quadratic` | **Exact.** Fill proceeds and residual collateral on a linear book reduce to the displayed quadratic margin. |
| Cor. 4.4 [eq:finite](../papers/IV/paper.tex#L584) | `GPC.IV.finite_cure` · `GPC.IV.first_sale` | **Special case.** For leverage above two and positive pulse, cure is possible exactly up to the stated bound. A nonempty closed feasible set has an attained first sale. |
| Cor. 4.4 [cor:linear](../papers/IV/paper.tex#L569) | `GPC.IV.jump` · `GPC.IV.forced_limit` · `GPC.IV.discontinuity` · `GPC.IV.no_cure` | **Exact interior and upper regimes.** Between thresholds, small positive pulses admit cures and the first-sale infimum converges to the explicit strictly positive interior limit. At or above the upper threshold no positive pulse can be cured. |

The discontinuity theorem constructs the first sale directly. The two vanishing regimes, continuous execution for arbitrary books and strategic bidding are outside this proof set.

## II · Recovery under cross-impact

[Lean source](GPC/II.lean)

| Paper | Lean declarations | Proven statement and scope |
|---|---|---|
| Thm. 3.1 [thm:A11](../papers/II/paper.tex#L418) | `GPC.II.minimax` · `GPC.II.remainder` · `GPC.II.credit` | **Exact quadratic calculation.** Under 3a−b=c the least maximum coefficient is c/4. The two-dimensional remainder satisfies the speed-cap bound and the leading credited cost is nonnegative above threshold. |
| Thm. 3.1 [thm:A11](../papers/II/paper.tex#L418) | `GPC.II.local_infimum` | **Conditional order argument only.** Given the two strict safety implications, the infimum follows without deciding equality. |
| Thm. 4.4 [thm:A5](../papers/II/paper.tex#L796) | `GPC.II.radial_threshold` · `GPC.II.smooth_rate` | **Conditional.** Given the reach barrier and supremum, the rate inequality is equivalent to the pointwise angular cost test at accessible radii. The smooth example attains its maximum at the specified length scale. |
| Thm. 4.4 [thm:A5](../papers/II/paper.tex#L796) | `GPC.II.circular_witness` · `GPC.II.repeated_loss` | **Exact subclaims.** Strict angular slack permits negative radial cash with a strictly feasible speed. A fixed negative cycle can dominate finite access costs and reflected inventory cancels. |

Reachability by ODE control, construction of actual closed paths, and higher-order local error estimates are not derived here.

## III · Auction capacities

[Lean source](GPC/III.lean)

| Paper | Lean declarations | Proven statement and scope |
|---|---|---|
| Thm. 2.2 [thm:B2](../papers/III/paper.tex#L330) | `GPC.III.rival_gap` · `GPC.III.anchor` | **Conditional.** Compare rival rates under the two slackness inequalities. Integrate the differential energy bound for differentiable profiles with integrable derivatives. The paper permits more general jumps. |
| Thm. 6.2 [thm:B10](../papers/III/paper.tex#L804) | `GPC.III.contact_order` · `GPC.III.capacity` | **Conditional.** Given continuity, injectivity, a zero starting value and positive interior values, contact is strictly ordered and unique exactly on the half-open capacity interval. |
| Thm. 9.1 [thm:quad](../papers/III/paper.tex#L1141) | `GPC.III.quadrature` | **Exact local identity.** Differentiate the integrating-factor formula away from zeros under the stated integral hypotheses. |
| Thm. 10.2 [thm:box](../papers/III/paper.tex#L1592) | `GPC.III.upper_face` · `GPC.III.projected_contacts` | **Conditional.** The chain estimates give a strict upper-face margin. Opposite face signs force a projected fixed point into the interior and imply all residuals vanish. |

The construction and continuation of profiles, the fixed-point existence step and full equilibrium uniqueness remain outside these reductions.

## V · Impact exponents

[Lean source](GPC/V.lean)

| Paper | Lean declarations | Proven statement and scope |
|---|---|---|
| Prop. 4 [eq:exponent](../papers/V/paper.tex#L259) | `GPC.V.classification` · `GPC.V.regimes` | **Algebraic check.** Characterize when the stated exponent equals one half and evaluate three parameter tuples. The probability assumptions leading to the formula are separate. |
| Prop. 4 [prop:general](../papers/V/paper.tex#L256) | `GPC.V.power_transfer` | **Conditional.** From normalized depth and cost power limits and an inverse tending to zero from above, deduce the impact exponent ratio and limiting coefficient. |
| Thm. S [eq:stable](../papers/V/paper.tex#L322) | `GPC.V.linear_depth` · `GPC.V.depth_limit` · `GPC.V.square_root` | **Conditional.** Integrating H(p)/p → K gives depth divided by p² tending to K/2. With K positive, asymptotically linear marginal cost and a local inverse, impact divided by √q tends to b/√(K/2). |
| Thm. S [thm:stable](../papers/V/paper.tex#L316) | `GPC.V.stable_unique` · `GPC.V.exponent_order` · `GPC.V.stable_square` | **Conditional.** A positive finite coefficient identifies the exponent. Density of square-root laws rules out every other locally stable exponent. |

No density, stationary distribution, stochastic convergence or empirical identification result is assumed to have been verified by this audit.
