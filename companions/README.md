# Generalized Price Coordinates II–V

Private research manuscripts. The four papers use the coordinates of [GPC I](../review/Generalized_Price_Coordinates.pdf) ([LaTeX](../review/Generalized_Price_Coordinates_figures_full.tex)). The [series writing guide](../review/GPC_WRITING.md) follows each economic question through the change of coordinates and back. Theorem numbers are internal to each paper.

| Paper | Files | Starting point |
| --- | --- | --- |
| II · Cross-Impact and the Cost of Round Trips | [PDF](GPC-II/GPC_II_Cross_Impact.pdf) · [LaTeX](GPC-II/GPC_II_Cross_Impact.tex) | Introduction for the main results, Section 2 for the local threshold, Section 3 for the domain test and Sections 4–5 for hidden states and memory |
| III · Equilibrium with Entry and Capacity Constraints | [PDF](GPC-III/GPC_III_Equilibrium.pdf) · [LaTeX](GPC-III/GPC_III_Equilibrium.tex) | Introduction for the main contributions, Section 1 for notation, Sections 8–9 for small supply and the sharp count, Table 3 for feasibility, Section 11 for the capacity boundary and the appendix for a later block |
| IV · Forced Sales under Continuous Execution | [PDF](GPC-IV/GPC_IV_Forced_Sales.pdf) · [LaTeX](GPC-IV/GPC_IV_Forced_Sales.tex) | Introduction for the main results and resource coordinates, Section 3 for recovery, Section 4 for the division of proceeds and Section 5 for equilibrium bids |
| V · Stable Exponents of Market Impact | [PDF](GPC-V/GPC_V_Price_Impact.pdf) · [LaTeX](GPC-V/GPC_V_Price_Impact.tex) · [Research archive](GPC-V/README.md) | Table 1 for the regimes, Sections 3–4 for access and stability, Sections 5–6 for anticipation and delivery, Sections 7–8 for round trips and the three-size test |

## Results and assumptions

### II · Closing an inventory

The initial price is the recovery center. A closed price path can leave inventory to unwind. At a fixed center and without a common rate cap, Theorem 1 tests the scalar relative execution-cost form after the inventory correction. Row-wise closedness of the share forms alone does not decide this test.

For two assets with identity response at the center, a Euclidean trading-rate bound $V$ and linear recovery, write $k$ for the density of the exterior derivative of the relative cost form. The local infimum of safe recovery rates is $V \|\nabla k(0)\|/4$ on each prescribed positive horizon. In the leading quadratic cost field, removing the radial primitive alone leaves a worst-direction coefficient of $1/3$. Optimizing the cubic potential lowers it to $1/4$. A closed inventory circle realizes this value. Equality requires a separate analysis.

In the symmetric family of Proposition 4, the unperturbed response is safe at equality. Two reflected circles traversed at constant angular speed yield negative cost there when

$$
\eta > \lambda^2 \left(\frac{5}{3}+\frac{2\pi^2}{9}\right).
$$

Varying the time spent in each direction changes the conclusion. The two inventory increments cancel exactly. At $\rho=\lambda V$ the adjusted cost is $-24\pi\lambda\eta\epsilon^5+O_\eta(\epsilon^6)$, which is negative at sufficiently small scale for every fixed $\eta>0$ under the hypotheses of Proposition 4. The local valuation in Proposition 5a is a supremum that need not be attained.

Sections 3–5 distinguish a fixed price domain, a latent state and a specified class of nonlinear readouts of memory mixtures. Their horizons and hypotheses differ.

### III · Equilibrium with any finite number of buyers

A strong profile must be optimal at every realized supply on the completed demand graph. The price band and the total quantity $q_b$ at the bottom are fixed. Theorem 2 gives uniqueness conditional on feasibility. Theorem 6 gives a continuation test at fixed capacities for profiles continuous after the opening. At a later entry price the only incumbent still below capacity can sometimes buy a block alone. If $K_1,K_2\ge q_b$, both first buyers remain interior and Proposition 4 rules out all later blocks. Theorem 12 specifies the clearing, rationing and unilateral deviations for the ex post interpretation.

