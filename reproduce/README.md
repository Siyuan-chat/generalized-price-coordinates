# GPC computational companion

Run from the repository root in a Python 3.12 or 3.13 virtual environment.

    python -m venv .venv
    # Activate the virtual environment using the command for your shell.
    python -m pip install -r reproduce/requirements.txt
    python reproduce/run.py --output results

Do not use Python -O because additional assertions check feasibility.
No input files, network access, random seed, market data or credentials are
needed. The code uses deterministic, synthetic examples. Running it writes
checks.json and seven CSVs. A failed check raises an exception and returns
a nonzero exit status.

| Code suite | Manuscript label / checks | Outputs |
|---|---|---|
| foundations | thm:coordinates, prop:potential, thm:micro-reduction, prop:micro-closure, eq:afs-model1/2 | Symbolic derivatives; independent ODE integration; continuous and discrete matching; split sweeps; midpoint counterexample; recovery comparison; tick_sweep.csv |
| benchmarks | thm:cross-reciprocity, thm:quadratic-execution, prop:loeper-linearization, thm:strict-gap-pricing | Direct frozen-kernel integral and reversal; independent KKT linear system in a deterministic drift example; exact cost gap and symbolic constant-Gamma-gap PDE |
| pricing | thm:mixed-classification, thm:mixed-global, thm:mixed-call, prop:mixed-replication | Principal coefficient, Ito drift cancellation; face-lift tangent equations; explicit heat solution vs independent Gaussian quadrature; scalar inversion; finite-difference PDE residual; smooth payoff Gamma bounds; mixed_call.csv, smooth_gap.csv |
| call_gap | cor:atm-call, eq:atm-call, eq:atm-expansion, eq:lift-benchmark, eq:call-feedback, tab:call-gap | Exact symmetric call and delta, reference-price invariance, Taylor remainder, strike mixture, direct integration of feedback, displayed table precision and the separate unit sweep in call_gap.csv |
| equilibrium | prop:eq-aggregation, thm:eq-normal, thm:eq-integral, thm:eq-scaling, thm:eq-primitive, thm:eq-unique, thm:eq-regular-exist, thm:eq-two-exist | Exact heterogeneous power-law branches; symmetric subcritical/critical/supercritical checks; independent log-domain integral quadrature; finite-cutoff nonlinear BVPs; uniqueness matrix identity; scaling.csv, heterogeneous_bvp.csv, duopoly_bvp.csv |

The finite-cutoff equilibrium BVPs approximate singular-endpoint solutions;
the chosen boundary anchors are synthetic and within the study's small
neighborhood. Numerical convergence is not a proof of the infinite-endpoint
theorems. The checks do not establish the general classification necessity,
stochastic no-arbitrage or replication admissibility, general global
equilibrium, empirical validity or priority. See manuscript proofs.

## Reproducing Section 3.5 (formerly 4.5)

The added table uses the one-year rows of `call_gap.csv` with `alpha >= 0.001`.
The full grid covers three maturities and four positive values of
$c=\alpha=\beta K$. The extra 0.0001 point checks the small-impact limit.
The test compares the value and delta with the general heat-equation
inversion at reference prices 70, 100 and 140. The closed form uses
`log1p` and `expm1` to retain accuracy as the impact coefficients shrink.

The column `BS_lift` integrates calls over the lifted interval. In the
variable $z=\log(k/K)/c$ the mixing weight is $dz/(1+e^{cz})$ on
$[-1,1]$. Subtracting `BS` gives `terminal_adjustment`, then subtracting
`BS_lift` from `covered` gives `feedback`. The field `feedback_pct` uses
the entire covered-minus-BS gap as denominator. The field `excess_pct`
uses the frictionless call value as denominator. The one-share sweep
starts from the strike and only illustrates scale.

The at-the-money rows also contain `ATM_source_integral`, computed directly
from the nonnegative integrand in the feedback identity. The following
change of variables removes endpoint singularities. Put
$V=\nu\sqrt{\tau}$, $v=\nu\sqrt{T-r}=V\sin\theta$ and
$w=\nu\sqrt{r-t}=V\cos\theta$ for $0<\theta<\pi/2$.
With $h=(x-x_0)/v$, let $M_\pm=1+(e^c-1)\mathcal N(v/2\pm h)$.
The log price relative to the strike satisfies

$$
z=\log(S/K)=vh+\log(M_+/M_-),\qquad
J=\partial_h z-v,\qquad D=v/(v+J).
$$

The auxiliary Gaussian log-price density is
$\varphi(z/w+w/2)/w$, with $\varphi$ the standard normal density.
Substituting $dz=(v+J)\,dh$ and $\nu^2|dr|/2=vw\,d\theta$ yields

