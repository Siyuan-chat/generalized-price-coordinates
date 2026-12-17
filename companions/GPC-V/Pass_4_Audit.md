# Stable Exponents of Market Impact

## Pass 4 · Mathematical and editorial audit · 17 December 2026

This review starts from the [Pass 3 source](https://github.com/Siyuan-chat/generalized-price-coordinates/tree/6544b77b0bec8de00510a0163c73f1c3cfbea303/companions/GPC-V). Both editions contain the same mathematics. The main text ends on page 34 with links to the proofs. The comparison of transition curves is on pages 31–33 and its curvature proof begins on page 52.

**Verdict.** The current-obligation stability result and the exact separation theorem survive review. Their quantifiers matter. The former fixes the space of market primitives. The latter fixes the common exponent and compares two unshifted limiting families. The revised manuscript narrows the equilibrium selection, the interpretation of the small-discount expansion and the claims about trading gains. It adds a counterexample to an inference from order sizes alone.

## 1. Where the square root enters

For stock delivery and premium $bp$, the following are equivalent by inversion and monotone secant bounds on the integral of the shortage distribution.

$$
I(q)\sim K\sqrt q
\quad\Longleftrightarrow\quad D(p)\sim b^2p^2/K^2
\quad\Longleftrightarrow\quad H(p)\sim 2b^2p/K^2 .
$$

Postulating the last condition would assume the key conclusion. Lemma 2.1 obtains a positive density of small **payment tasks** under an overlap condition. Theorems 3.1 and 4.2 then have to establish the distribution of **shortages after trade**. In the weighted market the marginal sale test gives

$$
H(p)=\mathbb E\!\left[\mathbf 1_{\{Z\le p\}}F(p-Z+z_v(p))\right],
\qquad z_v(p)/p\longrightarrow b/a_v .
$$

The limit is uniform in type. A finite run of offers with spare capacity and small intervening tasks puts positive mass at the incoming state $Z=0$. Conditioning on that event gives the leading term in $H(p)$. The final state $X$ can have no atom at zero despite this incoming mass. Admitting additional sellers with zero tasks at target can change that conclusion.

The four strict conditions are $f_L(0)>0$, $C''(0)>0$, $\min_v C_{\rm fin,v}''(0)>0$ and $\Pr(T(0)<0)>0$. They give relative openness and density in the space specified in Section 4. Other perturbation classes can preserve other exponents. In particular, **persistent account rank** concerns repeated rationing at a fixed price. Price-time priority on a continuous exchange alone establishes neither persistent account rank nor a uniform fill guarantee.

| Location | Input that carries information about an order of vanishing | Interpretation |
| --- | --- | --- |
| Opening comparison and Proposition 4.1 | Delivery cap or local orders of primitives | The coordinate change transmits those assumptions to prices. |
| Theorems 3.1 and 4.2 | Access, payment regularity, cost curvature and restoration | The post-trade boundary follows from the allocation and the optimal sale. |
| Restricted cases in Section 4 and Propositions 6.5–6.6 | Restrictions on replenishment, type costs or a lower tail | The examples demonstrate possibilities within the restrictions. |
| Section 5 and Appendix F | At criticality the customer distribution has a specified lower tail | The fixed point gives $r=1+\alpha+\alpha/r$ and hence $1/\sqrt{2}$ for the impact power at $\alpha=1$. |
| Theorem 8.1 | A common known exponent and two exact functional families | The theorem distinguishes the shapes conditional on this information. |

## 2. Equilibrium, timing and the two limits

**Selection in Section 5.** Theorem 5.1 uses the mirrored implementation of the one-sided quota. Appendix E gives a different two-sided equilibrium. Let only the first fraction $s<d/\kappa$ of ranks on each side report targets at the associated price curve. They exhaust the opposing orders, leaving all later ranks unable to trade. Volume lies strictly between zero and the quota. Requiring positive trade would leave this outcome admissible.

**Future obligations.** Theorem 6.2 gives a boundary test for the replenishment contract. Under weak perturbations of the specified contract laws both linear and square-root examples are dense. For proportional retention with occasional full resets, a fixed positive continuation weight gives linear impact at zero. Proposition 6.3 instead takes the joint limit and controls

$$
D_\beta(p)=w_\beta p+K_0p^2/2+o(\beta p+p^2),
\qquad q_\beta\sim4w_\beta^2/K_0\asymp\beta^2.
$$

The two contributions are comparable at $p$ of order $\beta$. The inverse has a square-root regime when $q\to0$ and $q/q_\beta\to\infty$.

**A sharpness check on the remainder.** Take $a=b=1$, $d=0.9$ and independent retention $R$ equally likely to be zero or one. Start with a uniform task density. For each $h=2^{-n}$, $n\ge3$, set it to zero on $[h,h+h^2)$ and to two on $[h+h^2,h+2h^2)$. These disjoint changes preserve mass and give $F(l)=l+O(l^2)$. The full-access optimum sells at most $L/2$, so the quota is slack. The uniform contraction for the marginal value gives continuity of $\tau_\beta=g_\beta(0)$ near zero. Since $\tau_\beta\sim A_0\beta$, choose a sequence with $\tau_\beta=h$. At $p=h^2/4$, Lemma I.1 gives $p+g_\beta(p)\le h+2p$. From zero, a sale ending in $(0,p]$ would require a task in the empty interval. Without a reset a previously positive shortage can only increase. Stationarity thus bounds the probability of $(0,p]$ by half itself. Consequently $D_\beta(p)=w_\beta p$ along this sequence. This rules out a separate quadratic equivalent for the residual at every scale. The joint expansion remains valid because the omitted quadratic term is smaller than the leading linear contribution here.

**Trading gains.** In the serial experiment of Theorem 7.1 the displayed strategy uses fractional lots. After two buys the whole-lot per-share expectation is $[P(\epsilon)-P(3\epsilon)]/2<0$. Even a profitable fractional strategy can lose on a branch. The sealed experiment fixes submissions before the shocks. Its exogenous repeated-call criterion tests expected gains via a physical-measure martingale between the conditional mean quotes, under the stated position assumptions. Appendix N includes the transfers of a fixed coalition. A law constructed separately for a policy does not furnish one pricing law for every counterfactual action. Appendix O gives the finite-tree tests for expected gain and pathwise arbitrage separately.

## 3. Identification and finite markets

In Theorem 8.1 plot $q/y$ against $t=y^{1/\delta-1}$. Two-term supply gives a line. For Gaussian averaging Appendix H.1 derives the curvature sign from $H_\delta(z)$. At $\delta=1/3$ the quadratic term disappears and the next term is $8z^4/45$. The sign at a possible zero controls the rest of the curve. Thus any three distinct positive sizes suffice for $1/3\le\delta<1$. Below one third every prescribed triple admits a match, and four distinct sizes suffice. Nearly linear curves in the two families can approach one another arbitrarily closely on bounded ranges. These counts give no uniform tolerance to noise.

For the protected finite-book Gaussian limit at fixed positive $q_i/\sigma$, Theorem 7.2 requires $N^2\sigma\to\infty$. In Section 8.2 take $r=N^2$, $k_i=iN$ and $\chi=N^{-4}$. Then $q_i/\sigma=i$ while $\sigma=N^{-3}$. The first ask is of order $1/N$ and enters with a positive limiting weight. After division by $\sqrt{\sigma}$ the response diverges in probability. Even a well-spaced triple can miss the transition completely.

## 4. Literature and verification

[Tóth et al.](https://doi.org/10.1103/PhysRevX.1.021006) derive a V-shaped mean latent book and [Muhle-Karbe et al.](https://arxiv.org/abs/2601.23172v2) link impact to persistence. [Donier and Bouchaud, Eq. (29)](https://arxiv.org/abs/1506.03758v1) study mixed depth with a demand term. [Bucci et al., Eq. (25)](https://arxiv.org/abs/1804.09565v2) already compute Gaussian averaging of signed square-root impact. The contribution assessed here is the equilibrium mechanism, its finite-market conditions and the sharp comparison of two limiting profiles. The targeted review establishes no global priority. Section 8.4 compares published summaries with a joint duration restriction. Estimation on a common sample remains open.

Both 72-page editions built from clean directories. All 158 earlier labels retain their numbers. Each PDF has 420 resolved internal links and 70 bookmarks. [check_pass4.py](check_pass4.py) verifies the two curvature identities, the endpoint expansion, selected boundary cases and all eight rows of Table 5 against archived results. The earlier checks and the three regenerated numerical figures passed. The 11-file replay and four joint-market comparisons reproduced their reference logs byte for byte. These are analytical and computational checks, without a formal proof assistant or new order data.

### SHA-256 of the reviewed files

| File | Digest |
| --- | --- |
| [GPC_V_Price_Impact.tex](GPC_V_Price_Impact.tex) | e8790c71de832d10fac3a2d87e24b76cb5e60c2e384223bc5e1c2ca825241b74 |
| [GPC_V_Price_Impact.pdf](GPC_V_Price_Impact.pdf) | 6bed255b5f2df58da361b9c6c2a7421f0d3216cd7ed22ed2b3942d82f8962131 |
| [Stable_Exponents.pdf](Stable_Exponents.pdf) | e779e852b5cdf617396df3bc13c8df1b5fc31f256747604dee2a7ab457a85618 |