Use the price gap $y=P-S$ in $[0,Y]$ and distinct reservation gaps $d_i=P-F_i$ with $d_1=-\delta<0=d_2<d_3<\dots<d_N<Y<P$. Sections 8 and 9 distinguish two questions.

#### Small supply with fixed positive capacities

Theorems 14 and 15 give one scalar integral per interval in the small-supply limit. Buyer 1 has the smallest limiting slope. From the fourth entry on, the minimum of the relative slope $D_0/p_1-1$ decreases strictly as the leading valuation gap $\delta$ widens. Strict signs decide feasibility at sufficiently small positive supply. Corollary 16 treats the local boundary at a finite transition. Figure 1 gives an example where the limiting slope is positive at every entry and at the terminal price but negative inside the final interval.

Two and three buyers always admit a unique strong profile for sufficiently small positive supply under the hypotheses of Theorem 8. Theorems 9 and 11 give a four-buyer obstruction and feasible markets with arbitrarily many buyers. Under an immediate fourth-entry obstruction, Theorem 10 gives the full range $0<K_3\le K_{\max}(q_b)$ when the other caps are slack. Proposition 13 verifies a specific market for every $0<q_b\le0.001$. At the middle anchor in Table 1 the earlier cap is about 0.47% below the upper endpoint.

#### Capacity design at a given supply

Keep buyer 1 unconstrained and let the caps be chosen for the target $q=q_b$. They remain fixed in the auction. For every finite $N\ge4$ the worst-case minimum number of binding buyers is **$N-3$** at sufficiently small supply. The smallness range may depend on the market. Theorem 19 constructs a solution with buyers 1, 2 and $N$ unconstrained and

$$
 0<\frac{K_j}{q}\le
 \frac{\delta(d_{j+1}-d_j)}{2(\delta+Y)(\delta+2Y)}
 \qquad (3\le j<N).
$$

Theorem 20 bounds the number of surviving interior buyers at an entry. Corollary 21 combines the bounds. Some markets need no contacts. A count alone cannot guarantee feasibility.

When $2d_j/\delta+3d_{j-1}/d_j<1$ for all $j=4,\ldots,N$, keep $K_1,K_2,K_N>q$. Theorem 22 describes the entire feasible region of middle capacity shares at sufficiently small supply. Its coordinates are the first contact prices, including contact exactly at the next entry. Corollary 23 shows why reducing a later capacity can destroy equilibrium at the same supply. Proposition 24 gives a finite range for the contact map and additional entry conditions for completeness. In Figure 2, the two simultaneous contacts determine an exact point. Holding its third capacity fixed, even a 1% cut in the fourth makes the five-buyer profile infeasible at every opening. The displayed decimals are rounded.

Proposition 25 gives a separate finite sufficient condition. Table 2 uses heterogeneous nonlinear marginal losses, a common supply of 0.006 and up to 32 buyers. The column with one cap removed keeps the opening fixed. Theorem 20 excludes that market at the original supply for **all** openings.

#### Direct tests for fixed capacities

Section 10 drops the restrictions on successive valuation gaps. The buyers have distinct reservation prices, fixed positive quantity limits and marginal values $F_i-A_i(y,x)$ as in Section 2.2. Take $A_i(y,x)\le Lx$ through the smaller of $K_i$ and $q$, put $e=Lq$, and use $q=q_b$. Table 3 lists the available tests.

**A sufficient condition with no integration.** For $N\ge4$, put $\Sigma=\sum_{i=3}^{N-1} K_i$. Suppose

$$
 e\le \frac{\delta}{2+20(Y/d_3)^{3/2}}, \qquad
 C=1+\frac{e}{\delta-2e}.
$$

