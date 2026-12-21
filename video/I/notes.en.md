# GPC I · Worked examples

[中文](notes.md) · [Film index](../README.md)

The opening sweep takes 300 or 600 shares at a mean price of $105. A $40,000 budget covers the $31,500 bill but falls short of $63,000. The second example integrates constant and linearly increasing depth from $100 to $101. Equal initial depth gives 30 and 45 shares respectively, costing $3,015 and $4,525.

## Overview · English narration

- [00:00](GPC-I-Overview.mp4#t=0)  The budget
- [00:28](GPC-I-Overview.mp4#t=28.583)  What price leaves out
- [00:42](GPC-I-Overview.mp4#t=42.333)  Least resistance
- [01:02](GPC-I-Overview.mp4#t=62.542)  Generalized coordinates
- [01:21](GPC-I-Overview.mp4#t=81.458)  Why this name?
- [01:51](GPC-I-Overview.mp4#t=111.042)  Two coordinates
- [02:05](GPC-I-Overview.mp4#t=125.542)  Market microstructure
- [03:20](GPC-I-Overview.mp4#t=200.792)  Uniqueness
- [03:45](GPC-I-Overview.mp4#t=225.292)  Three benchmarks
- [03:59](GPC-I-Overview.mp4#t=239.875)  Necessary balances
- [04:54](GPC-I-Overview.mp4#t=294.281)  The call premium
- [05:20](GPC-I-Overview.mp4#t=320.406)  Auction scaling
- [05:53](GPC-I-Overview.mp4#t=353.698)  The answer

## Worked examples

1. Invert the cash cost on the deeper book to find 387.49 shares and a final quote of $106.46.
2. Integrate a variable depth profile, then weight fills by execution price to obtain the cash potential.
3. With zero drift, unit recovery and unit horizon, the account starts three shares short and buys one share at each endpoint and one uniformly over the interval.
4. Compare feedback and terminal adjustments in the at-the-money call example. Interpolated bars illustrate the transition.
5. Separate the boundary contribution in the auction integral. Power examples illustrate the three scales without establishing equilibrium existence.
6. A counterclockwise two-asset loop leaves one share. The example concerns nonclosure and makes no profitability claim.

See [the numerical guide](../../REPRODUCE.md) for the paper checks.

### Following the hedge

A trade changes the share position and cash. In the model, the two balances Ψ(S) − θ and Φ(S) + B remain fixed during pure trading. Lesson 4 uses them to study a local change of variables within the class defined in the paper. The option example adds unrounded amounts before rounding the total. For the comparison at the money, time to expiry stays positive and fixed, and both impact terms use a common small parameter.

Lesson 5 compares a power above 2 with the boundary value 2. In lesson 6, one share remains after the quote loop. Include the closing trade and settlement before evaluating profit.
