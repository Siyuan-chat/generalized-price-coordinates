# Stable Exponents of Market Impact

## Response to the Pass 4 review · 17 December 2026

The [reviewed revision](https://github.com/Siyuan-chat/generalized-price-coordinates/tree/66be13c9af6d34315439bc859896aeffad86b34a/companions/GPC-V) matches the three fingerprints in the report. Page references below point to the revised [standalone edition](Stable_Exponents.pdf). The [series edition](GPC_V_Price_Impact.pdf) uses the same mathematics.

The central result remains Theorem 4.2. The revision identifies the perturbations under which the square root is stable, shows what changes when sellers anticipate a customer, and limits the inference available from three impact values. Proposition N.1 now specifies the conditional support of settlement risk. Appendix L separates an enclosure for the continuous constant from its grid approximation.

### 1. What counts as a power law

**Report p. 2 · Manuscript pp. 2–3, 25–26, 32, 57.** Equation (1.4) yields a logarithmic exponent. A power law requires a finite positive leading coefficient. The lattice example now bounds the distribution between adjacent plateaus, so the logarithmic limit exists despite failure of the coefficient limit. Local elasticity differentiates at fixed parameters before any joint limit. Table 1 separates the powers from the two joint expansions and gives both leading responses for each expansion.

With $w_\beta\sim B_0\beta$, along $\beta=q^{1/4}$ the path exponent is $3/4$ and the limiting local elasticity is one. At $q=q_\beta$ they are $1/2$ and $2/3$. A separate one-unit construction in Section 7.2 gives a signed mean of order $q^{3/4}$ as the background varies.

### 2. The selection result

**Report p. 3 · Manuscript pp. 1–16, 37–44.** The opening states the allocation question before introducing the two delivery limits. The introduction gives the topology and fixed inputs for Theorem 4.2. Section 2 defines the common weight function, distinguishes strategic preparation from competitive measurement, specifies the cumulative positions and fixes the zero-order bill at the reference price. The preparation quota now has its own symbol.

Theorem 3.1 separates the protected price limit from equal executed preparation volume. The latter comparison uses diverging observation dates in both markets. Appendix B gives a second-round counterexample with slack despite a binding stationary comparison. Section 4 places the exact versus spare restoration example beside stability and the reset-boundary qualification after (4.4). Appendix C exhibits the fourth-root response when the retention density is $2r$. The revised discussion states the density condition for a cube root and quantifies curvature by type almost surely.

### 3. Waiting and inventory costs

**Report pp. 4, 9–10 · Manuscript pp. 17–28, 46–52, 55–68.** The marginal cost of preparing inventory includes the effect of $bfy$ on a subsequent sale even with stock to spare. Theorem 5.1 names the mirrored implementation and bounded price band. Table 2 distinguishes the rank cutoff from the positive fill fraction. The slack coordination example in Appendix E uses fixed FIFO. The planner's reallocation lowers aggregate cost while some sellers lose.

The suggested consequence on page 19 follows in the relative uniform topology on continuous delivery limits satisfying (E.1). Adding a small constant preserves the band inequalities. A positive limit at zero makes small-task sellers wait. This gives a relatively open dense sufficient set for linear impact with pro rata allocation and an anticipated customer. Theorem 4.2 concerns different choices and perturbations.

The abstract, Table 1 and conclusion specify $F(l)\sim cl$, $c>0$, the frozen quote and the joint limit for Proposition 6.3. Page 25 gives a counterexample with $F(l)=l^2$, transition volume of order $\beta^3$ and a cube-root outer response. Section 6.1 separates the stationary law at a given multiplier from uniqueness of the clearing multiplier. The contract test requires a finite limit. Price increments use their respective first asks. Table 4 precedes Proposition 6.6, which specifies small fixed $Q$ and uses (G.2). The branch formula in (I.2) is restricted to $z<1$ with the left limit at one.

### 4. Submission, settlement and cash risk

**Report pp. 5, 9–10 · Manuscript pp. 29–32, 53–54, 69–73.** Theorem 7.1 retains the two timing experiments. The criterion for exogenous calls and its full proof move to Appendix O. The criterion concerns expected gains under the physical probability law. For stationary public schedules the proof first fixes the integrated potential and specifies a convention for values at jumps.

Proposition N.1 uses conditional marginal fairness and full joint support given the complete batch immediately before settlement. Conditional independence of fair signs suffices. The replacement kernel is a product law with strictly positive probabilities for all joint outcomes. Equivalence holds for the chosen policy over the finite horizon. Page 70 gives the weaker-reading counterexample. Two unconditionally independent signs, each conditionally fair, let a fixed coalition earn normalized gains $0,0,2,2$ if conditional joint support fails.

### 5. What the price data can distinguish

**Report pp. 6, 8, 11 · Manuscript pp. 3–4, 33–36, 54–55, 60.** Theorem 8.1 fixes the common power, origin and scales across sizes. The text explains the curvature change at one third and the inverse direction of the price inequality. The Gaussian quantity is a conditional average. The waiting curve is a population limit. Appendix K's finite-market criterion applies to its cash parameters, initialization and prescribed reports.

Positive curvature excludes the two-term supply profile at power one half. A fully restored FIFO market without background orders also produces positive curvature. Appendix H.1 gives a stronger construction. For any interior interval, suitable scaling and a suitable task law reproduce the Gaussian curve throughout that interval. Restored sellers' zero fills and repeated eligibility are potential additional observations. The Tokyo and US comparisons remain descriptive. No joint test on fresh order data is claimed.

### 6. Calibration, writing and verification

**Report pp. 7–11 · Manuscript pp. 1–4, 26–28, 36, 63–64, 73–75.** The moment recursion gives

$$
0.045369907160<A_0<0.045369907164,\qquad q_\beta/\beta^2\longrightarrow2A_0^2\simeq0.0041168570.
$$

The archived grid gives $0.04536$ at its printed precision. The continuous value rounds to $0.04537$. Grid sensitivity is reported separately. The related work distinguishes threshold rates, persistent order flow, one-sided supply, simulated metaorders and Gaussian averaging. The citation to GPC I follows the [16 December source](https://github.com/Siyuan-chat/generalized-price-coordinates/blob/66be13c9af6d34315439bc859896aeffad86b34a/review/Generalized_Price_Coordinates_figures_full.tex). Both bylines and their corresponding disclosures were retained.

Figure 3 now pairs price and elasticity. Figure 4 follows the change of quote at fixed supply. The guide on page 36 links the proofs and collects the different finite-market conditions. All previous theorem, equation and table numbers are preserved. The martingale criterion formerly in part (3) of Theorem 7.1 is in the first paragraph of Appendix O.

[check_pass5.py](check_pass5.py) extends the reviewer's standard-library checks with exact rational bounds for the quadratic-task example, early quota slack, a path-slope check and four numerical integrations of the interval construction. The maximum absolute volume discrepancy in those integrations was below $3\times10^{-8}$. Earlier scripts passed, all three numerical figures matched, and the 11-file replay and four market comparisons reproduced their reference logs byte for byte. Both 75-page editions built without LaTeX warnings. Each has 456 verified internal links and 70 bookmarks. Reproduction commands are in the [project instructions](README.md#build-and-reproduce).

### Reviewed outputs

| File | SHA-256 |
| --- | --- |
| [GPC_V_Price_Impact.tex](GPC_V_Price_Impact.tex) | 936408d87090bf2b208174fb581e7f62b7a8c880ac3ccc45199d2bcc9e20fe51 |
| [GPC_V_Price_Impact.pdf](GPC_V_Price_Impact.pdf) | 38dbc484371ff5c20813d26bcd93be1af98ab220791e77436810996eed6fdfc3 |
| [Stable_Exponents.pdf](Stable_Exponents.pdf) | fe09dc76303f3ac1d97f8b786454670f2fb1e966fda6215991c808f78396cca2 |
| [check_pass5.py](check_pass5.py) | ceca8c1be598af7bdfac8f1cb60d1e391b1bcf20a078d746cebdb462028f361b |