Take any $K_N>0$ and require

$$
 K_1\ge(q-\Sigma)\frac{2(\delta+Y)}{2\delta+3Y},\qquad
 K_2\ge(q-\Sigma)\frac{CY}{\delta+(1+C)Y}.
$$

Corollary 28 guarantees a unique strong profile if

$$
 0<\frac{K_j}{q}\le\frac{2(d_{j+1}-d_j)}{4\delta+11Y}
 \quad(3\le j<N).
$$

Theorem 27 gives a larger region using the remaining supply at each entry. Neither condition needs the opening or contact prices. A violation alone does not rule out equilibrium.

**A two-sided comparison.** With $K_1,K_2>q$, Theorem 29 uses the same linear expressions $K_j+\beta_j\sum_{i=3}^{j-1}K_i$ for both bounds. Equation (31) gives the weights. The lower test uses the supply restriction above. The upper test applies to profiles in which each middle buyer fills by the next entry. Theorem 20 can force that order. Where both tests apply, their dimensionless thresholds converge to one as $(Y+e)/\delta$ tends to zero.

**An exact interval.** Under the assumptions of Theorem 30, hold the earlier limits fixed and vary $K_{N-1}$. For ordered contacts the feasible set is empty or an interval, possibly a single point. The lower endpoint can be positive. The endpoints are determined by the contact equations. In the five-buyer example with $K_3/q=0.001$, the feasible range of $K_4/q$ is $(0,\theta]$. Rational bounds give $0.0192434<\theta<0.0203520$. The estimate $\theta\approx0.01974524$ is numerical. Figure 3 shows four sections of the same region.

**Inversion for profiles continuous after the opening.** Lemmas 31 and 32 recover the aggregate from a maximum over sorted sums and define a candidate for every opening. Theorem 33 uses one monotone inversion at the target supply, followed by an integral test and a surplus check on the whole band. It allows any fixed caps, including a binding first limit, under its stated supply bound. Theorem 34 covers arbitrary supply by a limit over denominator floors and tests on increasing subintervals. A singular endpoint can require infinitely many checks. Both tests allow overlapping entries. Passing gives the unique strong profile at the target supply. Failure excludes only profiles continuous after the opening unless later blocks can be ruled out independently.

**Why continuity matters.** The appendix holds the opening and all four capacities fixed. At the fourth entry the sole remaining incumbent can add 0, 0.0005 or 0.001 shares at that price. The respective terminal totals are approximately 0.01002820, 0.01086336 and 0.01169871. Each terminal total determines a unique profile by Theorem 2. The opening alone does not.

#### The boundary in the space of middle capacities

Section 11 holds $K_1,K_2,K_N>q$ and varies $K=(K_3,\ldots,K_{N-1})$. Use the smooth primitives of Section 2.2 with $A_i(y,x)\le Lx$ through $q$ and the supply bound in equation (26), equivalent to $Lq\le\delta/[2+20(Y/d_3)^{3/2}]$. An ordered profile fills each middle buyer by the next entry $b_j=d_{j+1}$. Theorem 20 can force this ordering, for example when equation (18) holds at every entry from the fourth onwards. In that case the ordered set is the full feasible set for these limits.

**From fills to prices.** In the provisional construction freeze each middle buyer at the earlier of its first cap contact and $b_j$, even if it falls short. Adjust the opening to hit $Q(Y)=q$. The quantity of opponents in equation (G1) has an integral that can continue even after a fill. Define

$$
\omega_j(b_j)=Q(d_j)+\int_{d_j}^{b_j}\frac{x_j(y)}{y-d_j-A_j(y,x_j(y))}\,dy,\qquad
\mathcal H(K)=\max_{3\le j<N}\frac{K_j-Q(b_j)+\omega_j(b_j)}{q}.
$$

