# Author review guide — 2026-12-15

## Current GPC I review draft

[Single-file TeX](Generalized_Price_Coordinates_figures_full.tex) · [PDF](Generalized_Price_Coordinates.pdf) · [Reproduction instructions](../reproduce/README.md)

Start with the two books at the same ask. Proposition 6 separates the depth needed to price a common sweep from the admissible order sizes needed to predict whether it can be filled. Follow the same distinction between an accounting identity and an implementable trade through the two applications.

| Location | Question for the reader |
| --- | --- |
| Theorem 12 | Why must the spatial and value coordinates depend on the two self-financing balances? Which part of the coefficient test is already known from diffusion equations? |
| Theorem 14 and Proposition 14a | Which inverse and terminal conditions recover a call? Can the drift of one balance still depend on the quote when the pricing equation linearizes? |
| Proposition 15 and Section 3.5 | How are physical delivery, the initial hedge and the terminal adjustment accounted for? |
| Theorems 22–23 and Appendix A.5 | How does uniform settlement bring the number of buyers into the exponent? Why does the two-buyer intercept require a stronger remainder estimate? |

## Earlier GPC I review at [36d86c6](https://github.com/Siyuan-chat/generalized-price-coordinates/tree/36d86c6c1f8a9390d2e9f7097969e8e8a6266e8e)

The page references and scope of Theorem 12 below describe that earlier draft.

[Single-file TeX](https://github.com/Siyuan-chat/generalized-price-coordinates/blob/36d86c6c1f8a9390d2e9f7097969e8e8a6266e8e/review/Generalized_Price_Coordinates_figures_full.tex) · [39-page PDF](https://github.com/Siyuan-chat/generalized-price-coordinates/blob/36d86c6c1f8a9390d2e9f7097969e8e8a6266e8e/review/Generalized_Price_Coordinates.pdf) · [Checks](../reproduce/README.md)

The revision after `ddcadad` keeps the section order, result statements and proofs. The introduction and Section 5.3 connect Livermore’s resistance heuristic to the choice of generalized coordinates. The two applications use different settlement rules.

- **Marginal execution.** At a fixed reference quote, one side of the AFS book gives the matching prototype in Section 1.4. Follow the share and cash increments to (39), the execution convention in (54)–(55) and the strike mixture in (61). The external price move precedes the order in the drift calculation. In Sections 3.3 and 3.5 the one-share sweep has average price $K$, so the first strike moment about $K$ vanishes. At positive maturity this cancels the linear Taylor term.
- **Uniform-price clearing.** In Section 4.2, count each buyer’s depth in the other $N-1$ residual depths. The first-order conditions (65) identify those depths with $R_i$. This accounts for the factor in (68) and the coefficient in (71). The allocation equations (72) still determine the forcing jointly with the price.

| Location | What to verify |
|---|---|
| Theorem 11, pp. 15–16, and Theorem 13, pp. 18–19 | Strict coordinate monotonicity identifies the unique minimizer. Bounds at the two minimizing prices give the time derivative under $C^{1,2}$ regularity. Local terminal convergence and uniform exponential bounds support comparison on expanding strips. |
| Theorem 12, pp. 17–18 | The classification uses constant relative volatility, linear mixing of the invariants and a scalar transformation. Section 3.1 gives the units of the two impact coefficients. |
| Section 3.5, pp. 24–26 | For fixed $v=\nu\sqrt{T-t}>0$, (63) gives a terminal lift premium of $K\varphi(v/2)c^2/(6v)+O_v(Kc^4)$ in the symmetric case. The adjustment at expiry starts at $Kc/4$. Table 2 and Figure 2 separate the lift from feedback. |
| Theorem 23 and Figure 3, p. 32 | Under (78), subtracting the leading logarithm from inverse depth gives a finite intercept in (79). The figure reports residuals at finite values of $L$. |
| Appendix A.5, pp. 37–38 | Subtracting an exact allocation derivative leaves an integrable error. In the $C^1$ counterexample the leading logarithm survives while the residual grows like $\log L$. |

### Crosswalk from the [43-page draft](https://github.com/Siyuan-chat/generalized-price-coordinates/tree/c3dfaf54b5e630aacb962fb39aad41f72f382547)

The finite-intercept statement now follows (77) in Section 4.5. The proof and counterexample remain in Appendix A.5. The TeX labels are unchanged. Results 1–22 and equations (1)–(77) retain their numbers.

| Previous | Current | Topic |
|---|---|---|
| Theorem 27, (81)–(82) | Theorem 23, (78)–(79) | Remainder bound and two-buyer intercept |
| Proposition 23 | Proposition 24 | Optimality within the price band |
| Theorem 24, (78) | Theorem 25, (80) | Uniqueness with a boundary anchor |
| Theorem 25, (79)–(80) | Theorem 26, (81)–(82) | Regular branches for three or more buyers |
| Theorem 26 | Theorem 27 | Local two-buyer branches |

The modular source, the merged source and a standalone copy of the merged file produced identical text and page renderings across 39 pages. The manuscript contains 27 numbered results, three figures, two tables and 29 references. Five suites passed with 587 records. The refinement checks cover the envelope algebra, nine strike integrals, symmetric branches and the finite cutoffs in Figure 3. Independent review of proofs and priority remains open.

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
