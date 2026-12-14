# GPC research roadmap

Baseline: 2026-12-14. Status: integrated working manuscript through Section 6, including two exact sharp-constant extensions in Section 5. Independent proof review, full LaTeX build and priority assessment remain pending. The explicitly open transient square-root friction threshold has not been evaluated.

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

**Status:** initial theorem and proof drafts committed in [04-exact-pricing.tex](manuscript/sections/04-exact-pricing.tex) and [04b-call-and-verification.tex](manuscript/sections/04b-call-and-verification.tex). Author review, independent proof audit and priority search pending.

- Derive a two-coordinate normal form for the established covered permanent-impact replication PDE with general positive state-dependent impact and absolute volatility.
- Under constant relative volatility, prove a necessary-and-sufficient classification for exact linearization by constant invertible mixing of the adjusted share and notional coordinates plus a scalar dependent-variable transformation: g(S) = alpha S + beta S^2, alpha,beta nonnegative, not both zero. This is a restricted transformation class, not an exhaustive classification of every possible PDE transformation.
- In the strictly mixed case, obtain a Cole–Hopf heat equation with drift, global inverse price map, classical uniqueness in a specified strict-gap class, and Gamma-gap bounds preserved within the convex hull of the initial bounds and one.
- For a one-share European call, construct the face-lift and an explicit heat solution involving a standard lognormal put expectation and one scalar inversion; derive positive preterminal Gamma gap and terminal convergence to the face-lift.
- Define a compatible continuous Ito model with the own-order exact-flow drift correction. Prove a strategy-independent combined coordinate, covered replication for smooth nonnegative convex strict-gap claims and covered physical-delivery call, and exclusion of flat-start/flat-end continuous round-trip cash arbitrage by an equivalent-measure martingale. No general discrete-to-continuous limit theorem, full superhedging minimality, external uniform Gamma-cap compliance, or flat-inception price is claimed.
- Preliminary numerical illustration: normalized alpha=0.1, beta=0.001, nu=0.2, K=S_*=100, one year; finite-difference PDE residual checked at S=80,100,120 (maximum absolute residual about 1.4e-7 for the chosen steps). This is a spot check, not a proof or calibration.
- Primary related works: Bouchard–Loeper–Zou (2016, 2017), Loeper (2018), Jonsson–Keppo–Meng (2004), Becherer–Bilarev (2024). The original replication PDE, face-lifting, pure quadratic linearization, and exponential impact are not claimed as new. The mixed classification and solution are candidate research contributions, pending a comprehensive priority comparison, including general contact transformations.

Acceptance: independent mathematical audit, exact financial interpretation and admissibility review, documented related-work comparison, reproducible numerical validation, and author acceptance before any novelty or release claim.

## Phase 5 — Verification and manuscript

**Status:** initial integration completed; independent verification pending.

Section 5 ([05-sharp-thresholds.tex](manuscript/sections/05-sharp-thresholds.tex)) contains:
- A global comparison certificate in cumulative quantity and gross-quantity coordinates for permanent nonlinear rate impact.
- Exact algebraic evaluation of the critical friction threshold for every rational exponent 0 < p < 1. For p=1/3 the threshold is given by a quartic root and an explicit algebraic expression (approximately 0.06762401334 in unit normalization); the permanent p=1/2 result of Ritter (2026) is recovered.
- Exact auxiliary envelope-obstruction constant for nonnegative nonincreasing integrable kernels, including mu_G = (2/3)(17^(1/4)-1) for G(t)=t^(-1/4).
- The actual transient square-root sharp threshold s_* for G(t)=t^(-1/4) remains unresolved. Do not substitute the permanent or auxiliary constants for it, and do not promote a preliminary tighter bound without a checked proof. The two exact results extend the computations in Ritter, but priority has not been comprehensively checked.

The abstract, introduction, and conclusion are integrated into manuscript/main.tex. Existing Section 1--4 results retain their model scopes.

- Review all derivations independently, test edge cases and counterexamples.
- Add reproducible numerical examples only where they support mathematical results.
- Assemble a coherent manuscript around foundation, benchmark, and discovery.

## Phase 6 — Release

**Status:** planned; private until author authorization.

- Prepare reproducible GitHub materials and a preprint if the author chooses.
- Confirm license, authorship, citation metadata and release timing before publication.