| Value in Theorem 35 | Meaning in the positive orthant |
| --- | --- |
| $\mathcal H<0$ | Interior. Every middle limit is reached strictly early. |
| $\mathcal H=0$ | Boundary. The maximizing indices give all simultaneous contact and entry pairs. |
| $\mathcal H>0$ | Exterior of the ordered region. At least one limit is missed. |

**Back to capacities.** In Theorem 36 the derivative from contact prices to capacities is lower triangular at a fixed opening. Fixing supply adds a rank-one term. Rows of the inverse give outward normals. Faces are locally $C^1$ and real analytic under analytic losses. The global sign test requires one opening match and price integration. It is an implicit description.

If $\partial_x A_i\le L$ for buyers 1 and 2 through $q$, Theorem 37 uses forward variations at successive contacts to prove that fixing all but one middle capacity in the ordered region leaves an interval, possibly a singleton, or the empty set. It uses the same supply restriction at every band width. At the six-buyer point in Table 5, buyer 4 fills exactly at the fifth entry. Increasing $K_3$ by 0.1% or decreasing $K_5$ by 0.1% separately destroys feasibility. At that point the entry count forces the order.

**Overlapping entries.** A missed contact may be feasible when the order is optional. Proposition 38 gives a different local test using the minimum depth margin along a regular sequence of events. Theorems 33 and 34 remain the general feasibility tests. A global description of singular boundary points under overlap is open.

### IV · Forced sales under continuous execution

A seller who fills two shares along a linearly declining bid from ten to eight receives eighteen. Marking both at the last bid would credit sixteen. For a price loss $y$ from the initial bid $p$, the book absorbs $Q(y)=-\Psi(p-y)$ shares and pays $-\Phi(p-y)$ in total. Theorem 1 integrates the compulsory sales $R$ and reduces regular continuous execution to strict increase of $H=Q-R$.

When a lender allows a temporary breach, the outside quantity $h$ can depart from $H$. For one account initially at its limit, Lemma 3 gives the margin balance

$$
 M(y)=(p-y)[H(y)-h(y)]+L\int_0^y [H(v)-h(v)]\,dv.
$$

On a linear book $\pi(q)=p-\gamma q$ with leverage limit $L>2$, let $\rho=\gamma\Theta/p$ for initial inventory $\Theta$. A small outside order executes first, followed by liquidation until the first return to compliance. As the outside order vanishes, the required sale tends to zero for $\rho\le 1/(L-1)$, with square-root scaling at equality. It has a positive limit for $1/(L-1)<\rho<2/L$. At and above $2/L$ even full liquidation fails to restore compliance after a positive pulse. Corollary 5 assumes that the book remains positive throughout the experiment.

For several accounts with prescribed sales, Theorem 7 tests the division of proceeds by ordering positive sales according to required receipts per share and checking cumulative deficits. Accounts selling zero shares contribute their positive deficits separately. The minimum-injection equality is Edmonds’ submodular min–max theorem applied to the proceeds available to each group, less its required receipts. Positive weights in the quadratic allocation problem can change individual deficits. The accounts left short form the intersection of all maximizing groups.

In Section 5, buyers post bids before the outside order is known. On the regular equilibrium branch with anticipated continuous enforcement and increasing net residual demand for each buyer, Corollary 9 bounds total volume by $N$ times the outside increment. Remark 2 gives the corresponding bound on compulsory sales,

$$
 \Delta R=(N-1)\Delta H-\sum_{j=1}^N\Delta H_{-j}\le (N-1)\Delta H.
$$

Proposition 10 shows sharpness. In the stress test of Section 5.4 a newly constrained seller arrives after buyers commit their bids. The four-share limiting sale there occurs under a different timing and enforcement rule.

### V · Stable exponents of market impact

In the Pass 7 manuscript, the exponent is the ratio of the order of marginal cost to the order of available volume at a common inventory threshold. Table 1 maps the results. Figure 4 distinguishes changes in allocation, delivery or order scale from a change in the cost of supplying the same shares. Theorem 3.1 compares protected access with persistent account ranks at a fixed price. Theorems 4.2 and 4.3 distinguish stability under changes in market primitives from the population needed to see the resulting power.

