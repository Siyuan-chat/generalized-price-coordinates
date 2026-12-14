# Methodology revision — 2026-12-15

Source: 012dc47db7ddd13c4065748b0568637145f439b0. This is an editorial/structural revision, not a new mathematical release.

- The protocol consists of rectification, potentialization/duality and normal-form separation. These are complementary operations, not a universal theorem or a mandatory sequence for every model.
- Former Sections 1–2 are combined; the elementary coordinate and fixed-shape statements are propositions with stable labels and the shared counter. Proofs, domains, finite orders, AFS identities and closure obstructions are retained.
- All three classical benchmarks and their proofs are retained. The monochrome TikZ schematic represents principal proof routes only and explicitly limits the shared conclusions to the overlapping assumptions.
- The forward/inverse distinction connects exact pricing and endogenous clearing without equating a dynamic execution potential with uniform-price settlement. The symmetric ATM call, small-impact expansion, feedback decomposition and numerical entries are retained from 012dc47.
- The manuscript states scope and mathematical assumptions; pending proof and priority work is recorded here and in REVIEW_GUIDE.md. No first-in-literature claim is certified by this revision.
- The cross-impact kernel note is an exact positive channel rescaling. The equilibrium anchor illustration is conditional on feasibility and interiority; it is not a new existence result.

## Unresolved review / release gates

1. Fresh complete LaTeX and BibTeX build, cross-references and visual inspection of the new table and diagram; baseline build results do not certify this revision.
2. Independent audit of every proof, notably the local-jet necessity and Gamma-gap reconstruction, exact-flow/covered replication and terminal integrability, heterogeneous scaling and Appendix A. In particular the proposal to weaken Proposition 14's maturity smoothness assumptions and the distinction between pathwise square integrability and expectation-level square integrability require proof review; no assumptions have been relaxed.
3. Verify the external-innovation/own-order ordering and compare the exact-flow stochastic convention with Bouchard–Loeper–Zou and other execution/settlement models. The existing Taylor argument is retained; no new discrete-to-continuous convergence theorem is claimed.
4. Complete theorem-by-theorem priority review, including general contact transformations, Becherer–Bilarev, supply-function equilibria and the recent preprints. Confirm bibliographic versions before release.
5. No journal target, publication or license is selected by this revision. Repository remains private.

Section map: old 1–2 → new 1; old 3 → new 2; old 4 → new 3; old 5 → new 4; old 6 → new 5. Stable theorem labels/counters are unchanged. The introductory overview is Table 1; the numerical call comparison is Table 2.
