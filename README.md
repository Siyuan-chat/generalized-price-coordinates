# Generalized Price Coordinates (GPC)

A mathematical-finance research project on impact-adapted price coordinates, their microstructural foundations, and their applications to optimal execution, derivative pricing, and endogenous strategic market equilibrium.

[Single-file TeX](review/Generalized_Price_Coordinates_figures_full.tex) · [Compiled paper](review/Generalized_Price_Coordinates.pdf) · [Review notes](review/REVIEW_GUIDE.md) · [Reproduction instructions](reproduce/README.md)

The private GPC I review draft has five sections and Appendix A. It gives the classical uniqueness arguments in Theorems 11 and 13, the fixed-maturity ATM lift coefficient in (63), and the two-buyer intercept and counterexample in Appendix A.5. The 43-page build preserves results 1–26 and adds Theorem 27. Independent proof and priority review remains open.

## Motivation

The project starts with the trading intuition associated with Jesse Livermore: prices move along the line of least resistance (Edwin Lefèvre, *Reminiscences of a Stock Operator*, 1923, a literary account modeled on Livermore). This is a motivation, not a mathematical law or an independently authenticated quotation from Livermore.

Taking inspiration from generalized coordinates in Lagrangian mechanics, we consider a phenomenological, overdamped approximation to transaction-driven price movement. Instead of choosing nominal or log price a priori, we seek coordinates adapted to the mechanism generating price changes.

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

These identities are foundational mathematical constructions, not claims of novel integration techniques.

## Microstructural correspondence

Alfonsi, Fruth and Schied (AFS, 2010) describe a general-shape limit order book using cumulative depth and integrated execution cost. With a fixed reference price and an aligned single-side pure-impact convention, their shape f(D), D = S - S_*, corresponds to g(S) = 1/f(S-S_*).

Then Ψ coincides with cumulative depth and Φ with the integrated transaction notional measured from the reference state. The excess impact-cost potential is C(e) - S_* e.

This correspondence must be made precise before extending it to both sides of the book, stochastic reference prices, finite orders, and resilience. The AFS cumulative-depth and cost formulas are prior work.

## Manuscript and research program

The integrated working draft is at [manuscript/main.tex](manuscript/main.tex).

1. **Foundation:** independent derivation of the two coordinates from the least-resistance motivation and exact pure-impact law.
2. **Microstructure:** finite-order matching, scalar closure, and the exact AFS correspondence.
3. **Classical benchmarks:** Schneider–Lillo, Lorenz–Schied, and Loeper; specified comparisons rather than claims of full replacement of every original theorem.
4. **Pricing** covers exact linearization in a specified class, global reconstruction and the covered call. [Section 3.5](manuscript/sections/04b-call-and-verification.tex#L349) derives the symmetric at-the-money value, its Black–Scholes limit and the leading coefficients of hedging feedback and the terminal lift.
5. **Nonlinear market equilibrium:** endogenous reciprocal-depth coordinates, an aggregate normal form, exact integral response, comparison bounds and critical exponents for heterogeneous one-sided strategic clearing.
6. **Discussion and conclusion:** levels of structure, suitability criteria, potential applications, and limitations.

Appendix A verifies global-in-band optimality, proves boundary uniqueness and local existence, and gives a sufficient condition for a finite two-buyer intercept. Section 4 does not establish unrestricted heterogeneous global equilibrium or information revelation.

Earlier sharp-friction research is preserved in [05-sharp-thresholds.tex](manuscript/sections/05-sharp-thresholds.tex) and associated repository files, but it is no longer part of the main manuscript. Its transient square-root sharp threshold remains open.

No claim is made that a price follows a mechanical least-action principle or spontaneously moves toward a lower-resistance direction. Impact resistance and price recovery are separate mechanisms. The pure-impact coordinates do not automatically linearize stochastic dynamics, directional asymmetry, rate-dependent impact or history dependence.

## Repository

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

The manuscript is in `manuscript/main.pdf`. The call-comparison table uses the one-year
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

The manuscript now contains three vector figures: the original proof-route comparison, the terminal face-lift and ATM order separation, and the collective scaling diagram with heterogeneous finite-cutoff numerical branches. Run `python reproduce/figure_data.py --output results/figure_data.json` to reproduce the numerical coordinates. See [figure and editorial review](review/FIGURES_AND_STYLE.md). The LaTeX preamble now requires PGFPlots 1.18. The title remains Generalized Price Coordinates; the main branch and all formal proofs remain unchanged by this editorial/illustration pass.
