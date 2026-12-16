# GPC5 · When Does Matching Produce Square-Root Price Impact?

**Internal research project · GPC V · 16 December 2026**

[GPC_V_Impact.pdf](research/GPC_V_Impact.pdf) · [TeX](research/GPC_V_Impact.tex) · [Figure source](research/priority.pdf) · [Audit of assumptions and proofs](research/19-audit.md) · [Reproduction](research/verify_close.py)

[Contribution and prior work](research/21-contribution-and-novelty.md) · [Market evidence and protocol bounds](research/20-empirical-implications.md) · [Figure data comparisons](research/impact-comparison.csv) · [Numerical checks](research/compare_impact.py)

**Closing audit.** [GPC_V_Audit.pdf](research/GPC_V_Audit.pdf) · [TeX](research/GPC_V_Audit.tex) · [Research note 26 and corrections](research/26-closing-audit.md) · [Input versions](research/inputs-26.txt) · [Replay](research/replay_26.py) · [Replay output](research/replay-26.txt) · [New checks](research/bridge_26.py) · [Output](research/checks-26.txt)

The audit compares the hypotheses in the three manuscripts at 6fedeb9. Proposition 1 solves a fully restored population market with binding quotas, anticipated customer orders and sealed discretionary submissions. Under the same task-based quoting limit the two priority rules give square-root and linear impact. When quoting depends only on inventory, both give linear impact. Proposition 2 distinguishes four price experiments on one replenishment law. Proposition 3 shows why a boundary condition in Appendix D matters. The frozen manuscripts remain unchanged.

**Recurring orders and round trips.** [GPC_V_J.pdf](research/GPC_V_J.pdf) · [TeX](research/GPC_V_J.tex) · [Research note 25](research/25-round-trips.md) · [Figure](research/j-impact.pdf) · [Results](research/checks-j.txt)

Theorem J gives a profitable timing counterexample on a persistent serial book and an expected round-trip cost bound for irrevocable quantities in sealed calls. Suppliers anticipate customer arrivals in both competitive models. Section 3 holds the task and customer laws fixed and varies the quoting limit. Section 4 carries customer fills into the next inventory decision. Changing the recurring volume and probing a fixed prepared book can give different exponents. Section 5 states the separate settlement-risk assumption for a cash-arbitrage result across mandated roles. Section 6 gives exact tests for public price curves and finite feedback trees. Note 25 includes the reproduction commands.

[Call equilibrium](research/verify_j.py) · [Inventory carry](research/carry_j.py) · [Cash ledger](research/ledger_j.py) · [Feedback trees](research/j_tree.py) · [Plot source](research/plot_j.py)

**Intertemporal choice.** [GPC_V_GH.pdf](research/GPC_V_GH.pdf) · [TeX](research/GPC_V_GH.tex) · [Research note 24](research/24-dynamic-choice.md) · [Audit 23](research/23-audit.md) · [Figure](research/gh-impact.pdf) · [Plot source](research/plot_gh.py) · [Numerical checks](research/verify_gh.py) · [Output](research/checks-gh.txt)

Theorem G solves discounted preparation under pro rata allocation. Theorem H gives a test in terms of the expected shortage left by a replenishment contract. With positive discount weight and opportunities for full replenishment, the frozen response has a square-root leading term exactly when expected residual shortage divided by squared initial shortage has a finite limit, under the task and cost regularity in the supplement. A one-off clearing that charges future inventory costs can give a different exponent on the same inventory distribution. The main paper below retains its current-period objectives. See note 24 for reproduction.

**Current draft.** Theorem 3 compares two allocations under identical cash and replenishment shocks. It derives the distribution of inventory near target, the coefficient of the next competitive price response and the finite-account transition. Theorem 5 follows those prices into a signed average. The participants have mirrored assignments, and the measurement window freezes earlier mandates. Appendix A gives a sufficient restriction on underreporting for the two queue rules.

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

## Reading guide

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

## Analytical scope

[18 · Which impact exponents can trading rules exclude?](research/18-rule-exclusion.md) proves Theorem F for individual states and common-weight averages. [18a · Share coordinates and integer depth](research/18a-depth.md) gives a feasibility test for one book over a volume grid. [18b · Trading rules](research/18b-applications.md) derives price restrictions and the minimum dispersion of crossing probabilities needed to explain a power law in a two-price auction. [18c · Concentrated liquidity](research/18c-v3.md) compares two integer pool states over a full doubling window. [18d · Order flow](research/18d-averaging.md) gives sharp bounds for the signed response in E under specified background flow. [Figure](research/f-windows.png) · [Checks](research/18-checks.md)

