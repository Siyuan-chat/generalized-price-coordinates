# GPC research roadmap

The six-section English draft of 2026-12-15 compiles with Appendix A. Independent proof review and priority assessment remain pending. Earlier sharp-friction results are retained separately. The transient square-root sharp threshold remains open.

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

## Phase 5 — Nonlinear strategic market equilibrium

**Status:** completed English working-draft derivations, pending independent review and priority assessment. Author approved the replacement of the sharp-friction main-text section by the nonlinear equilibrium normal form and conclusion. No claim of a solution to unrestricted general-utility equilibrium.

- [Section 5](manuscript/sections/05-nonlinear-equilibrium.tex): complete-information single-asset uniform-price schedule game; common no-trade price; fixed active set, positive internal purchases and monotone demand. The endogenous coordinate q = -Psi(S) is static market-clearing supply, not cumulative dynamic execution. Uniform-price settlement is not the pure-impact notional potential.
- The reciprocal-depth transform makes the clearing identity additive; normalize by q to separate scale and allocation, then use xi = log(q/q_b). The scalar aggregate equation (d/dxi - (N-1)) y = -(N-1) A retains an endogenous harmonic-mean forcing, rather than closing or fully linearizing the coupled system.
- Exact integral response, conditional comparison principle and allocation-independent bounds; critical exponent min(beta,N-1) for aggregate loss asymptotic b q^beta; corresponding primitive exponent for a common individual leading order r; logarithmic correction, exact critical coefficient and equal limiting allocation at and above criticality. Positive local curvature gives a logarithmic inverse-depth singularity for two active strategic buyers. No claim about the empirical universality of the exponent.
- [Appendix A](manuscript/sections/appendix-equilibrium.tex): residual-price optimality on a connected feasible band; boundary uniqueness using an indefinite quadratic form; regular local existence via a two-dimensional unstable manifold for N >= 3; two-buyer local existence via reverse shooting. Positive marginal utility of cash, domain feasibility, monotonicity and anchor ranges are required. No global existence for arbitrary anchors, signed-trade or constrained branches, multi-asset equilibrium or changing beliefs.
- Related literature: Klemperer--Meyer (1989), Kyle (1989), Rostek--Yoon (2025), Glebkin--Malamud--Teguia (working-paper metadata dated 20 November 2023), Anderson--Hu (2008), Holmberg (2008). Inverse supply/demand ODEs, integration constants and boundary selection are prior art. A comprehensive priority comparison of the heterogeneous harmonic-mean aggregation and its primitive asymptotics is still required; no novelty claim rests on reparametrization alone.
- The previous Section 5 sharp-threshold file [05-sharp-thresholds.tex](manuscript/sections/05-sharp-thresholds.tex) and its associated research assets are retained without deletion, but removed from the manuscript input sequence. Its permanent rational-power and transient auxiliary constants retain their earlier review status. The distinct sharp transient square-root friction threshold remains unresolved.

## Phase 6 — Synthesis, manuscript verification and release

**Status:** the six-section English working draft is integrated. [Section 6](manuscript/sections/06-conclusion.tex) synthesizes transaction-response geometry, microstructural state closure, integrability and admissibility, exact pricing solvability, and collective strategic clearing. It describes problem characteristics and possible applications (microstructure, execution/no-arbitrage, derivative pricing, strategic market design, stability, empirical modeling). It does not conflate clearing-price formation with information revelation or with dynamic order execution.

- Review the derivations independently, test edge cases, and assess priority against the literature, including inverse supply-function equilibria.
- The complete pdfLaTeX and BibTeX build passed with 29 cited entries and no unresolved references or overfull boxes.
- The Section 4 illustration and sensitivity calculations have numerical checks. The integrated manuscript awaits author review.
- Prepare reproducible GitHub materials and a preprint only with author authorization; the repository remains private. Confirm license, authorship, citation metadata and release timing before publication.

### Author-review preparation (2026-12-15)

The initial [review guide](review/REVIEW_GUIDE.md) and [computational companion](reproduce/run.py) accompanied the targeted citation update (420 records and six CSV tables). The symmetric inverse-supply integrating-factor precedent is explicitly acknowledged.

### At-the-money pricing comparison (2026-12-15)

Section 4.5 adds the covered value and delta when the spot equals the strike and both contributions to impact are equal there. It derives the first-order correction with an explicit remainder bound. The comparison first prices the lifted payoff under frictionless dynamics and then integrates the feedback term under an auxiliary lognormal diffusion. At fixed positive maturity the first step contributes only at second order as both coefficients shrink together.

The new table uses the same one-share convention as the original illustration. It reports a sensitivity exercise. A cash-only opening trade, empirical calibration and priority of the mixed formula remain outside the result. The extended suite produced 587 records and seven CSV tables. All original checks and the six earlier tables were unchanged in a same-environment comparison.


### Methodology revision (15 December 2026)

The preceding status entries describe the mathematical baseline 012dc47 and its original six-section numbering. The methodology revision merges the former Sections 1–2, retains all three benchmarks, and organizes the remaining results as forward pricing (new Section 3) and inverse equilibrium (new Section 4), followed by scope and obstructions (new Section 5). Full build, independent mathematical audit and priority assessment remain release gates. See review/METHODOLOGY_REVISION.md.

### Precision revision (15 December 2026)

The constitutive foundations are condensed, trading-flow invariants and noise compatibility named, scaling resonance emphasized, and the ATM feedback/lift orders displayed. The C2 terminal regularity extension has an explicit Gaussian smoothing proof requiring independent review. The latest title covers market impact, pricing and strategic clearing. See review/PRECISION_REVISION.md.

### Editorial close and mathematical audit baseline (15 December 2026)

The title is fixed as Generalized Price Coordinates. Heading levels, call-comparison table, byline and date are normalized. Recent-preprint metadata was checked against available arXiv and SSRN records. The next phase is mathematical review; see review/MATHEMATICAL_AUDIT_BASELINE.md. No publication or submission is authorized by these editorial changes.

### Section 1 audit and integration (15 December 2026)

The author accepted the initial audit of Propositions 1–6 and requested integration after the AFS correspondence check. The revised full manuscript applies these conclusions and retains all later mathematical statements and proofs. Subsequent mathematical auditing starts with the classical benchmarks. The full build and priority assessment remain separate release gates. See review/SECTION_1_AUDIT.md.
