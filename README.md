# Generalized Price Coordinates (GPC)

**Working subtitle:** From the Line of Least Resistance to Derivative Pricing

A mathematical-finance research project on impact-adapted price coordinates, their microstructural foundations, and their applications to optimal execution and asset/derivative pricing.

**Status:** Early-stage theoretical research. Private working repository. No manuscript, novel theorem, empirical validation, or derivative-pricing result is claimed as completed.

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

## Research program

1. **Foundation:** derive the coordinates independently from the least-resistance intuition, overdamped approximation and generalized-coordinate methodology; then establish exact correspondence with AFS.
2. **Benchmark:** simplify the proof of an established important theorem. AFS Theorem 4.1 is the initial candidate, using a convex potential and Jensen's inequality.
3. **Discovery:** seek a nontrivial asset-pricing result, preferably derivative pricing under market impact. Exact linearization and solvability classification are research hypotheses, not established financial theorems.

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
