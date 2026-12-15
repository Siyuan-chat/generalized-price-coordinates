# Author review guide — 2026-12-15

## Current GPC I review draft

[Single-file TeX](Generalized_Price_Coordinates_figures_full.tex) · [43-page PDF](Generalized_Price_Coordinates.pdf) · [Checks](../reproduce/README.md)

This revision follows the four-step manuscript in `9f854ba` and synchronizes its exposition with the modular sources. Results 1–26 and their labels are preserved. Theorem 27 follows the local existence result for two buyers. Theorem 24 retains its original statement and proof.

| Location | What to verify |
|---|---|
| Theorem 11, pp. 16–17, and Theorem 13, pp. 20–21 | Strict coordinate monotonicity identifies the unique minimizer. Bounds at the two minimizing prices give the time derivative under $C^{1,2}$ regularity. Local terminal convergence and uniform exponential bounds support comparison on expanding strips. |
| Section 3.5, pp. 27–28 | For fixed $v=\nu\sqrt{T-t}>0$, the symmetric strike mixture gives $K\varphi(v/2)c^2/(6v)+O_v(Kc^4)$ above Black–Scholes. The adjustment at expiry starts at $Kc/4$. |
| Section 4.5, p. 34, and Appendix A.5, pp. 40–41 | Under (81), subtracting the allocation derivative leaves an integrable error relative to $b$. Equation (82) gives the branch-dependent intercept. The $C^1$ loss example preserves the leading logarithm and has an unbounded residual. |

The single-file and modular builds agree page by page in extracted text. Both contain three figures, two tables and 29 references. The five original suites produced 587 records. The separate refinement checks cover the envelope algebra, nine high-precision strike integrals, symmetric branches and the two numerical cutoffs in Figure 3. Independent review of the proofs and priority remains open.

## Historical review record

**Numbering note:** The checks below use the original six-section numbering of the mathematical baseline `012dc47`. In the methodology revision, old Sections 1–2 become new Section 1, and old Sections 3–6 become new Sections 2–5. The theorem counter sequence and labels are retained; the first two theorems are restyled as propositions. The call-comparison table is now Table 2. The recorded 41-page build refers to the baseline, not the revised manuscript. See `METHODOLOGY_REVISION.md` for the editorial changes and unresolved technical review.

The six-section structure follows revision 578c2e5. Section 4.5 now adds
the symmetric at-the-money corollary, the small-impact expansion and
an integral decomposition of the difference from Black–Scholes.

## Full-paper synthesis

The central idea is a mechanism-adapted price coordinate rather than a new
universal law of price dynamics. Reciprocal depth normalizes pure share
flow, while its price-weighted integral normalizes notional flow. Fixed-shape
order matching identifies these coordinates with actual swept resources.
A convex cost potential, integrability and state-closure tests follow.
The benchmarks show how this representation clarifies established results.
The pricing section classifies a restricted class of exact transformations;
the strategic-equilibrium section reverses the reasoning and derives a
quantity coordinate from market clearing. Its aggregate operator can yield
market-level bounds and scaling even without solving individual schedules.

| Section | Established input | Candidate contribution / review boundary |
|---|---|---|
| 1 | Chain rule; cumulative depth and notional; convex calculus | Independent construction and operational interpretation; not a novelty claim for integration. |
| 2 | AFS order-book matching and costs | Explicit scalar closure, tick-book approximation and obstruction; only the specified fixed-shape regime. |
| 3 | Schneider--Lillo, Lorenz--Schied, Loeper | Alternative derivations with channel normalization, admissibility and strict-gap limitations. |
| 4 | Permanent-impact PDE, face-lift, effective coordinates, Cole--Hopf | Mixed linear--quadratic classification within a fixed transformation class, global strict-gap reconstruction, explicit covered call and exact-flow verification. |
| 5 | Klemperer--Meyer and Kyle schedule games; inverse-supply ODE; boundary selection | Heterogeneous harmonic-mean aggregation, integral comparison and primitive scaling; local existence and anchored uniqueness under stated hypotheses. |
| 6 | Synthesis | A criterion for useful representations, not a universal theory of information revelation. |

## Author's proof-review priorities

1. Sections 1--2: distinguish the reversible effective scalar model, a one-sided
   book sweep, and actual two-sided matching. Check finite coordinate endpoints
   and the difference between notional increments and recovery/reference changes.
2. Section 3: audit equivalence with original assumptions; in particular the
   frozen-kernel limit, square-integrable drift relaxation/attainment and known
   constant-volatility strict-Gamma-gap theorem.
3. Section 4: audit the local-jet necessity argument, global inverse and terminal
   convergence, uniform Gamma estimates, the face-lift envelope, Ito convention,
   integrability of covered strategies and the equivalent-measure martingale
   comparison. In Section 4.5 check why the transformed kink maps to the
   strike for any reference price when both impact terms agree at the strike.
   Check the Taylor remainder and the limit under the auxiliary diffusion.
   The first-order attribution holds at fixed positive time to expiry under
   the stated order of comparison. The hedge starts with the prescribed
   shares at the impacted quote.
4. Section 5: distinguish static clearing q from dynamic cumulative volume and
   uniform-price settlement from an execution integral. Check that the forcing
   is endogenous; the normal form does not close the system. Check uniform
   primitive asymptotics, the fixed active set and nonnegative loss conditions.
5. Appendix A: audit connected deviation sets, both anchor ranges, singular
   endpoint regularization, unstable-manifold hypotheses and reverse shooting.
   General global existence, different primitive exponents, signed allocations
   and informational aggregation remain outside the proved scope.

