# GPC research roadmap

Baseline: 2026-12-14. Status: Phases 1, 2 and 3 manuscript drafts committed; independent proof review and full LaTeX build pending. No completed manuscript or novel theorem claimed.

## Phase 0 — Literature and notation

**Status:** active alongside Phase 1.

- Retrieve and read Lefèvre (1923) in context, a suitable analytical-mechanics reference, and AFS (2010), including the exact definitions, assumptions, cost conventions and theorem statements.
- Record source-backed claims and citation locations.
- Fix notation for price, fixed reference, share flow, notional flow, effective resistance, price response, and coordinate image intervals.

Acceptance: source notes sufficient to support the motivation and the AFS correspondence; no unverified quotation attributed directly to Livermore.

## Phase 1 — Independent construction of generalized price coordinates

**Status:** initial manuscript draft committed in [manuscript/sections/01-foundations.tex](manuscript/sections/01-foundations.tex); author review and independent verification pending.

The draft includes the overdamped motivation, continuous finite-variation assumptions, existence/uniqueness and rectification theorem, explicit pure-impact solution, convex notional potential, and minimum gross-notional distance proposition. Source metadata is recorded in manuscript/references.bib. The detailed AFS correspondence is now drafted in Phase 2.

Narrative order:

1. Livermore's least-resistance intuition (via Lefèvre).
2. Phenomenological overdamped price dynamics, with transaction flow as the driving input.
3. Generalized-coordinate motivation from analytical mechanics.
4. Construct a coordinate that absorbs state-dependent resistance and gives unit displacement per unit flow.
5. Derive the share and notional coordinates, prove their normalized existence, uniqueness, monotonicity and invertibility, and define the composite convex cost potential.

Baseline equations for a continuous finite-variation pure-impact path:

$$
dS=g(S)dQ=\frac{g(S)}{S}dX,\qquad dX=S\,dQ.
$$

$$
\Psi(S)=\int_{S_*}^{S}\frac{du}{g(u)},\qquad
\Phi(S)=\int_{S_*}^{S}\frac{u}{g(u)}du.
$$

$$
d\Psi=dQ,\qquad d\Phi=dX,\qquad
C(e)=\Phi(\Psi^{-1}(e)),\quad C'(e)=\Psi^{-1}(e).
$$

Acceptance: self-contained derivation with explicit hypotheses, domains, units, proof and interpretation; clear distinction between resistance, impact and resilience. No mechanical-law claims.

## Phase 2 — Microstructural foundations

**Status:** initial manuscript draft committed in [manuscript/sections/02-microstructure.tex](manuscript/sections/02-microstructure.tex); author review and independent verification pending.

The draft begins with quote formation as a projection of order-book state, derives finite-order price and notional updates from price-priority matching, proves the exact fixed-shape micro-to-macro reduction and a necessary/sufficient density criterion for scalar coordinate closure, and gives a specified tick-book approximation with a notional error bound. It establishes the AFS correspondence for matching maps and costs, includes both resilience rules, moving-reference corrections in finite variation, and a two-sided midpoint counterexample. AFS sections 2–3, equations (1)–(12), and the role of its Appendix A are referenced. The classical theorem benchmark is drafted in Phase 3.

- Start from AFS's general-shape order book and cumulative depth E(D).
- In the fixed-reference single-side pure-impact setting, establish g(S) = 1/f(S-S_*), Psi(S) = E(S-S_*), and Phi(S) = S_* E(S-S_*) + integral from 0 to S-S_* of x f(x) dx.
- Compare finite-order execution cost, spread, bid/ask conventions, and both AFS resilience models.
- Establish the precise equivalence boundary; do not conflate stochastic references or time-dependent resilience with the initial pure-impact setting.

Acceptance: exact source-linked correspondence and proof, including conditions and limits. The integrated AFS depth/cost formulas are not claimed as new.

## Phase 3 — Classical theorem benchmark

**Status:** initial manuscript draft committed in [manuscript/sections/03-classical-results.tex](manuscript/sections/03-classical-results.tex); author and independent mathematical review pending.

Three external benchmarks replace the previously proposed AFS-only benchmark:

- Schneider–Lillo (2019), Lemmas 3.2, 3.5 and 3.9: one short-time reversal and reciprocity argument for linear symmetric cross-impact under explicit zero-rate channel normalization. The aggregate conclusion does not identify channel offsets without that normalization. Necessary restrictions only.
- Lorenz–Schied (2013), Theorem 1: impact-energy identity, explicit Hilbert-space quadratic minimizer, exact cost gap, bounded finite-variation approximation, regularity obstruction by Riesz representation and comparison with original value and strategy. No terminal drift atom assumed; attainment requires an admissible version of the reconstructed inventory.
- Loeper (2018), Eq. (53) and Theorem 5.6: direct derivation of the known linearized pricing PDE using both GPC coordinates, and global existence, uniqueness and Gamma estimates in a uniform strict-gap constant-volatility class. Not the full terminal-data or local-volatility theorem; replication admissibility is not established here.

The AFS Jensen argument is deferred. No novelty or full equivalence to all original theorems is claimed. Proofs and precise scope must be independently checked before acceptance. Compare actual proof length and dependencies rather than merely counting displayed equations.

## Phase 4 — Nontrivial asset/derivative pricing result

**Status:** exploratory; deferred until foundations and benchmark are established.

Goal: a new, mathematically meaningful result in pricing, preferably options under market impact. Merely restating Black–Scholes in different coordinates is insufficient.

Candidate directions (not frozen):
- Exact state reduction or linearization of nonlinear impact pricing PDEs.
- Classification of impact functions that permit such linearization.
- Explicit relation between liquidity shape and replication cost.

Investigate existing work on permanent/transient impact, nonlinear Black–Scholes equations, stochastic target problems, liquidation coordinates, and related transformations. Candidate quadratic-response/Cole–Hopf algebra must be tested against prior art, self-financing, admissibility, positive-price domain, boundary conditions, replication and no-arbitrage. No pricing theorem is currently claimed.

Acceptance: source-backed originality assessment and a rigorous theorem with financial interpretation, or a documented negative result/counterexample and a revised research direction.

## Phase 5 — Verification and manuscript

**Status:** planned.

- Review all derivations independently, test edge cases and counterexamples.
- Add reproducible numerical examples only where they support mathematical results.
- Assemble a coherent manuscript around foundation, benchmark, and discovery.

## Phase 6 — Release

**Status:** planned; private until author authorization.

- Prepare reproducible GitHub materials and a preprint if the author chooses.
- Confirm license, authorship, citation metadata and release timing before publication.
