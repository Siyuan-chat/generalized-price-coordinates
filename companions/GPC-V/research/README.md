# GPC5 · Numerical checks for notes 08–10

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
