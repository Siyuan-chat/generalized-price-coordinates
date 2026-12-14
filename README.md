# Generalized Price Coordinates (GPC)

**Working subtitle:** From the Line of Least Resistance to Derivative Pricing

A mathematical-finance research project on impact-adapted price coordinates, their microstructural foundations, and their applications to optimal execution, derivative pricing, and endogenous strategic market equilibrium.

**Status:** Integrated English LaTeX working draft, private. The six-section research narrative is complete as a working draft, with supporting equilibrium proofs in Appendix A. Independent review, full compilation, and priority assessment remain pending.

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
4. **Pricing:** exact linearization within a stated transformation class, mixed-impact global reconstruction and covered call.
5. **Nonlinear market equilibrium:** endogenous reciprocal-depth coordinates, an aggregate normal form, exact integral response, comparison bounds and critical exponents for heterogeneous one-sided strategic clearing.
6. **Discussion and conclusion:** levels of structure, suitability criteria, potential applications, and limitations.

Appendix A verifies global-in-band optimality and proves boundary uniqueness and local existence under stated hypotheses. Section 5 does not establish unrestricted heterogeneous global equilibrium or information revelation.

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

See [review guide](review/REVIEW_GUIDE.md) for the paper-wide contribution matrix, priority boundaries and proof-review checklist. The deterministic [reproduction suite](reproduce/README.md) reproduces synthetic calculations and symbolic identities for Sections 1--5 and Appendix A. The targeted literature update includes 2025--2026 published and preprint comparisons. Full compilation, independent proof verification and comprehensive priority assessment are still pending.
