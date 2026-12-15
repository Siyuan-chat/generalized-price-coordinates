# Figures and style pass — 2026-12-15

Baseline: e293d21521b52115d3f47f44946c2933d286f937. This author-review revision follows the supplied Gemini writing review. It does not change theorem assumptions, numbered results, proofs or Table 2 numerical values.

- Figure 2: physical face-lift with a locally resolved transformed kink; log-log comparison computed from the exact ATM value and strike-mixture quadrature. The fitted first-decade slopes are 0.999469 (feedback) and 1.999999 (lift). Coordinates are embedded, not linked to external images.
- Figure 3: integer-buyer scaling regimes and heterogeneous numerical inverse depths. The nonlinear valuation-loss branches were computed by finite-cutoff collocation (SciPy solve_bvp), not literal shooting. Both cutoff and residual checks were performed. The final duopoly secant slope is 0.55000057 versus the analytic coefficient 0.55; the unshifted dashed line is a leading asymptotic term, not a finite-range fit. The regular-branch inset uses computed values and the analytic limits 0.76752877, 0.44256611. See reproduce/figure_data.py and reproduce/README.md for parameters and checks.
- The two new figure environments were locally compiled and visually inspected as standalone article excerpts; the final integrated manuscript still requires a full build. The optional foundational illustration is deferred to keep the current document concise.
- All eight targeted defensive passages are rewritten or removed; substantive assumptions remain. In particular, attainment requires the correct admissible inventory class, exact-flow SDEs retain their chosen modeling status, and equilibrium verification is restricted to feasible in-band deviations.
- The author-fixed title has no subtitle. Keep ritter2026 in the shared research bibliography for the excluded sharp-threshold section; omit it from the standalone export's embedded bibliography.

This is a presentation pass. Mathematical audit of Sections 2–5 and Appendix A, originality checking and release approval remain outstanding.