$$
\int_0^{\pi/2}\int_{\mathbb R}
\frac{K}{c}\frac{e^z}{1+e^z}J^2
\varphi(z/w+w/2)\,dh\,d\theta.
$$

The quadrature uses 64 by 192 Gauss–Legendre nodes with
$|h|\le 18w/(w+v+c)$. A second run uses 40 by 120 nodes and a cutoff
factor of 16. The cutoff is a numerical approximation. Both the grid
comparison and the value-difference check use absolute tolerance 2e-10.
Blank ATM fields denote off-strike rows. The comparison assumes an endowed
initial hedge under the execution convention of Section 3.4 (formerly 4.4).

## Recorded results

The pinned environment used Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and
SymPy 1.14.0. A second run passed with Python 3.13.5, NumPy 2.2.4, SciPy
1.15.3 and SymPy 1.13.3.

- All suites passed with 587 records across 12 symbolic identities,
  569 numerical tolerance checks and 6 auxiliary results, plus seven CSVs.
- Across 36 reference-price comparisons the maximum absolute difference
  from inversion was below 4e-10 for the call and 4e-12 for delta.
  The 12 integrated feedback values agreed with the value differences
  within 5e-14 in both runs.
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

## Figures 2 and 3

Run `python reproduce/figure_data.py --output results/figure_data.json` from the repository root. The TeX figures use these sampled coordinates rounded to eight significant digits. They are monochrome vector plots (PGFPlots 1.18), embedded in the merged manuscript. Figure 2 uses K=S*=100, nu=0.2, tau=1, the symmetric ATM exact value and independent lifted-payoff quadrature, with strike mass and mean checks. The terminal kink inset uses the exact normalized terminal function after affine subtraction. On the first decade of c, terminal-lift and feedback slopes are 1.999999 and 0.999469.

Figure 3 uses synthetic examples with $F=1$ and quasi-linear utilities with valuation losses $A_i(y,x)=a_i x+b_i x^2$. The variable `z` in [figure_data.py](figure_data.py) holds normalized demands $\zeta_i=x_i/y$. In Section 4.1, $z_i=e_i+x_i$ denotes terminal holdings. On the regular branches, $\mathcal D_0=\sum_i\zeta_i^*=1/g_0$.

| Buyers | $a$ | $b$ | $Y$ | $q_b/Y$ | Cutoffs |
|---|---|---|---|---|---|
| 2 | (0.8, 1.4) | (0.3, 0.1) | 0.05 | 0.15 | 180, 240 |
| 3 | (0.7, 1.1, 1.8) | (0.2, 0.4, 0.1) | 0.02 | $1.015\mathcal D_0$ | 165, 190 |
| 4 | (0.7, 1.1, 1.4, 1.8) | (0.2, 0.4, 0.25, 0.1) | 0.02 | $1.015\mathcal D_0$ | 165, 190 |

For two buyers, $q_b=0.0075$. At the finite cutoff in $\log(Y/y)$ the solver imposes $\zeta_1=\zeta_2$. For three and four buyers it sets the linearized stable components of $\zeta-\zeta^*$ to zero at the small-$y$ endpoint. The script checks positive allocations, denominators and derivatives, monotonicity of quantity, differential equation and first-order residuals, boundary residuals and sensitivity to the cutoff. On $100\le L\le150$ the two-buyer secant slope is approximately 0.55000057, against the predicted 0.55. The regular limits for three and four buyers are 0.76752877 and 0.44256611, respectively. Appendix A proves local existence at the infinite endpoint.

## Classical uniqueness, the ATM lift and the two-buyer intercept

Run `python reproduce/check_refinements.py --output results/refinements.json`
after installing the pinned requirements. These checks are separate from the
587 records in `checks.json`.

- For Theorems 11 and 13, SymPy checks the derivative of each objective in the price variable, its value at the minimizing price, and the partial time derivative. The proofs justify passage to the time derivative of the minimum.
- For (63), the script integrates directly over strikes at unit spot and strike using 55 decimal digits. It compares the lift premium divided by $c^2$ with $\varphi(v/2)/(6v)$ for $v\in\{0.08,0.2,0.5\}$ and $c\in\{10^{-3},10^{-4},10^{-5}\}$. Reducing $c$ tenfold reduces the relative error by a factor of about 100. A separate payoff integral checks the expiry formula.
- For Theorem 23, symbolic checks cover the weighted allocation identity, the exact intercept for identical quadratic losses, and the divergent residual for the $C^1$ example. The Figure 3 calculation gives $g-0.55L=6.11776272$ at $L=100$ and $6.11779106$ at $L=150$. Both values refer to finite $L$. Under (78), the proof in Appendix A.5 gives the limit in (79).
