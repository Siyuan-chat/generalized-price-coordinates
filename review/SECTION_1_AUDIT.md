# Section 1 mathematical and economic audit — 2026-12-15

Baseline: 909ed052d10466eaf52b3f93962596044abbefa0. Scope: the author's sequential review of formal results 1–6 and the AFS identification. The user approved proceeding with the proposed corrections and requested integration into the full draft before further Gemini writing review.

| Result | Mathematical finding | Financial/semantic integration |
|---|---|---|
| Proposition 1 | Pass under continuous positive response and continuous finite variation | Explicit marginal execution price, signed aggressive executed quantity, signed notional, own-trade inventory/cash accounting and unit normalization. No automatic interpretation as midpoint, OFI or aggregate capital inflow. |
| Corollary 2 | Pass, including compact image and inverse regularity | Partial pure-impact flow; quantity and notional controls are linked; coordinate feasibility differs from portfolio/funding admissibility. |
| Proposition 3 | Pass | Bregman impact cost and its local quadratic expansion; signed settlement potential versus nonnegative benchmark-relative excess; convex conjugate on I and link to later face-lift. |
| Proposition 4 | Pass; the same argument extends to share resource distance | Both metrics and liquidity-dependent line elements. Gross resources distinguished from economic cost and capital requirements; monotone minimizers need not pick a unique execution schedule. |
| Proposition 5 | Pass in the specified continuum and tick approximation | Invariant one-sided truncated-book family, finite-order marginal price/curvature and distinction from VWAP/midpoint; mechanical execution-price formation. |
| Proposition 6 | Pass for common unit-response C1 coordinate and common admissible inputs | Rename for exact quantity-normalized closure. Separate response and admissible-domain closure; equal-price/different-depth and equal-initial-depth/different-shape counterexamples. |
| AFS comparison | Pass on positive-price admissible execution states | See source crosswalk below; distinguish depletion state, actual executions, resilience, reference moves, and collapsed-spread auxiliary optimization. |

## Primary source crosswalk

Alfonsi, Fruth and Schied, Quantitative Finance 10(2), 143–157 (2010), DOI 10.1080/14697680802595700. Checked HTML of arXiv:0708.1756v3 (last revised 3 Feb 2010; manuscript dated 20 Nov 2009): https://arxiv.org/html/0708.1756v3 .

- Section 2 Eqs. (1)–(5): ask matching, signed cumulative depth and inverse. Eq. (9): bid matching. Section 3 Eqs. (11)–(12): exact signed order settlement.
- Eqs. (6), (7), (10): quantity or displacement recovery, not an assertion that gross traded notional is dissipated cash. GPC continuous finite-variation versions follow from chain rule; original AFS orders are discrete blocks. Hold the reference during each block and retain side-specific states.
- Eq. (14): unlimited depth is a standing condition of subsequent AFS optimization. GPC only requires admissible positive prices and may have finite resource endpoints. The AFS reference can be Bachelier, so the identification is restricted to positive prices. The counterexample shape now uses c exp(max(z,0)/h), preserving its positive-side sweep formula while satisfying both unlimited-depth tails.
- Appendix A Eqs. (35)–(40): the collapsed-spread signed auxiliary model is a cost lower bound with equality along the all-buy optimal strategy, not general pathwise two-sided equivalence.
- Appendix B Eqs. (45)–(48): the excess potential H(E^{-1}(e)) coincides with the established AFS G function and derivative E^{-1}. This is prior work, not a new mathematical priority claim.

## Integration and remaining review

The only strengthened numbered statement in this pass is Proposition 4 (parallel share metric, proved by the same argument); Proposition 6 is renamed without changing its criterion. Other additions are elementary deductions or economic scope clarifications. Downstream changes are cross-references, abstract and scope alignment; no later theorem assumptions or proofs have been changed. The AFS comparison verifies the identified formulas, not the entire AFS optimal-execution theory. Literature priority for the general framework and diagnostic remains open. The next audit starts at Section 2 / Theorem 7 (cross-impact). The full manuscript still needs a fresh compile and independent review of the remaining mathematics; no publication, main-branch merge or journal submission is authorized.