Theorem 5.1 treats an anticipated customer. Table 3 shows how two delivery limits with the same tangent can have different exponents. Theorem 6.2 tests a replenishment contract under future inventory costs. Proposition 6.3 locates the transition at order $\beta^2$ for a linear lower tail of funding needs, frozen commitments and proportional retention with resets and carryover. Proposition 6.5 changes the charge on the same stationary inventories. Table 4 separates that comparison from recurring orders.

Theorem 7.1 compares the expected gain from intervening between trades with the cost of a sealed submission. Theorem 7.2 gives the finite-market resolution condition for a signed average. Theorem 8.1 and Figure 6 compare two limiting explanations of the same linear-to-square-root transition. Two sizes can agree exactly, but the third separates them when the common exponent is known to be one half. Equation (8.6) links the participation threshold to two duration exponents. Section 8.4 compares this restriction with published results.

The [Pass 6 closeout](GPC-V/Pass_6_Closeout.md) distinguishes the stationary formula from the finite coefficient in the weighted system. In Proposition 6.3 the two regimes require $q/q_\beta\to0$ or $q/q_\beta\to\infty$ as $q,\beta\downarrow0$. Appendix M.1 constructs fully restored FIFO markets that reproduce suitably scaled Gaussian profiles on intervals strictly inside $(0,\kappa)$ and proves the obstruction near zero for positive small-task density and $0<w<1$.

