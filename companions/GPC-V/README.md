# Generalized Price Coordinates V

## Stable Exponents of Market Impact

**Working paper, Pass 7 · 17 December 2026** · [Companion papers](../README.md)

| Edition | Manuscript | Source |
| --- | --- | --- |
| Series working paper · 77 pages | [GPC_V_Price_Impact.pdf](GPC_V_Price_Impact.pdf) | [GPC_V_Price_Impact.tex](GPC_V_Price_Impact.tex) |
| Standalone review copy · 77 pages | [Stable_Exponents.pdf](Stable_Exponents.pdf) | [Stable_Exponents.tex](Stable_Exponents.tex) includes the series source |
| Journal build · single byline | [Build and split](#build-and-reproduce) | [Journal.tex](Journal.tex) and [split_journal.py](split_journal.py) |
| Separate research note · 6 pages | [GPC_V_Grid_Tests.pdf](note/GPC_V_Grid_Tests.pdf) | [GPC_V_Grid_Tests.tex](note/GPC_V_Grid_Tests.tex) |

Two auctions trade the same quantity at the same price. Changing the queue order leaves either one or two of the three sellers at target. The next buyer pays twice the premium in the first market. A second experiment holds inventory fixed and changes how much each seller can deliver. The impact power moves from $1/2$ to $1/3$.

### Reading guide

At inventory threshold $p$, count a seller from the point at which she starts to trade until her delivery limit binds. Integrating this fraction gives cumulative supply $D(p)$. When the sellers share a marginal premium schedule, the ratio of the price order to the supply order gives the impact exponent. Table 1 distinguishes powers in a fixed model from expansions with several changing scales. Figure 3 compares price and local elasticity. Figure 4(a) compares three separate controls under their respective hypotheses. Figure 4(b) shows how repricing the same inventories shifts the power from $2/3$ to $1/3$ at $s_D=3/2$.

| Comparison | What to look for | Main results and proofs |
| --- | --- | --- |
| Same quota, different access | A protected fill and a persistent account rank at a fixed reference price leave different numbers of sellers at target. In the protected market with divisible shares the deterministic square-root limit requires $N\sqrt q\to\infty$. | Theorem 3.1, Section 3.2, Appendices A–B |
| Changes in costs, payments and replenishment | Four strict inequalities characterize stability for the current objective. Three perturbations have different finite population requirements. | Proposition 4.1, Theorems 4.2–4.3, Figure 2, Appendices C–D |
| Sellers anticipate a customer | The critical slope for $h(l)=\xi l$ is $a/(b\omega)$. Two limits with the same tangent yield different exponents. A common customer price curve can conceal different preparation costs. | Theorem 5.1, Example 5.2, Proposition 5.3, Tables 2–3, Appendices E–F including Proposition E.1 |
| Sellers anticipate future payments | A contract test determines the response. For $F(l)\sim cl$ with $c>0$, frozen commitments and proportional retention with both resets and carryover, the crossover volume is of order $\beta^2$ as the weight on future costs vanishes. | Theorems 6.1–6.2, Propositions 6.3–6.4, Figures 3–4, Appendix G |
| Who pays for a change in tomorrow's stock? | Change the quote on a given book, then compare a new equilibrium for each size with a replacement order on a fixed positive-volume book. | Propositions 6.5–6.6, Table 4, Appendix L |
| Submission and round trips | The payment bound for an aggregate path and the gain to one trader answer different questions. For one finite sequence of exogenous sealed calls with uniformly bounded monotone schedules, Appendix O gives a martingale test under common information and feasible small trades. | Theorem 7.1, Appendices N–O |
| Finite markets and background orders | With protected fills the signed response resolves the larger of the task and background scales precisely when $N\sqrt{\max(q,\sigma)}\to\infty$. Persistent ranks give distinct conditions in probability and in mean. | Theorem 7.2, Appendix M, Figure 5 |
| Two ways to get a linear region | Match two sizes on each limiting curve. Test the next price by plotting volume per unit of impact against a power of impact. | Theorem 8.1, equation (8.3), Figure 6, Appendix M.1 |
| Participation and duration | The movement of the transition with duration restricts the change in the two amplitudes. Compare all three quantities on a common sample. | Sections 8.3–8.4, equations (8.4)–(8.6) |

### Scope of this revision

The [Pass 7 checks](Pass_7_Checks.md) document the phase diagram, appendix numbering and journal layout. The [Pass 6 closeout](Pass_6_Closeout.md) records the preceding mathematical review. The main text occupies pages 1–37, with the conclusion and proof guide on page 37. The [Pass 5 response](Pass_5_Response.md) and [Pass 4 audit](Pass_4_Audit.md) refer to earlier editions.

Theorem 4.2 on page 13 fixes the weighted allocation family and a current objective. The stationary coefficient formula extends to protected implementations using their own reset probabilities. To transfer the coefficient to finite markets, Appendix C.3 uses the weighted system under (4.3), independent draws from $\Pi$, $n_N\to\infty$, $q\downarrow0$, $N\sqrt q\to\infty$ and zero stationary mass on the boundary of a fresh reset set. For general protected rules it bounds $I_N(q)/\sqrt q$ above and away from zero with high probability.

Page 19 shows how an anticipated customer can make linear impact stable under changes in the delivery limit. Proposition 6.4 on page 26 varies the contract law in a different topology. Appendix K.2 separates the continuous transition coefficient from grid estimates. Proposition N.1 on pages 70–71 specifies conditional support over the entire settlement batch and the requirement to end flat.

Theorem 8.1 on page 34 compares two specified profiles. Appendix M.1 on pages 68–69 shows that a fully restored FIFO market can match a suitably scaled Gaussian response on any prescribed impact interval strictly inside $(0,\kappa)$. With $0<w<1$ and $F(l)\sim cl$, $c>0$, the match cannot hold on a neighborhood of zero in that FIFO class. Section 8.2 identifies the assumptions needed to interpret zero fills among restored accounts.

To apply the Gaussian comparison at several fixed positive ratios $q_i/\sigma$ on the same protected book, the finite market must resolve the background scale. Section 8.2 gives a sequence with $q_i/\sigma=i$ and $N\sqrt{\sigma}\to0$ on which the spread dominates every size. Even in the exact limiting families, there is no uniform lower bound on the separation in noisy data.

Theorem 8.1 compares two exact limiting profiles with a common known exponent, a fixed origin and two free scales each. One adds a linear term to power supply. The other averages a signed power over a Gaussian imbalance. For $1/3\le\delta<1$, any three distinct positive sizes separate the profiles. For $0<\delta<1/3$, four are required in the worst case. In price coordinates the first curve is affine. The second departs from its intercept like $t^{2\delta/(1-\delta)}$, where $t=y^{1/\delta-1}$ and $y$ is impact. The exponent crosses one at $\delta=1/3$. Appendix M.1 proves the global curvature result, including equality.

The duration comparison in Section 8.4 uses published estimates. A participation transition proportional to $T^{-1/2}$ and a square-root tail imply a gap of $0.25$ between duration exponents under a common profile. The reported US central estimates give $0.49$. This discrepancy applies to any common shape with the stated tails and a fixed transition point in scaled units, regardless of sign dependence. Different measurement conventions and finite fitting ranges limit this comparison. The calculations below use synthetic orders.

The scale $q_\theta$ in Section 3.2 is the upper end of the exact square-root range in a fully restored uniform market. In the separate continuation experiment of Proposition 6.3, let $q,\beta\downarrow0$ under the stated positive task density and proportional contract assumptions. The linear and square-root estimates apply for $q/q_\beta\to0$ and $q/q_\beta\to\infty$, respectively. At a finite positive limiting ratio both supply terms matter. Changing the task law to $F(l)=l^2$ gives a transition of order $\beta^3$ on page 26.

All editions share the same mathematical source. The series version retains the research credits to GPT-6.3 Astra and Siyuan Ye. The standalone preview uses a single human byline and discloses the AI contribution after the appendices. It is a private review copy.

### Build and reproduce

The source embeds the bibliography and all six figures. The frozen PDFs use pdfTeX 1.40.26 with SOURCE_DATE_EPOCH=1797494400 and FORCE_SOURCE_DATE=1. Exact bytes can depend on the TeX installation. Use pdfLaTeX, BibTeX, Latin Modern, microtype, AMS, booktabs, tabularx, capt-of, TikZ and PGFPlots 1.18 or newer. Run from this directory in a fresh build folder.

~~~sh
set -eu
out=$(mktemp -d)
cp GPC_V_Price_Impact.tex Stable_Exponents.tex Journal.tex note/GPC_V_Grid_Tests.tex "$out/"
(
  cd "$out"
  for stem in GPC_V_Price_Impact Stable_Exponents Journal GPC_V_Grid_Tests
  do
    pdflatex -halt-on-error "$stem.tex"
    bibtex "$stem"
    pdflatex -halt-on-error "$stem.tex"
    pdflatex -halt-on-error "$stem.tex"
  done
)
printf 'Built in %s\n' "$out"
~~~

The default series edition retains both research credits. Compile [Journal.tex](Journal.tex) to activate the journal switch, or change the preamble setting to `\journalsubmissiontrue` directly. The journal edition uses Siyuan Ye as sole author in the byline and PDF metadata. It describes the assistance of GPT-6.3 Astra in the acknowledgments and places Appendices H–O on their own pages. The journal build has 78 pages because of those two page boundaries.

For separate PDFs, install pypdf (tested with 6.21.4) and run the following command after the build above.

~~~sh
python3 -B split_journal.py "$out/Journal.pdf" --out "$out/submission"
~~~

Keep both output files together with their original names. The manuscript retains the original page labels 1–53 and 76–78. The online supplement contains pages 54–75. The splitter preserves internal targets and uses relative PDF links across files. Some viewers disable links between local PDFs. The combined journal PDF keeps all destinations in one file.

[check_r1.py](check_r1.py) uses only the Python standard library. It checks the sufficient bounds for two sets of parameters and compares the elasticity with centered differences of a numerical inverse of the two-term depth. This checks arithmetic in the limiting formula. The market simulations are separate. [make_figures.py](make_figures.py) reproduces Figures 2, 5 and 6. Figures 1, 3 and 4 use analytic formulas and the event sequence directly in TeX.

[check_pass2.py](check_pass2.py) checks the opening cubic volume, the residual quota at six pro rata shares, and the powers and coefficient ratio in Table 4. For the four vanishing caps in Table 3 it iterates the seller's first-order condition and cumulative customer supply using NumPy. Funding tasks and order sizes are uniform, with maximum customer size $10^{-5}$. The impact powers enter only after the iteration, for comparison. The calculation uses two logarithmic grids and a price secant from $10^{-38}$ to $10^{-27}$ to isolate the mathematical limit. These synthetic scales have no empirical calibration.

[check_pass3.py](check_pass3.py) uses NumPy and SciPy. It tests the quote interval with a spread, verifies 190 order-grid identities by rational arithmetic and integrates the Gaussian response independently of the figure code. Matching the endpoints $q=1/4,4$ in Figure 6 gives impacts of 1.344161 and 1.213595 at $q=2$. At $\delta=1/4$ the script constructs a three-size match at $q=1/4,2,4$ by solving for a horizontal rescaling of the average. It also checks the duration identity. These computations illustrate the analytical proof.

[check_pass4.py](check_pass4.py) uses SymPy (tested with 1.14.0). It verifies both curvature identities, the fourth-order term at the cutoff, the example of a market dominated by the spread, the signs for fractional and whole lots, two size regimes under a common daily clock and the eight rows of Table 5. Include SymPy in the environment for this check.

[check_pass5.py](check_pass5.py) adapts the referee checks and uses only the standard library. The cash-law moment recursion encloses $A_0$ by outward rounding. The script also checks the two price profiles, the three-size match at one quarter, settlement support, second-round quota slack, moving-market slopes, quadratic funding tasks and the no-background replication of a Gaussian response.

[check_pass6.py](check_pass6.py) adapts the second review's independent calculations. It checks transition values and elasticities, recovers 132 prices by adaptive integration and inversion, and compares both volume expansions at the origin. A seeded experiment varies the starting shortage under state-dependent weights outside the family of Theorem 4.2. The [closeout](Pass_6_Closeout.md) gives the argument behind that experiment.

For numerical reproduction, the reference environment used Python 3.12 with the [recorded packages](phase7/requirements.txt). The following commands run the archived comparisons in temporary storage, reproduce the joint market and compare all three regenerated figures with the paper.

~~~sh
set -eu
out=$(mktemp -d)
python3 -B check_r1.py
python3 -B check_pass2.py
python3 -B check_pass3.py
python3 -B check_pass4.py
python3 -B check_pass5.py
python3 -B check_pass6.py
python3 -B research/replay_26.py > "$out/replay.txt"
grep ' MATCH ' "$out/replay.txt"
diff -u research/replay-26.txt "$out/replay.txt"
OPENBLAS_NUM_THREADS=1 python3 -B research/bridge_26.py > "$out/joint.txt"
diff -u research/checks-26.txt "$out/joint.txt"
python3 -B make_figures.py --check
~~~

The reference run matched all 11 files in [replay-26.txt](research/replay-26.txt). The four market comparisons in [checks-26.txt](research/checks-26.txt) use the same shocks and quota. Small differences in printed digits may depend on the numerical libraries. Use the analytical results for the limiting powers.

## Research archive

The material below documents the development of the paper. The earlier drafts have their own section and theorem numbers. The integrated manuscript above incorporates the [closing audit](research/26-closing-audit.md) and supersedes the separate research drafts for citation.

[GPC_V_Impact.pdf](research/GPC_V_Impact.pdf) · [TeX](research/GPC_V_Impact.tex) · [Figure source](research/priority.pdf) · [Audit of assumptions and proofs](research/19-audit.md) · [Reproduction](research/verify_close.py)

[Contribution and prior work](research/21-contribution-and-novelty.md) · [Market evidence and protocol bounds](research/20-empirical-implications.md) · [Figure data comparisons](research/impact-comparison.csv) · [Numerical checks](research/compare_impact.py)

**Closing audit.** [GPC_V_Audit.pdf](research/GPC_V_Audit.pdf) · [TeX](research/GPC_V_Audit.tex) · [Research note 26 and corrections](research/26-closing-audit.md) · [Input versions](research/inputs-26.txt) · [Replay](research/replay_26.py) · [Replay output](research/replay-26.txt) · [New checks](research/bridge_26.py) · [Output](research/checks-26.txt)

The audit compares the hypotheses in the three manuscripts at 6fedeb9. Proposition 1 solves a fully restored population market with binding quotas, anticipated customer orders and sealed discretionary submissions. Under the same task-based quoting limit the two priority rules give square-root and linear impact. When quoting depends only on inventory, both give linear impact. Proposition 2 distinguishes four price experiments on one replenishment law. Proposition 3 shows why a boundary condition in Appendix D matters. The frozen manuscripts remain unchanged.

**Recurring orders and round trips.** [GPC_V_J.pdf](research/GPC_V_J.pdf) · [TeX](research/GPC_V_J.tex) · [Research note 25](research/25-round-trips.md) · [Figure](research/j-impact.pdf) · [Results](research/checks-j.txt)

Theorem J gives a profitable timing counterexample on a persistent serial book and an expected round-trip cost bound for irrevocable quantities in sealed calls. Suppliers anticipate customer arrivals in both competitive models. Section 3 holds the task and customer laws fixed and varies the quoting limit. Section 4 carries customer fills into the next inventory decision. Changing the recurring volume and probing a fixed prepared book can give different exponents. Section 5 states the separate settlement-risk assumption for a cash-arbitrage result across mandated roles. Section 6 gives exact tests for public price curves and finite feedback trees. Note 25 includes the reproduction commands.

[Call equilibrium](research/verify_j.py) · [Inventory carry](research/carry_j.py) · [Cash ledger](research/ledger_j.py) · [Feedback trees](research/j_tree.py) · [Plot source](research/plot_j.py)

**Intertemporal choice.** [GPC_V_GH.pdf](research/GPC_V_GH.pdf) · [TeX](research/GPC_V_GH.tex) · [Research note 24](research/24-dynamic-choice.md) · [Audit 23](research/23-audit.md) · [Figure](research/gh-impact.pdf) · [Plot source](research/plot_gh.py) · [Numerical checks](research/verify_gh.py) · [Output](research/checks-gh.txt)

Theorem G solves discounted preparation under pro rata allocation. Theorem H gives a test in terms of the expected shortage left by a replenishment contract. With positive discount weight and opportunities for full replenishment, the frozen response has a square-root leading term exactly when expected residual shortage divided by squared initial shortage has a finite limit, under the task and cost regularity in the supplement. A one-off clearing that charges future inventory costs can give a different exponent on the same inventory distribution. See note 24 for reproduction.

**Earlier finite-market draft.** Theorem 3 compares two allocations under identical cash and replenishment shocks. It derives the distribution of inventory near target, the coefficient of the next competitive price response and the finite-account transition. Theorem 5 follows those prices into a signed average. The participants have mirrored assignments, and the measurement window freezes earlier mandates. Appendix A gives a sufficient restriction on underreporting for the two queue rules.

**Stability and finite markets.** [Research note 22](research/22-stability.md) · [Transition figure](research/stability.pdf) · [Plot source](research/plot_stability.py) · [Checks](research/verify_stability.py) · [Results](research/checks-stability.txt)

Theorem S characterizes the interior of the square-root region for weighted allocation with independent cash and replenishment shocks. The result depends on measuring offered capacity, including unused headroom, and controlling the density of small tasks and the slopes of marginal costs. Section 5.2 gives stable one-third and two-thirds examples under restricted changes and two converse tests using the lower tails of inventory shortfalls and financing curvature. Theorem W shows exactly when independent finite accounts resolve three transitions. Stability of an exponent does not establish which contracts a market will adopt.

From the research directory, use Python 3 with NumPy, SciPy and Matplotlib for the new checks. Build the paper there with pdfLaTeX using the two included figure PDFs.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B verify_stability.py
python3 -B plot_stability.py
for pass in 1 2 3; do pdflatex -interaction=nonstopmode -halt-on-error GPC_V_Impact.tex; done
~~~

**Applications.** Section 8 distinguishes observed Paris auction responses from a protocol restriction for Uniswap v3. Proposition 7 covers four fully executed one-step swaps from a common state. Appendix C checks the two rounding directions. Section 9 uses published Tokyo and US figure coordinates for a descriptive comparison of three curves. None of these exercises identifies the inventory mechanism on a particular exchange.

**Earlier work.** [Read the 26-page synthesis](phase7/GPC_Synthesis.pdf) · [TeX](phase7/GPC_Synthesis.tex) · [Source bundle](phase7/GPC_Synthesis_source.zip) · [Reproduction](phase7/README.md) · [Series](../README.md)

The starting experiment is a competitive re-clearing with a frozen inventory plan. How much can a buyer obtain for a given increase in the marginal price? The answer depends on how many accounts become sellers and how much each can deliver. The inverse of that quantity schedule gives price impact from the initial ask. The sell-side experiment starts from the initial bid.

The archived synthesis writes the relative quantity schedule as Φ with a side and state subscript. In the notation of [GPC I](../../README.md) this is a normalized increment of the **share coordinate Ψ**. GPC I reserves Φ for notional. The auction payment and a sweep integral generally differ. Monetary prices in local examples may be shifted by a common positive constant.

### Guide to the earlier drafts

| Stage | Note | Role |
| --- | --- | --- |
| 01 | [Discrete behavior](phase1/GPC_Behavior_Phase_I.pdf) · [interactive HTML](phase1/GPC_Behavior_Phase_I.html) | Wealth, inventory and the unit of observation |
| 02 | [Finite market](phase2/GPC_Finite_Market.pdf) | Two roles, clearing, allocation and settlement |
| 03 | [Recovery](phase3/GPC_Recovery.pdf) | Ordinary flow and evolving inventory |
| 04 | [Theorems I, II and IV](phase4/GPC_Theorems.pdf) | Account response, inversion, finite-size benchmark |
| 05 | [Theorem III](phase5/GPC_Identification.pdf) | Partial identification, order data and auction evidence |
| 06 | [Theorems V and VI](phase6/GPC_Alignment.pdf) | Competitive alignment and recovery |
| 07 | [Synthesis and audit](phase7/GPC_Synthesis.pdf) | Common model, corrected interfaces, counterexamples and proposed paper structure |

For the archived model, start with 07, pp. 3–4, 8 and 19–21. Page 8 identifies a conditional equivalence. In the locally linear supply model the weighted activation law already selects the exponent. Pages 20–21 vary the inventory fraction and separate a statement for almost every fraction from the special case of one half. The frozen response, a trading trajectory and a distributional tail are separate objects.

Pages 22–24 distinguish public experimental evidence from synthetic checks. The theory assumes price taking, fixed private exposures, and specified updating opportunities. The archive does not establish those hypotheses for actual metaorders. The early models below explore different markets. Their assumptions must be checked separately.

### Analytical scope of the earlier drafts

[18 · Which impact exponents can trading rules exclude?](research/18-rule-exclusion.md) proves Theorem F for individual states and common-weight averages. [18a · Share coordinates and integer depth](research/18a-depth.md) gives a feasibility test for one book over a volume grid. [18b · Trading rules](research/18b-applications.md) derives price restrictions and the minimum dispersion of crossing probabilities needed to explain a power law in a two-price auction. [18c · Concentrated liquidity](research/18c-v3.md) compares two integer pool states over a full doubling window. [18d · Order flow](research/18d-averaging.md) gives sharp bounds for the signed response in E under specified background flow. [Figure](research/f-windows.png) · [Checks](research/18-checks.md)

[17 · From inventory to signed impact](research/17-signed-impact.md) derives the conditional mean over an execution window, including one-unit tasks and finite books. [17a · Two-sided clearing](research/17a-market.md) constructs the trading path and gives a linear counterexample when previously acquired inventory can be resold. [17b · Observable windows](research/17b-windows.md) relates the matching fraction, ordinary flow and the observation clock. [17c · Fixed replenishment](research/17c-fixed.md) covers a response without a positive power exponent. [Evidence and checks](research/17-checks.md) compare candidate exponents using digitized Tokyo and US figures and distinguish conditional agreement from identification. [Figure](research/e-windows.png) · [Results](research/bins-e.csv)

[15 · Matching and the next clearing](research/15-matching.md) gives separate necessary and sufficient tests for a common equilibrium allocation and for agreement of supply near the best ask. [15a · Hybrid priority](research/15a-priority.md) solves a two-stage queue with residual pro rata allocation and identifies the exact quantity window in a uniform example.

[16 · Repeated clearing and inventory](research/16-inventory.md) proves convergence under two replenishment mechanisms and characterizes the square-root coefficient in the resulting stationary markets. [16a · Boundary cases](research/16a-boundaries.md) holds mean turnover and shortage fixed across three markets with different impact laws. [16b · Limits of the rules alone](research/16b-rule-limits.md) separates direct price restrictions from the effects of inventory. [Checks](research/16-checks.md) include the [analytic figure](research/cd-windows.png) and reproducible finite examples.

[14 · Cash needs and optimal orders](research/14-cash-and-orders.md) derives the small-order distribution and solves the first auction with strategic quantities. A family of weighted rules changes submitted orders while preserving equilibrium fills. [14b · Private information](research/14b-private.md) extends the leading impact coefficient to independent private types. [14c · Anticipation](research/14c-anticipation.md) studies a separate complete-information game in which traders can wait for a second clearing. [Checks](research/14-checks.md) cover unilateral deviations, finite-market effects and the limiting price equations.

[13 · Research plan](research/13-classification-plan.md) separates rule-based limits, the next clearing after a rationed trade, and the signed average over a trading window. [13a · Attainable exponents](research/13a-allocation.md) proves a conditional interval for a two-round experiment, including the effect of splitting orders and the converse for proportional allocation. The first-round orders are held fixed across rules.

[11 · Net order flow and observed impact](research/11-net-flow.md) derives the linear and square-root regimes from a finite grid of quoting accounts and independent background trades. It compares the resulting curve with published bins and separates the role of the trading clock from the exponent of individual supply.

[12 · Rule-based exclusions](research/12-market-rules.md) gives a uniform doubling bound for a constant-product pool, a lock condition observable before the Hong Kong closing auction, and fixed-price comparisons in Tokyo and Taiwan. A pair of books under the same Tokyo auction rule shows the limit of predictions based on priority alone.

The project targets conditional analytic predictions and compatibility with published evidence. New parent-order records are outside the current scope. The data requirements below describe what a separate identification study would need.

### Earlier questions and working notes

The following notes are separate from the dated synthesis. Each specifies its own experiment and assumptions. The three results do not establish a dynamic strategic equilibrium.

| Question | Development | Remaining gap |
| --- | --- | --- |
| [08 · Repeated execution](research/08-execution.md) | Derive the terminal price scale from inventory depletion and the remaining plan deviation. Two schedules with the same endpoints give different critical coefficients. | Transfer to observed midquotes and relax common updating. |
| [09 · Behavioral identification](research/09-identification.md) | Invert three marginal price thresholds, reserve a fourth for testing, and revisit a single-unit auction panel. | Obtain multi-quantity responses and plan histories independently of aggregate impact. |
| [10 · Strategic pricing and arrival](research/10-incentives.md) | Compare two auction payment rules and construct an optimal stopping counterexample. | Endogenize learning and future quotes in the repeated game. |

[Checks and data instructions](research/README.md) · [Execution results](research/execution.csv) · [Behavioral results](research/panel.csv)

### Earlier research notes

| Question | Manuscript | Source and checks |
| --- | --- | --- |
| Entry in a static auction | [Buyer entry](history/GPC_Square_Root_Entry.pdf) | [TeX](history/GPC_Square_Root_Entry.tex) |
| Inventory adjustment | [Inventory bands](history/GPC_Inventory_Bands.pdf) | [ZIP](history/GPC_Inventory_Bands_source.zip) |
| Quote revisions | [Revision clocks](history/GPC_Revision_Clocks.pdf) | [ZIP](history/GPC_Revision_Clocks_source.zip) |
| Strategic demand | [Impact extensions](history/GPC_Impact_Extensions.pdf) | [ZIP](history/GPC_Impact_Extensions_source.zip) |
| Competitive selection | [Selection boundary](history/GPC_Selection_Boundary.pdf) | [ZIP](history/GPC_Selection_Boundary_source.zip) |
| Robustness across models | [Universality](history/GPC_Universality.pdf) | [ZIP](history/GPC_Universality_source.zip) |
| Liquidity near the boundary | [Boundary flow](history/GPC_Boundary_Flow.pdf) | [ZIP](history/GPC_Boundary_Flow_source.zip) |
| Participation | [Dealer entry](history/GPC_Dealer_Entry.pdf) | [ZIP](history/GPC_Dealer_Entry_source.zip) |
| Inventory technology | [Inventory choice](history/GPC_Inventory_Choice.pdf) | [ZIP](history/GPC_Inventory_Choice_source.zip) |
| Ordinary trading | [Flow and crossover](history/GPC_Flow_and_Crossover.pdf) | [ZIP](history/GPC_Flow_and_Crossover_source.zip) |
| Tokyo and US figures | [Digitized crossover evidence](history/GPC_Crossover_Test_ZH.pdf) | [ZIP](history/GPC_Crossover_Test_reproduction.zip) |
| Scale bounds | [Finite band](history/GPC_Finite_Band.pdf) | [ZIP](history/GPC_Finite_Band_source.zip) |
| Allocation within price | [Priority](history/GPC_Priority.pdf) | [ZIP](history/GPC_Priority_source.zip) |
| Capital and participation | [Wealth](history/GPC_Wealth.pdf) | [ZIP](history/GPC_Wealth_source.zip) |
| Independent observations | [Kinetic description](history/GPC_Kinetic.pdf) | [ZIP](history/GPC_Kinetic_source.zip) |

### Reproducing the earlier research notes

From this directory run the commands below. Install the packages in [requirements.txt](phase7/requirements.txt) for numerical reproduction. The optional experiment can be repeated using a pinned external CSV as described in [07](phase7/README.md).

~~~sh
sha256sum -c archive.sha256
sha256sum -c phase7/input_hashes.txt
python3 -B phase7/reproduce.py
~~~

The [audit input](upload/GPC_Alignment.pdf) and the compiled copy under 06 have the same extracted text and different byte hashes. Both are retained for traceability. The archive manifest covers the original research files. The working notes are subject to independent review. These historical checks concern the archive only.
