# Generalized Price Coordinates II and III

Private research drafts, version 0.3, 15 December 2026. Both papers use the typesetting and notation of the [GPC review manuscript](https://github.com/Siyuan-chat/generalized-price-coordinates/blob/1320696208c9982c335462433e671ca75468dbf7/review/Generalized_Price_Coordinates_figures_full.tex). Their theorem numbers are internal to each paper. The main manuscript is unchanged.

| Paper | Files | Starting point |
| --- | --- | --- |
| II · Cross-Impact and the Cost of Round Trips | [PDF](GPC-II/GPC_II_Cross_Impact.pdf) · [LaTeX](GPC-II/GPC_II_Cross_Impact.tex) | Theorem 1 for the cost form, Theorem 3 and Proposition 4 for the local threshold |
| III · Equilibrium with Entry and Capacity Constraints | [PDF](GPC-III/GPC_III_Equilibrium.pdf) · [LaTeX](GPC-III/GPC_III_Equilibrium.tex) | Theorems 2 and 6 for comparison and continuation, Theorems 8–10 and Proposition 13 for entry and capacity |

## What the two papers establish under their assumptions

### II · Closing an inventory

The initial price is the recovery center. A closed price path can leave inventory to unwind. At a fixed center and without a common rate cap, Theorem 1 tests the scalar relative execution-cost form after the inventory correction. Row-wise closedness of the share forms alone does not decide this test.

For two assets with identity response at the center, a Euclidean trading-rate bound $V$ and linear recovery, write $k$ for the density of the exterior derivative of the relative cost form. The local infimum of safe recovery rates is $V \|\nabla k(0)\|/4$ on each prescribed positive horizon. In the symmetric family of Proposition 4, the unperturbed response is safe at equality. A reflected pair of inventory circles yields negative cost there when

$$
\eta > \lambda^2 \left(\frac{5}{3}+\frac{2\pi^2}{9}\right).
$$

This inequality is sufficient for that particular path. It leaves the intermediate values of the perturbation open. Sections 3–5 distinguish a fixed price domain, a latent state and a specified class of nonlinear readouts of memory mixtures. Their horizons and hypotheses differ.

### III · Entry and capacity

A strong profile must be optimal at every realized supply on the completed demand graph. The price band and the total quantity at the bottom are fixed. Theorem 2 gives uniqueness conditional on feasibility. Theorem 12 states the clearing, rationing and deviation rules needed for the ex post interpretation.

For fixed positive capacities and sufficiently small supply, two or three eligible buyers admit a unique profile under the stated regularity conditions. Four valuation gaps $(-\delta,0,h,mh)$ with $mh<Y<P$ rule out a strong profile at all sufficiently small positive anchors whenever

$$
m>2,\qquad 0<\frac{h}{\delta}<\frac{m-2}{m(2m-1)}.
$$

This is a sufficient obstruction. Theorem 11 also constructs markets with arbitrarily many buyers that admit a strong profile. Proposition 13 specifies a finite example with no feasible loose-cap anchor in $(0,0.001]$. Changing only buyer 3's capacity restores a unique profile on an open subinterval. The definition of the tighter cap uses the uncapped third allocation at a prescribed opening and price. The rounded decimal in Table 1 is for display.

## Reproduce the checks

From the repository root, use Python 3.12 with the [recorded dependencies](verification/requirements.txt). The reference run used Python 3.12.16. Run with assertions enabled. No external data are needed.

```sh
python3 -m venv .venv-gpc
. .venv-gpc/bin/activate
python3 -m pip install -r companions/verification/requirements.txt
python3 companions/verification/check_cross_impact.py > /tmp/gpc-ii.json
python3 companions/verification/check_equilibrium.py > /tmp/gpc-iii.json
```

Each script checks its own tolerances and prints JSON. The committed outputs below are reference runs. Last digits and counts at floating-point boundaries may depend on the platform.

| Check | How to interpret the result |
| --- | --- |
| [II · code](verification/check_cross_impact.py) · [reference output](verification/cross_impact.json) | SymPy checks the cubic decomposition and both endpoint integrals. Direct integration of prices and cash at two step sizes checks the signs for four scales. At the critical rate with unit speed and unit intensity, the scaled costs at the smallest scale are 290.22984 and −86.76520 for perturbations 0 and 5. |
| II · memory | Two noncommuting matrices drive the mode response. Direct quote integration at two quadrature orders tests 8, 32 and 128 revolutions. The code also checks terminal inventory. The three scaled costs at 128 revolutions are −0.64633, 0.00194 and 0.65021. |
| [III · code](verification/check_equilibrium.py) · [reference output](verification/equilibrium.json) | Exact fractions check the exclusion bound and the scalar barriers after tightening. A numerical sweep tests 44 three-buyer parameter choices. Two integration resolutions check the cap contact and entry slopes in one tighter market at three openings. |
| III · deviations | The comparison uses the same opening in both markets. The loose column describes an inadmissible formal continuation. At the center opening the first normalized slope changes from −0.117249 to +0.086421. The feasible residual grid contains 2,544,838 tests across the three tighter profiles. The largest sampled payoff gain is below the tolerance of 1e−14. |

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
2. **Equilibrium.** Match the boundary and deviation rules against [Anderson and Hu, Lemma 3, Theorem 7 and p. 21 of the working paper](https://www.ceem.unsw.edu.au/sites/default/files/migration_files/ceem/publication-documents/asymmetric_sfe31.pdf) and [Ruddell, Philpott and Downward, Theorem 4](https://www.epoc.org.nz/papers/RuddellPhilpottDownwardOR.pdf). The buyer-to-seller transformation alone cannot identify the two auctions. Expected-payoff equilibrium, variable terminal prices and moving budget limits require separate analysis.
3. **Proof review.** Seek independent scrutiny of the fifth-order expansion and the fixed-horizon memory limit in II, and of singular entry, graph completion and unilateral implementation in III. Resolve priority and update the GPC cross-references against the release manuscript before describing the results as new.