[17 · From inventory to signed impact](research/17-signed-impact.md) derives the conditional mean over an execution window, including one-unit tasks and finite books. [17a · Two-sided clearing](research/17a-market.md) constructs the trading path and gives a linear counterexample when previously acquired inventory can be resold. [17b · Observable windows](research/17b-windows.md) relates the matching fraction, ordinary flow and the observation clock. [17c · Fixed replenishment](research/17c-fixed.md) covers a response without a positive power exponent. [Evidence and checks](research/17-checks.md) compare candidate exponents using digitized Tokyo and US figures and distinguish conditional agreement from identification. [Figure](research/e-windows.png) · [Results](research/bins-e.csv)

[15 · Matching and the next clearing](research/15-matching.md) gives separate necessary and sufficient tests for a common equilibrium allocation and for agreement of supply near the best ask. [15a · Hybrid priority](research/15a-priority.md) solves a two-stage queue with residual pro rata allocation and identifies the exact quantity window in a uniform example.

[16 · Repeated clearing and inventory](research/16-inventory.md) proves convergence under two replenishment mechanisms and characterizes the square-root coefficient in the resulting stationary markets. [16a · Boundary cases](research/16a-boundaries.md) holds mean turnover and shortage fixed across three markets with different impact laws. [16b · Limits of the rules alone](research/16b-rule-limits.md) separates direct price restrictions from the effects of inventory. [Checks](research/16-checks.md) include the [analytic figure](research/cd-windows.png) and reproducible finite examples.

[14 · Cash needs and optimal orders](research/14-cash-and-orders.md) derives the small-order distribution and solves the first auction with strategic quantities. A family of weighted rules changes submitted orders while preserving equilibrium fills. [14b · Private information](research/14b-private.md) extends the leading impact coefficient to independent private types. [14c · Anticipation](research/14c-anticipation.md) studies a separate complete-information game in which traders can wait for a second clearing. [Checks](research/14-checks.md) cover unilateral deviations, finite-market effects and the limiting price equations.

[13 · Research plan](research/13-classification-plan.md) separates rule-based limits, the next clearing after a rationed trade, and the signed average over a trading window. [13a · Attainable exponents](research/13a-allocation.md) proves a conditional interval for a two-round experiment, including the effect of splitting orders and the converse for proportional allocation. The first-round orders are held fixed across rules.

[11 · Net order flow and observed impact](research/11-net-flow.md) derives the linear and square-root regimes from a finite grid of quoting accounts and independent background trades. It compares the resulting curve with published bins and separates the role of the trading clock from the exponent of individual supply.

[12 · Rule-based exclusions](research/12-market-rules.md) gives a uniform doubling bound for a constant-product pool, a lock condition observable before the Hong Kong closing auction, and fixed-price comparisons in Tokyo and Taiwan. A pair of books under the same Tokyo auction rule shows the limit of predictions based on priority alone.

The project targets conditional analytic predictions and compatibility with published evidence. New parent-order records are outside the current scope. The data requirements below describe what a separate identification study would need.

## Open questions and new working notes

The following notes are separate from the dated synthesis. Each specifies its own experiment and assumptions. The three results do not establish a dynamic strategic equilibrium.

| Question | Development | Remaining gap |
| --- | --- | --- |
| [08 · Repeated execution](research/08-execution.md) | Derive the terminal price scale from inventory depletion and the remaining plan deviation. Two schedules with the same endpoints give different critical coefficients. | Transfer to observed midquotes and relax common updating. |
| [09 · Behavioral identification](research/09-identification.md) | Invert three marginal price thresholds, reserve a fourth for testing, and revisit a single-unit auction panel. | Obtain multi-quantity responses and plan histories independently of aggregate impact. |
| [10 · Strategic pricing and arrival](research/10-incentives.md) | Compare two auction payment rules and construct an optimal stopping counterexample. | Endogenize learning and future quotes in the repeated game. |

[Checks and data instructions](research/README.md) · [Execution results](research/execution.csv) · [Behavioral results](research/panel.csv)

## Earlier research notes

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

## Reproduction and status

From this directory run the commands below. Install the packages in [requirements.txt](phase7/requirements.txt) for numerical reproduction. The optional experiment can be repeated using a pinned external CSV as described in [07](phase7/README.md).

~~~sh
sha256sum -c archive.sha256
sha256sum -c phase7/input_hashes.txt
python3 -B phase7/reproduce.py
~~~

The [audit input](upload/GPC_Alignment.pdf) and the compiled copy under 06 have the same extracted text and different byte hashes. Both are retained for traceability. The archive manifest covers the original research files. The working notes are subject to independent review. The main manuscript and papers II–IV are unchanged.
