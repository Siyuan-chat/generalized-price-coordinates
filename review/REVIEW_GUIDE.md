# Author review guide — 2026-12-15

Mathematical baseline: 5a5f1d3cbaf09ce4210e7505286339b66dabe230.
The six-section narrative is frozen for review; this update adds literature
positioning and computational checks, not new theoretical claims.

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
   comparison. Do not infer a flat-inception cash-settled superhedging price.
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

See reproduce/README.md. The computational companion ran successfully with
Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0. There are 420
recorded results (9 symbolic equalities, 405 numerical tolerance checks and
6 auxiliary results) and six CSV tables. Additional feasibility assertions
are evaluated in the code. This is an internal check, not independent proof
certification, empirical calibration, or a stochastic replication test.
The full LaTeX compilation and comprehensive novelty audit remain pending.
