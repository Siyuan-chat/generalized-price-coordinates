# GPC computational companion

Run from the repository root using Python 3.13 (tested 3.13.5):

    python -m venv .venv
    # Activate the virtual environment using the command for your shell.
    python -m pip install -r reproduce/requirements.txt
    python reproduce/run.py --output results

Do not use Python -O because additional assertions check feasibility.
No input files, network access, random seed, market data or credentials are
needed. The code is deterministic and uses normalized synthetic parameters,
not fitted market parameters. Re-running writes checks.json and six CSVs;
a failed check raises an exception and returns a nonzero exit status.

| Code suite | Manuscript label / checks | Outputs |
|---|---|---|
| foundations | thm:coordinates, prop:potential, thm:micro-reduction, prop:micro-closure, eq:afs-model1/2 | Symbolic derivatives; independent ODE integration; continuous and discrete matching; split sweeps; midpoint counterexample; recovery comparison; tick_sweep.csv |
| benchmarks | thm:cross-reciprocity, thm:quadratic-execution, prop:loeper-linearization, thm:strict-gap-pricing | Direct frozen-kernel integral and reversal; independent KKT linear system in a deterministic drift example; exact cost gap and symbolic constant-Gamma-gap PDE |
| pricing | thm:mixed-classification, thm:mixed-global, thm:mixed-call, prop:mixed-replication | Principal coefficient, Ito drift cancellation; face-lift tangent equations; explicit heat solution vs independent Gaussian quadrature; scalar inversion; finite-difference PDE residual; smooth payoff Gamma bounds; mixed_call.csv, smooth_gap.csv |
| equilibrium | prop:eq-aggregation, thm:eq-normal, thm:eq-integral, thm:eq-scaling, thm:eq-primitive, thm:eq-unique, thm:eq-regular-exist, thm:eq-two-exist | Exact heterogeneous power-law branches; symmetric subcritical/critical/supercritical checks; independent log-domain integral quadrature; finite-cutoff nonlinear BVPs; uniqueness matrix identity; scaling.csv, heterogeneous_bvp.csv, duopoly_bvp.csv |

The finite-cutoff equilibrium BVPs approximate singular-endpoint solutions;
the chosen boundary anchors are synthetic and within the study's small
neighborhood. Numerical convergence is not a proof of the infinite-endpoint
theorems. The checks do not establish the general classification necessity,
stochastic no-arbitrage or replication admissibility, general global
equilibrium, empirical validity or priority. See manuscript proofs.

Recorded baseline (Python 3.13.5):
- 420 records: 9 symbolic identities, 405 numerical tolerance checks, and
  6 auxiliary results; six CSV tables. All suites passed.
- Call face-lift [90.4837418036, 110.5170918076]; covered values at
  S=80,100,120, tau=1: 2.4342143834, 10.4421008630, 24.0003864938.
- Across the tested call grid maximum absolute PDE residual 5.87e-6;
  maximum absolute heat quadrature discrepancy 4.45e-16.
- Maximum relative integral discrepancy 4.23e-15; heterogeneous BVP ODE
  residual 1.98e-9; maximum power-law FOC discrepancy 4.78e-15.
- The previously existing tests/check_sharp_constants.py concerns the
  archived sharp-friction work and is deliberately not part of this runner.

Software versions are pinned to the executed environment. On a different
platform small floating-point discrepancies are expected. Use the tolerances
in checks.json, not bitwise equality of floating-point CSVs.
