# GPC I · Worked examples

[中文](notes.md) · [Film index](../README.md)

The opening sweep takes 300 or 600 shares at a mean price of $105. A $40,000 budget covers the $31,500 bill but falls short of $63,000. The second example integrates constant and linearly increasing depth from $100 to $101. Equal initial depth gives 30 and 45 shares respectively, costing $3,015 and $4,525.

1. Invert the cash cost on the deeper book to find 387.49 shares and a final quote of $106.46.
2. Integrate a variable depth profile, then weight fills by execution price to obtain the cash potential.
3. With zero drift, unit recovery and unit horizon, the teaching schedule buys one share at each endpoint and one uniformly over the interval.
4. Compare feedback and terminal adjustments in the at-the-money call example. Interpolated bars illustrate the transition.
5. Separate the boundary contribution in the auction integral. Power examples illustrate the three scales without establishing equilibrium existence.
6. A counterclockwise two-asset loop leaves one share. The example concerns nonclosure and makes no profitability claim.

See [the numerical guide](../../REPRODUCE.md) for the paper checks.