## Literature update and priority notes

Search date: 2026-12-15. This is a targeted literature pass, not an exhaustive
systematic review. Publication metadata is checked against the linked journal,
author or preprint records; detailed theorem-by-theorem priority remains open.

| Source / version | Manuscript placement and relation |
|---|---|
| [Loeper (2018), Theorem 7.1, Eq. (108), p. 2712](https://www.monash.edu/science/quantitative-finance/media/documents/CQFIS_17_05.pdf#page=50) | Section 4.5 compares the established expansion for pure quadratic impact with the simultaneous small-impact limit of the two mixed terms. The calculation here uses the explicit covered call at the money. |
| Rostek and Yoon, JEL 63 (2025), 1191–1243, DOI 10.1257/jel.20241340 | Section 5 contemporary survey; do not repeat older open-problem statements without checking subsequent work. |
| Glebkin, Malamud and Teguia, Strategic Trading with Wealth Effects | https://sglebkin.com/stwe.html and author PDF identify 20 Nov 2023. SSRN 4639843 lists 2023. The previously discussed Nov 2026 revision is not confirmed by this pass; retain the verifiable 2023 version and check again before release. |
| Philpott and Hoang (2010), Sec. 3.1, https://www.epoc.org.nz/papers/HVDCPaperv3.pdf | Inverse symmetric SFE for inelastic demand and linear marginal costs has the same integrating-factor structure. Symmetric power exponent and resonant example are not independent novelty claims. The displayed equation was located in an indexed copy; screenshot retrieval was unavailable. Check the original page before final proof/priority audit. |
| Klemperer--Meyer (1989), DOI 10.2307/1913707; Anderson--Hu (2008), DOI 10.1287/opre.1070.0489; Holmberg (2008, 2009), DOI 10.1016/j.eneco.2006.10.005 and 10.1016/j.ejor.2008.10.029 | Sections 5 and Appendix A: classical existence/selection and numerical shooting; compare the particular uniqueness identity and asymptotic results, rather than claiming schedule games or shooting as new. |
| Pulido et al. (2026), DOI 10.1007/s00780-026-00585-9; Hafsi et al. (2026), arXiv:2610.38442; Muhle-Karbe et al. (2026), arXiv:2601.23172 | Section 2: endogenous imbalance, queue-sensitive passive response, stochastic order-flow/impact scaling. The last two are preprints; not evidence of universal scalar GPC closure. |
| Hey et al. (2025), DOI 10.1287/opre.2023.0620; Hey et al. (2026 revision), SSRN 5046242; Lee (2026), arXiv:2609.02447 | Section 3: nonlinear transient and cross-impact alternatives. Lee's preprint treats the order of nonlinearity and memory; no claim it solves the distinct positive-friction threshold. |
| Ackermann, Kruse and Urusov (2026), DOI 10.1007/s11579-026-00416-7 | Section 3: stochastic matrix impact/resilience and LQ control; not a consequence of deterministic scalar rectification. |
| Becherer and Bilarev (2024), DOI 10.1007/s00780-024-00531-7; Itkin and Sánchez-Betancourt (2026), arXiv:2609.36257 | Section 4: effective coordinates, settlement and moving payoff. Compare full assumptions and transformation classes. The latter is a preprint. |
| Capponi, Muhle-Karbe and Shi (2025), SSRN 5176961 | Section 5: dynamic stochastic liquidity risk, not the same static schedule game. |

Do not claim a first-in-literature theorem before the detailed comparison.
Keep the previous sharp-friction research excluded from the main manuscript.

## Reproduction status

The [reproduction instructions](../reproduce/README.md) cover 587 records
(12 symbolic identities, 569 numerical tolerance checks and 6 auxiliary
results) and seven CSV tables. The full 41-page pdfLaTeX and BibTeX build
includes the new corollary and Table 1 on pages 26–27. The numerical checks
test the explicit formula, its inversion and the integrated feedback term.
The independent proof and priority reviews remain open.

## Additional precision-revision checks

The revised manuscript adds the exact first-integral interpretation of the adjusted share and cash coordinates, the normalized noise-compatibility characterization within the specified class, and an explicit ATM feedback-order display. Verify the new C2 maturity argument: the exponential growth bounds on the transformed terminal second derivative, the local Gaussian-kernel third-derivative bound, local inverse reconstruction, and integrability through expiry. Pathwise square integrability is not a claim of global expectation-level L2. The statement/proof count remains 26/26; nine net labels were removed by eliminating or combining redundant foundational equations and adding the new identities. See PRECISION_REVISION.md. A new full build is pending.

## Final editorial pass and reference metadata

See MATHEMATICAL_AUDIT_BASELINE.md for the title-only version, bibliography checks, unchanged mathematical content and remaining release gates. The prior mathematical and originality checks are still required.

## Section 1 integrated audit

See SECTION_1_AUDIT.md for the author-confirmed review of Propositions 1–6 and the comparison against AFS arXiv:0708.1756v3, Sections 2–3 and Appendices A–B. Later proof environments and numerical results are retained; the face-lift introduction now references the foundation's convex conjugate. This pass does not certify the subsequent theorems or a new full build.

## Figures and style pass

See FIGURES_AND_STYLE.md for the new quantitative figures and the eight targeted wording changes. The numerical illustrations are not an independent verification of the remaining proof chain. The shared bibliography retains the historical Ritter entry because an excluded research section uses it; the standalone merged review export omits that unused entry.