The [standalone review copy](GPC-V/Stable_Exponents.pdf) and [journal build](GPC-V/README.md#build-and-reproduce) use the same mathematical source. The [Pass 7 checks](GPC-V/Pass_7_Checks.md) include the new appendix numbering. [Tests for Price Impact on a Finite Grid](GPC-V/note/GPC_V_Grid_Tests.pdf) treats auctions and integer swaps separately.

## Reproduce the checks

For V, follow the [reproduction instructions](GPC-V/README.md#build-and-reproduce) for the numerical tables and the embedded figures. The commands below cover II–IV.

From the repository root, use Python 3.12 with the [recorded dependencies](verification/requirements.txt). The reference run used Python 3.12.16. Run with assertions enabled. The check for IV also runs with the Python 3.10 standard library or later. No external data are needed.

```sh
python3 -m venv .venv-gpc
. .venv-gpc/bin/activate
python3 -m pip install -r companions/verification/requirements.txt
python3 companions/verification/check_cross_impact.py > /tmp/gpc-ii.json
python3 companions/verification/check_equilibrium.py > /tmp/gpc-iii.json
python3 companions/verification/check_many_buyers.py > /tmp/gpc-iii-many.json
python3 companions/verification/check_capacity.py > /tmp/gpc-iii-capacity.json
python3 companions/verification/check_boundary.py > /tmp/gpc-iii-boundary.json
python3 companions/verification/check_entry_blocks.py > /tmp/gpc-iii-blocks.json
python3 companions/verification/check_many_buyers.py --figure > /tmp/gpc-iii-figure1.txt
python3 companions/verification/check_many_buyers.py --region > /tmp/gpc-iii-figure2.txt
python3 companions/verification/gpc_execution_checks.py --ledger /tmp/gpc-iv-fills.csv
```

The scripts for II and III print JSON by default. The two optional flags for III recreate data tables embedded in the LaTeX source. The script for IV prints a summary and writes the requested ledger as CSV. The committed outputs below are reference runs. Last digits and counts at floating-point boundaries may depend on the platform.

| Check | Interpretation |
| --- | --- |
| [II · code](verification/check_cross_impact.py) · [reference output](verification/cross_impact.json) | SymPy checks the radial and optimized cubic decompositions and both endpoint integrals. Direct integration of prices and cash at two step sizes checks the signs for four scales. For equal angular durations at the critical rate with unit speed and unit intensity, the scaled costs at the smallest scale are 290.22984 and −86.76520 for perturbations 0 and 5. |
| II · memory | Two noncommuting matrices drive the mode response. Direct quote integration at two quadrature orders tests 8, 32 and 128 revolutions. The code also checks terminal inventory. The three scaled costs at 128 revolutions are −0.64633, 0.00194 and 0.65021. |
| [III · code](verification/check_equilibrium.py) · [reference output](verification/equilibrium.json) | Exact fractions check the exclusion bound and the scalar barriers after tightening. A numerical sweep tests 44 three-buyer parameter choices. Two integration resolutions check the cap contact and entry slopes in one tighter market at three openings. |
| III · deviations | The comparison uses the same opening in both markets. The loose column describes an inadmissible formal continuation. At the center opening the first normalized slope changes from −0.117249 to +0.086421. The feasible residual grid contains 2,544,838 tests across the three tighter profiles. The largest sampled payoff gain is below the tolerance of 1e−14. |
| [III · N buyers](verification/check_many_buyers.py) · [reference output](verification/many_buyers.json) | Scalar quadrature and the limiting allocation equations agree within $2\times10^{-12}$ on the tested points for 3, 4, 6, 10, 19 and 32 buyers. Rational intervals certify the interior failure in Section 8.4. The estimated critical gap uses ordinary numerical minimization. |
| III · capacity shares | At fixed supply the checks invert contact paths for the four-buyer endpoint and the two boundaries in Figure 2. Additional runs locate capacity hits in nonlinear markets with 4, 5, 8, 16 and 32 buyers. The last run has 29 contacts. |
| [III · capacity tests](verification/check_capacity.py) · [reference output](verification/capacity.json) | The script compares sorted sums with all subsets in 140 rational cases, checks both analytical bounds, and evaluates the four sections of Figure 3. Eight auxiliary paths at two step limits are compared with the original allocation equations at the recovered openings and contacts. Other checks exercise a plateau and a binding denominator floor. |
| [III · capacity boundary](verification/check_boundary.py) · [reference output](verification/boundary.json) | SymPy checks the backward weights and the ratio equation. Eight markets with 4, 5, 6 and 8 buyers test 70 principal minors, a triple tie and both sides of one face. The largest column error relative to the column maximum was below $10^{-8}$ against finite differences from the original allocation solver. Two cases use $Y/\delta=1$ and $4.5$. |
| [III · blocks at entry](verification/check_entry_blocks.py) | Exact rational bounds check the contraction and the cap inequalities in the appendix. The script compares the integral iteration on two grids with direct integration in shares for three sizes of the last block. |
| [IV · code](verification/gpc_execution_checks.py) · [reference ledger](verification/fills.csv) | The script compares the prefix test to exhaustive enumeration in 240 cases and tests the bidding equations at 200 points on each of two branches. The ledger records continuous sales, an eight-interval approximation and recovery after a breach. |

For the direct bounds in III, `region(d, Y, q, loss=L)` returns Theorem 27's coefficients multiplying remaining supply. For the two-sided comparison, `score(d, Y, q, k, loss=L)` takes the full list of shares `k = K/q` with the first two above one. Check the supply and forced-contact flags before interpreting the returned thresholds. The numerical path examples use linear losses and isolated terminal crossings. They do not implement a finite decision procedure for Theorem 34.

The boundary examples use $A_i=x$ and $P=10$. The reported capacities are shares of $q$ and contact coordinates are fractions of the respective entry intervals. The signed residuals are computed from cap events separately from the prescribed contact paths.

The scripts check the stated examples, asymptotic constants and finite comparisons. The proofs of the threshold and the optimality conditions cover the full classes of admissible strategies.

## Build the papers

Each source contains its bibliography and any figure code. Use a clean build directory so a previous generated bibliography cannot override the embedded entries. The TeX installation needs pdfLaTeX, BibTeX, Latin Modern, microtype, the AMS packages, booktabs, TikZ and PGFPlots 1.18 or newer.

```sh
set -eu
out=$(mktemp -d)
for src in companions/GPC-II/*.tex companions/GPC-III/*.tex companions/GPC-IV/*.tex companions/GPC-V/GPC_V_Price_Impact.tex
do
    stem=$(basename "$src" .tex)
    cp "$src" "$out/"
    (
        cd "$out"
        pdflatex -halt-on-error "$stem.tex"
        bibtex "$stem"
        pdflatex -halt-on-error "$stem.tex"
        pdflatex -halt-on-error "$stem.tex"
    )
done
printf 'Built all four PDFs in %s\n' "$out"
```

## Historical editorial checks for II v0.6, III v0.8 and IV v0.1

The earlier PDFs had 14, 46 and 16 pages, respectively. The revisions preserve the numbering and mathematical content of the 50 formal results in II and III and the 13 in IV. In II, $u_{\max}$ denotes the fastest feasible price speed and $m_1$ denotes the first moment of the decay measure. In III, Section 10.9 displays the identity $\operatorname{arsinh}(2)=\operatorname{artanh}(2/\sqrt{5})$ beside the series for $v$. Rational bounds using the first 90 terms and the positive tail give $0.32280670<v<0.32280671$.

The TeX sources and rendered pages have been checked for question headings, unresolved references and missing glyphs. The five verification scripts for II and III reproduced the reference JSON files byte for byte. For IV, all 50 rows of the ledger passed the share, cash, equity and margin checks. All three PDFs have embedded fonts. The page checks include $G_\eta$ in Proposition 4 of II (p. 6) and $\det J$ in equation (49) of III (p. 41).

In that edition all three bibliographies cited GPC I as [7] at revision `ae2ca83`. The citations in II refer to Sections 1 and 5. Those in III refer to Sections 1 and 4 and Appendix A. IV uses Sections 1 and 3.1 for the price coordinates and trading-flow invariants.

## Review before a joint release

1. **Cross-impact.** Compare the fixed cap and compensation arguments with [Lee, Theorems 8.1–8.2 and Remark 8.3](https://arxiv.org/abs/2609.02447) and the trade-space criterion of [Bilarev, Theorem 5.1.4](https://doi.org/10.18452/19592). Reconcile the nonlinear state and admissible strategies with the full revised text of [Hey, Mastromatteo and Muhle-Karbe](https://doi.org/10.2139/ssrn.5046242). The comparison to that revision remains incomplete.
2. **Equilibrium.** Match the boundary and deviation rules against [Anderson and Hu, Lemma 3, Theorem 7 and p. 21 of the working paper](https://www.ceem.unsw.edu.au/sites/default/files/migration_files/ceem/publication-documents/asymmetric_sfe31.pdf) and [Ruddell, Philpott and Downward, Theorem 4](https://www.epoc.org.nz/papers/RuddellPhilpottDownwardOR.pdf). Compare the interior obstruction with [Baldick and Hogan, Sections 6.3–6.5](https://www.pserc.cornell.edu/empire/pwp089.pdf). The buyer-to-seller transformation alone cannot identify the two auctions. Expected-payoff equilibrium, variable terminal prices and moving budget limits require separate analysis.
3. **Proof review.** Seek independent scrutiny of the fifth-order expansion and the fixed-horizon memory limit in II, and of singular entry, graph completion, the capacity bounds, the auxiliary comparison, the limiting inversion, the forward variations at coincident events and the local overlap argument in III. For IV, review the first return after a breach and the admissible deviations under anticipated liquidation. Resolve priority before describing the results as new.
4. **Citation of GPC I.** When GPC I receives a public identifier, replace the working-paper entries in all four sources with the verified preprint number or DOI. Check Sections 1, 3.1, 4 and 5 and Appendix A against that edition and rebuild all four PDFs.
