# Generalized Price Coordinates (GPC)

A mathematical-finance research project on impact-adapted price coordinates, their microstructural foundations, and their applications to optimal execution, derivative pricing, and endogenous strategic market equilibrium.

[Single-file TeX](review/Generalized_Price_Coordinates_figures_full.tex) · [Compiled paper](review/Generalized_Price_Coordinates.pdf) · [Editorial audit](review/EDITORIAL_AUDIT.md) · [Review notes](review/REVIEW_GUIDE.md) · [Reproduction instructions](reproduce/README.md)

When do two order books with the same quote give the same fill? The GPC I manuscript starts there, then asks how hedging changes a price and how competing buyers determine depth. For equal impact contributions at the strike and fixed positive time to maturity, (63) separates the at-the-money premium into first-order hedging feedback and a second-order terminal adjustment. [Theorem 23](manuscript/sections/05-nonlinear-equilibrium.tex#L461) identifies when subtracting the two-buyer logarithm leaves a finite intercept. Figure 3 shows how the price response changes with the number of buyers.

## Motivation

Edwin Lefèvre’s *Reminiscences of a Stock Operator* (1923), a literary account modeled on Jesse Livermore, describes prices moving along the line of least resistance. This intuition motivates a question about liquidity. How much order flow does a given price move require?

Inspired by generalized coordinates in Lagrangian mechanics, we model pure impact as a rate-independent response to executed order flow. Matching and settlement determine how price changes translate into shares and cash.

For a price S in a positive interval, a fixed reference S_* in that interval, signed traded shares Q, signed transaction notional X, and a positive continuous price response g(S), assume continuous finite-variation pure-impact dynamics

$$
dS=g(S)dQ,\qquad dX=S\,dQ.
$$

The effective resistance to notional flow is S/g(S). Requiring unit coordinate displacement per unit transaction flow gives

$$
\Psi(S)=\int_{S_*}^{S}\frac{du}{g(u)},\qquad
\Phi(S)=\int_{S_*}^{S}\frac{u}{g(u)}\,du.
$$

Under these assumptions, dΨ = dQ and dΦ = dX. The normalized transforms are strictly increasing and unique among continuously differentiable coordinates satisfying the stated unit-response conditions.

Writing P = Ψ^{-1} and C(e) = Φ(P(e)) gives

$$
C'(e)=P(e),\qquad C''(e)=g(P(e))>0.
$$

The slope of the potential is the marginal price. Its increment is the cash paid for a sweep.

## Microstructural correspondence

Alfonsi, Fruth and Schied (AFS, 2010) describe a general-shape limit order book using cumulative depth and integrated execution cost. With a fixed reference price and an aligned single-side pure-impact convention, their shape f(D), D = S - S_*, corresponds to g(S) = 1/f(S-S_*).

Then Ψ coincides with cumulative depth and Φ with the integrated transaction notional measured from the reference state. The excess impact-cost potential is C(e) - S_* e.

The AFS formulas identify the resources consumed by a sweep. Resilience governs how the book changes between sweeps. Two-sided trading can leave different residual books at the same midprice.

## Manuscript and research program

Theorem 12 asks when a local contact transformation can linearize the pricing equation. Proposition 14a asks when a trader can infer the drift and diffusion of a single balance from time and that balance alone. Both tests require an affine ratio $g/a$ of price impact to absolute volatility. When this holds, a genuinely quadratic $a$ allows linearization but leaves the drift of the balance dependent on the quote.

The [modular source](manuscript/main.tex) and the [single-file LaTeX source](review/Generalized_Price_Coordinates_figures_full.tex) compile to the same five-section paper. Papers II–IV use this section numbering.

The [four-step writing guide](review/GPC_WRITING.md) connects the four papers. Each argument starts with a difficulty in the original variables, derives the price coordinate, separates what can be integrated from what must still be checked and reconstructs the result in economic units.

1. **Framework and microstructural closure** derives the share and notional coordinates. Section 1.3 tests when the quote determines a sweep. Section 1.4 connects matching to AFS and examines resilience and two-sided books.
2. **Classical benchmarks** revisit the results of Schneider–Lillo, Lorenz–Schied and Loeper.
3. **Pricing** covers exact linearization, global reconstruction and the covered call. [Section 3.5](manuscript/sections/04b-call-and-verification.tex#L401) gives the symmetric at-the-money value, its Black–Scholes limit and the leading coefficients of feedback and the terminal lift.
4. **Strategic clearing** derives the aggregate equation, comparison bounds and critical exponents for heterogeneous buyers.
5. **Scope and open problems** identify the conditions for closure, integrability and economic reconstruction.

Appendix A verifies optimality within the price band, proves uniqueness for a given boundary anchor and constructs local branches. [Appendix A.5](manuscript/sections/appendix-equilibrium.tex#L285) proves Theorem 23 and constructs a continuously differentiable loss for which the residual diverges.

Earlier sharp-friction research is preserved in [05-sharp-thresholds.tex](manuscript/sections/05-sharp-thresholds.tex) and associated repository files, but it is no longer part of the main manuscript. Its transient square-root sharp threshold remains open.

Section 5 gives three tests for extending the method. Does the quote contain enough information? Do the increments integrate? Can the resulting trade, hedge or allocation be implemented?

## Repository

- [GPC II–IV](companions/README.md) cover cross-impact, capacity-constrained equilibrium and [forced sales under continuous execution](companions/GPC-IV/GPC_IV_Forced_Sales.pdf). The companion guide links the papers, LaTeX sources and reproducible checks.
- [ROADMAP.md](ROADMAP.md): research milestones and acceptance criteria.
- [AGENTS.md](AGENTS.md): research and verification rules for collaborating agents.

Planned structure: manuscript/, theory/, literature/, notebooks/, src/, tests/, figures/. These directories will be added when they have substantive content.

## Starting references

- Edwin Lefèvre (1923), *Reminiscences of a Stock Operator*.
- A. Alfonsi, A. Fruth and A. Schied (2010), “Optimal execution strategies in limit order books with general shape functions,” *Quantitative Finance* 10(2), 143–157. [Preprint](https://arxiv.org/abs/0708.1756).

This is an independent project, distinct from *When Can Markets Crash Without News?*.

## Publication

Intended eventual GitHub release and preprint. Publication timing and licensing remain undecided.

## Author-review and computational companion (2026-12-15)

See the [review guide](review/REVIEW_GUIDE.md) for the contribution matrix, literature comparisons and proof checklist. The [reproduction suite](reproduce/README.md) covers the mathematical content of Sections 1–4 and Appendix A. Its call comparison uses synthetic parameters and starts with the prescribed hedge at the impacted quote.

From the repository root, build the manuscript with pdfLaTeX and BibTeX
(including Latin Modern, microtype, tabularx, booktabs and TikZ) and reproduce the calculations with Python.

    cd manuscript
    pdflatex -halt-on-error main.tex
    bibtex main
    pdflatex -halt-on-error main.tex
    pdflatex -halt-on-error main.tex
    cd ..
    python -m pip install -r reproduce/requirements.txt
    python reproduce/run.py --output results
    python reproduce/figure_data.py --output results/figure_data.json
    python reproduce/check_refinements.py --output results/refinements.json

The modular build writes `manuscript/main.pdf`. Table 2 uses the one-year
rows of `results/call_gap.csv` with `alpha >= 0.001`.

## Methodology revision history

The organizing protocol is rectification, potentialization/duality, and normal-form separation, with closure, integrability and admissibility diagnostics. The new section numbering is: 1 framework and microstructural closure (formerly 1–2); 2 classical benchmarks (formerly 3); 3 exact pricing (formerly 4); 4 endogenous response (formerly 5); 5 scope and obstructions (formerly 6). All classical derivations, the ATM call corollary and Appendix A are retained. The manuscript schematic is editable monochrome TikZ; no raster assets are required. See [methodology revision notes](review/METHODOLOGY_REVISION.md).

## Precision revision

The refined manuscript names trading-flow invariants, relative-noise compatibility and scaling resonance. It shortens the constitutive foundations and highlights the distinct ATM premium orders. The covered replication statement now uses C2 terminal regularity with a Gaussian smoothing estimate for maturity integrability. See [precision revision notes](review/PRECISION_REVISION.md). The strengthened proof and revised full build require independent checking.

## Mathematical audit baseline

The manuscript title is **Generalized Price Coordinates**, without a subtitle. The final editorial pass standardizes heading levels and booktabs styling, sets the author byline, and updates recent preprint metadata. Mathematical statements, proofs and numerical values are unchanged by that pass. See [audit baseline notes](review/MATHEMATICAL_AUDIT_BASELINE.md). The manuscript remains private pending independent mathematical and originality review.

## Section 1 mathematical and economic audit

Propositions 1–6 and the AFS identification have received the first mathematical/financial audit. The revised foundations make the execution-price, signed settlement, dual potential, gross resource metrics, response/input-set closure and AFS domain distinctions explicit. See the current review guide for the subsequent changes to pricing and strategic clearing. See [Section 1 audit record](review/SECTION_1_AUDIT.md).

## Analytical illustrations and editorial revision

The manuscript now contains three vector figures: the original proof-route comparison, the terminal face-lift and ATM order separation, and the collective scaling diagram with heterogeneous finite-cutoff numerical branches. Run `python reproduce/figure_data.py --output results/figure_data.json` to reproduce the numerical coordinates. See [figure and editorial review](review/FIGURES_AND_STYLE.md). The LaTeX preamble now requires PGFPlots 1.18. The figures are included in both builds.
