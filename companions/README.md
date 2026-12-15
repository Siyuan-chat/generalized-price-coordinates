# Generalized Price Coordinates II and III

Private research drafts of 15 December 2026. Paper II is at version 0.3 and paper III is at version 0.5. Both papers use the typesetting and notation of the [GPC review manuscript](https://github.com/Siyuan-chat/generalized-price-coordinates/blob/1320696208c9982c335462433e671ca75468dbf7/review/Generalized_Price_Coordinates_figures_full.tex). Their theorem numbers are internal to each paper. The main manuscript is unchanged.

| Paper | Files | Starting point |
| --- | --- | --- |
| II · Cross-Impact and the Cost of Round Trips | [PDF](GPC-II/GPC_II_Cross_Impact.pdf) · [LaTeX](GPC-II/GPC_II_Cross_Impact.tex) | Theorem 1 for the cost form, Theorem 3 and Proposition 4 for the local threshold |
| III · Equilibrium with Entry and Capacity Constraints | [PDF](GPC-III/GPC_III_Equilibrium.pdf) · [LaTeX](GPC-III/GPC_III_Equilibrium.tex) | Section 10 for direct capacity bounds and the exact interval, Table 3 for the general test, Sections 8–9 for small supply and the sharp count |

## What the two papers establish under their assumptions

### II · Closing an inventory

The initial price is the recovery center. A closed price path can leave inventory to unwind. At a fixed center and without a common rate cap, Theorem 1 tests the scalar relative execution-cost form after the inventory correction. Row-wise closedness of the share forms alone does not decide this test.

For two assets with identity response at the center, a Euclidean trading-rate bound $V$ and linear recovery, write $k$ for the density of the exterior derivative of the relative cost form. The local infimum of safe recovery rates is $V \|\nabla k(0)\|/4$ on each prescribed positive horizon. In the symmetric family of Proposition 4, the unperturbed response is safe at equality. A reflected pair of inventory circles yields negative cost there when

$$
\eta > \lambda^2 \left(\frac{5}{3}+\frac{2\pi^2}{9}\right).
$$

This inequality is sufficient for that particular path. It leaves the intermediate values of the perturbation open. Sections 3–5 distinguish a fixed price domain, a latent state and a specified class of nonlinear readouts of memory mixtures. Their horizons and hypotheses differ.

### III · Equilibrium with any finite number of buyers

A strong profile must be optimal at every realized supply on the completed demand graph. The price band and the total quantity $q_b$ at the bottom are fixed. Theorem 2 gives uniqueness conditional on feasibility. Theorem 6 gives a continuation test at fixed capacities. Theorem 12 specifies the clearing, rationing and unilateral deviations for the ex post interpretation.

Use the price gap $y=P-S$ in $[0,Y]$ and distinct reservation gaps $d_i=P-F_i$ with $d_1=-\delta<0=d_2<d_3<\dots<d_N<Y<P$. Sections 8 and 9 distinguish two questions.

#### With fixed positive caps, what happens at small supply?

Theorems 14 and 15 give one scalar integral per interval in the small-supply limit. Buyer 1 has the smallest limiting slope. From the fourth entry on, the minimum of the relative slope $D_0/p_1-1$ decreases strictly as the leading valuation gap $\delta$ widens. Strict signs decide feasibility at sufficiently small positive supply. Corollary 16 treats the local boundary at a finite transition. Figure 1 gives an example where the limiting slope is positive at every entry and at the terminal price but negative inside the final interval.

Two and three buyers always admit a unique strong profile for sufficiently small positive supply under the hypotheses of Theorem 8. Theorems 9 and 11 give a four-buyer obstruction and feasible markets with arbitrarily many buyers. Under an immediate fourth-entry obstruction, Theorem 10 gives the full range $0<K_3\le K_{\max}(q_b)$ when the other caps are slack. Proposition 13 verifies a specific market for every $0<q_b\le0.001$. At the middle anchor in Table 1 the earlier cap is about 0.47% below the upper endpoint.

#### Which capacities support a prescribed supply?

Keep buyer 1 unconstrained and let the caps be chosen for the target $q=q_b$. They remain fixed in the auction. For every finite $N\ge4$ the worst-case minimum number of binding buyers is **$N-3$** at sufficiently small supply. The smallness range may depend on the market. Theorem 19 constructs a solution with buyers 1, 2 and $N$ unconstrained and

$$
 0<\frac{K_j}{q}\le
 \frac{\delta(d_{j+1}-d_j)}{2(\delta+Y)(\delta+2Y)}
 \qquad (3\le j<N).
$$

Theorem 20 bounds the number of surviving interior buyers at an entry. Corollary 21 combines the bounds. Some markets need no contacts. A count alone cannot guarantee feasibility.

When $2d_j/\delta+3d_{j-1}/d_j<1$ for all $j=4,\ldots,N$, keep $K_1,K_2,K_N>q$. Theorem 22 describes the entire feasible region of middle capacity shares at sufficiently small supply. Its coordinates are the first contact prices, including contact exactly at the next entry. Corollary 23 shows why reducing a later capacity can destroy equilibrium at the same supply. Proposition 24 gives a finite range for the contact map and additional entry conditions for completeness. In Figure 2, the two simultaneous contacts determine an exact point. Holding its third capacity fixed, even a 1% cut in the fourth makes the five-buyer profile infeasible at every opening. The displayed decimals are rounded.

Proposition 25 gives a separate finite sufficient condition. Table 2 uses heterogeneous nonlinear marginal losses, a common supply of 0.006 and up to 32 buyers. The column with one cap removed keeps the opening fixed. Theorem 20 excludes that market at the original supply for **all** openings.

#### Can I test fixed capacities directly?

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

**An exact test allowing overlapping entries.** Lemmas 31 and 32 recover the aggregate from a maximum over sorted sums and define a candidate for every opening. Theorem 33 uses one monotone inversion at the target supply, followed by an integral test and a surplus check on the whole band. It allows any fixed caps, including a binding first limit, under its stated supply bound. Theorem 34 covers arbitrary supply by a limit over denominator floors and tests on increasing subintervals. A singular endpoint can require infinitely many checks. All claims concern the specified uniform-price auction and a fixed terminal quantity.

## Reproduce the checks

From the repository root, use Python 3.12 with the [recorded dependencies](verification/requirements.txt). The reference run used Python 3.12.16. Run with assertions enabled. No external data are needed.

```sh
python3 -m venv .venv-gpc
. .venv-gpc/bin/activate
python3 -m pip install -r companions/verification/requirements.txt
python3 companions/verification/check_cross_impact.py > /tmp/gpc-ii.json
python3 companions/verification/check_equilibrium.py > /tmp/gpc-iii.json
python3 companions/verification/check_many_buyers.py > /tmp/gpc-iii-many.json
python3 companions/verification/check_capacity.py > /tmp/gpc-iii-capacity.json
python3 companions/verification/check_many_buyers.py --figure > /tmp/gpc-iii-figure1.txt
python3 companions/verification/check_many_buyers.py --region > /tmp/gpc-iii-figure2.txt
```

Each script checks its own tolerances and prints JSON by default. The two optional flags recreate the data tables embedded in the LaTeX source. The committed outputs below are reference runs. Last digits and counts at floating-point boundaries may depend on the platform.

| Check | How to interpret the result |
| --- | --- |
| [II · code](verification/check_cross_impact.py) · [reference output](verification/cross_impact.json) | SymPy checks the cubic decomposition and both endpoint integrals. Direct integration of prices and cash at two step sizes checks the signs for four scales. At the critical rate with unit speed and unit intensity, the scaled costs at the smallest scale are 290.22984 and −86.76520 for perturbations 0 and 5. |
| II · memory | Two noncommuting matrices drive the mode response. Direct quote integration at two quadrature orders tests 8, 32 and 128 revolutions. The code also checks terminal inventory. The three scaled costs at 128 revolutions are −0.64633, 0.00194 and 0.65021. |
| [III · code](verification/check_equilibrium.py) · [reference output](verification/equilibrium.json) | Exact fractions check the exclusion bound and the scalar barriers after tightening. A numerical sweep tests 44 three-buyer parameter choices. Two integration resolutions check the cap contact and entry slopes in one tighter market at three openings. |
| III · deviations | The comparison uses the same opening in both markets. The loose column describes an inadmissible formal continuation. At the center opening the first normalized slope changes from −0.117249 to +0.086421. The feasible residual grid contains 2,544,838 tests across the three tighter profiles. The largest sampled payoff gain is below the tolerance of 1e−14. |
| [III · N buyers](verification/check_many_buyers.py) · [reference output](verification/many_buyers.json) | Scalar quadrature and the limiting allocation equations agree within $2\times10^{-12}$ on the tested points for 3, 4, 6, 10, 19 and 32 buyers. Rational intervals certify the interior failure in Section 8.4. The estimated critical gap uses ordinary numerical minimization. |
| III · capacity shares | At fixed supply the checks invert contact paths for the four-buyer endpoint and the two boundaries in Figure 2. Additional runs locate capacity hits in nonlinear markets with 4, 5, 8, 16 and 32 buyers. The last run has 29 contacts. |
| [III · capacity tests](verification/check_capacity.py) · [reference output](verification/capacity.json) | The script compares sorted sums with all subsets in 140 rational cases, checks both analytical bounds, and evaluates the four sections of Figure 3. Eight auxiliary paths at two step limits are compared with the original allocation equations at the recovered openings and contacts. Other checks exercise a plateau and a binding denominator floor. |

For the direct bounds, `region(d, Y, q, loss=L)` returns Theorem 27's coefficients multiplying remaining supply. For the two-sided comparison, `score(d, Y, q, k, loss=L)` takes the full list of shares `k = K/q` with the first two above one. Check the supply and forced-contact flags before interpreting the returned thresholds. The numerical path examples use linear losses and isolated terminal crossings. They do not implement a finite decision procedure for Theorem 34.

The checks support specific calculations. Finite grids cannot certify a continuum of deviations, and direct integration does not establish a universal threshold.

## Build the papers

Each source contains its bibliography and any figure code. Use a clean build directory so a previous generated bibliography cannot override the embedded entries. The TeX installation needs pdfLaTeX, BibTeX, Latin Modern, microtype, the AMS packages, booktabs, TikZ and PGFPlots 1.18 or newer.

```sh
set -eu
out=$(mktemp -d)
for src in companions/GPC-II/*.tex companions/GPC-III/*.tex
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
printf 'Built both PDFs in %s\n' "$out"
```

## Review before a joint release

1. **Cross-impact.** Compare the fixed cap and compensation arguments with [Lee, Theorems 8.1–8.2 and Remark 8.3](https://arxiv.org/abs/2609.02447) and the trade-space criterion of [Bilarev, Theorem 5.1.4](https://doi.org/10.18452/19592). Reconcile the nonlinear state and admissible strategies with the full revised text of [Hey, Mastromatteo and Muhle-Karbe](https://doi.org/10.2139/ssrn.5046242). The comparison to that revision remains incomplete.
2. **Equilibrium.** Match the boundary and deviation rules against [Anderson and Hu, Lemma 3, Theorem 7 and p. 21 of the working paper](https://www.ceem.unsw.edu.au/sites/default/files/migration_files/ceem/publication-documents/asymmetric_sfe31.pdf) and [Ruddell, Philpott and Downward, Theorem 4](https://www.epoc.org.nz/papers/RuddellPhilpottDownwardOR.pdf). Compare the interior obstruction with [Baldick and Hogan, Sections 6.3–6.5](https://www.pserc.cornell.edu/empire/pwp089.pdf). The buyer-to-seller transformation alone cannot identify the two auctions. Expected-payoff equilibrium, variable terminal prices and moving budget limits require separate analysis.
3. **Proof review.** Seek independent scrutiny of the fifth-order expansion and the fixed-horizon memory limit in II, and of singular entry, graph completion, the capacity bounds, ordered intervals, the auxiliary comparison and the limiting inversion in III. Resolve priority and update the GPC cross-references against the release manuscript before describing the results as new.
