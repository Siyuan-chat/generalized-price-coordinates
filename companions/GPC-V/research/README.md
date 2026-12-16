# GPC5 · Checks for notes 08–12

The files support [repeated execution](08-execution.md), [identification](09-identification.md) and [strategic pricing and timing](10-incentives.md). Run from this directory with the [same environment as the synthesis](../phase7/requirements.txt). The tests use Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0. Keep assertions enabled.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B verify.py > local-execution.csv
diff -u execution.csv local-execution.csv
python3 -B panel.py /path/to/Data.csv > local-panel.csv
diff -u panel.csv local-panel.csv
~~~

**Execution.** The script solves the individual clipped demands at every round, including any potential buyers. It checks monotonicity of holdings and prices, settlement quantities and the independent recursion. The zero-risk short schedules check equality against a frozen order of effective size. The risk cases include heterogeneous costs with an interior initial position. The linear cases have an exact finite price. The last ten rows compare two schedules with the same length, total volume, rate and final effective quantity. The reference column contains the theoretical continuum or limiting impact divided by the total relative volume. The finite prices retain the initial ask correction. Prices and VWAP are reported as displacements from the initial ask. The last few digits can vary by platform.

**Incentives and measurement.** The same script checks 30 four-quantity menus, 41,127 pointwise payoff comparisons on the two strategy grids, and 189 tests of the timing rule. The payoff grid concerns the continuum account pool. It supports the algebra and cannot establish optimality by itself.

**Public panel.** Supply the [pinned Data.csv](https://github.com/asikist/inverse_experimental_markets/blob/e0eb05779abf52efcbfe95bf85b5c1bd32efcf69/data/Data.csv) described in [note 05](../phase5/README.md). The script checks its SHA-256 before reading. Original records are excluded. Each seller is counted once per market. The round1 rows keep the initial cohort. The available rows include late arrivals. The column upper_bid_le100 counts sellers whose minimum observed ask is at most 100. The loomo columns report leave-one-market-out coverage counts and median interval widths using the other markets to set the radius. No coverage guarantee is asserted. The market split is a retrospective check.

## Notes 11 and 12

The [finite net-flow proof](11-net-flow.md) and [rule tests](12-market-rules.md) use no individual parent-order records. Run the command below in a working copy with the same environment as notes 08–10. It reads the digitized coordinates and archived comparison scores from the [earlier reproduction package](../history/GPC_Crossover_Test_reproduction.zip) and writes three files beside the script.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B regimes.py
~~~

- [grid.csv](grid.csv) compares exact finite clearing, the continuum response averaged over a binomial background and its Gaussian limit. The cases include a task of a single unit, even and odd background counts, the central transition and larger tasks.
- [regimes.csv](regimes.csv) estimates a vertical level C and a horizontal scale B. The crossing column is B divided by the square of the small-argument constant a. Daily samples use 4, 8 or 16 contiguous log intervals between 0.00001 and 0.1. Participation samples use contiguous blocks of ordered bins with approximately equal counts. Scales in mixed samples are descriptive. The reference scores come from results/fits.csv in the archive.
- [regimes.png](regimes.png) plots two daily-fraction fits and the five duration groups. Only the intercept of the third panel is fitted. The plotted error bars are those digitized from the published inset.

The script also compares the Gaussian formula with numerical integration, checks exact inversion on three finite grids, exercises 264 two-price auction cases, and checks reserves over 60 starting size fractions and four split patterns. These checks support the derivations and do not establish causal identification. No third-party paper PDFs are included.
