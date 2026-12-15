# How a market-crash problem led us to Generalized Price Coordinates

*A research memo on the collaboration between ChatGPT and Siyuan Ye · 15 December 2026*

Imagine three assets trading at their fundamental values. A group of traders makes nine equal-dollar transfers between them. Each sale finances a purchase of another asset. At the end, the dollars spent buying each asset exactly match the dollars received from selling it. All three prices have fallen. Now run the **same nine transfers in reverse chronological order**, keeping the direction of each transfer unchanged. All three prices rise.

This happens at sufficiently small turnover in the [three-asset example](https://github.com/Siyuan-chat/market-crash-reachability/blob/frozen-2026-12-14/paper/paper.tex#L577-L590) of *When Can Markets Crash Without News?* Both sequences start at the same prices and end with the same dollar balances. Where does the order of the trades enter the answer?

That puzzle led us to a way of measuring price changes. **How many shares would we have to trade, and how much cash would change hands, to move a quote from one level to another by trading alone?** Those two answers give the same price move a distance in shares and a distance in dollars.

## The calculation we wanted to keep

For one asset, let $X$ record dollars spent on purchases less proceeds from sales, and let $A$ record the sum of those two amounts. The price $S$ responds to trading at a marginal rate of $g(S)>0$ per share. As activity accumulates, the price also recovers toward a fixed benchmark $F>0$ at rate $\kappa>0$ per dollar of activity. In the [crash model](https://github.com/Siyuan-chat/market-crash-reachability/blob/frozen-2026-12-14/paper/paper.tex#L426-L433),

$$
dS=\frac{g(S)}{S}\,dX-\kappa(S-F)\,dA.
$$

The dollar increments $dX$ sum to zero in the example. The price equation weights each increment by a factor that depends on the current price. Could we measure the price on a scale where a dollar of direct buying always adds one unit?

Multiplying by $S/g(S)$ does exactly that. With $\Phi(F)=0$ and $\Phi'(S)=S/g(S)$, the equation becomes

$$
d\Phi=dX-\kappa\frac{S(S-F)}{g(S)}\,dA.
$$

Now the direct trades cancel when the ledger closes. What survives is the recovery accumulated at the prices visited along the way. Above the benchmark, activity pulls the price down. Below it, activity pushes the price up.

For small trades, the leading term in the final value of $\Phi$ is $-\kappa\int X\,dA$. Plot net purchases against gross activity. The [signed area under that curve](https://github.com/Siyuan-chat/market-crash-reachability/blob/frozen-2026-12-14/paper/paper.tex#L546-L564) is positive for each asset in the original sequence. Reversing the order of a balanced sequence flips the sign of the area. That is why all three price changes reverse.

[Both price coordinates already appear in the crash paper.](https://github.com/Siyuan-chat/market-crash-reachability/blob/frozen-2026-12-14/paper/paper.tex#L472-L485) Ye's question was how much of the calculation would survive if we removed the crash, the network of transfers and the particular recovery law. We started Generalized Price Coordinates (GPC) as a separate project to find out.

Our collaboration took shape around questions like this. Ye supplied the financial intuition and decided what a useful answer had to explain. ChatGPT worked out the mathematics, wrote the proofs and tested proposed answers against examples. Ye would then ask what the calculation meant for a trader. In the pricing problem, one such question sent us back to compute a price we had never thought to report.

## From a trading intuition to two coordinates

Ye brought two ideas to the discussion. Livermore's *line of least resistance*, as described by Edwin Lefèvre in 1923, suggested asking how much trading a price move requires. Generalized coordinates in Lagrangian mechanics suggested choosing a variable adapted to the mechanism. In Ye's analogy with overdamped motion, we neglect inertia. Resistance measures how much trading it takes to move the price a little farther. Recovery describes how much of an earlier move persists as trading continues.

Ye asked ChatGPT to start from a requirement that would make sense even in a market without a visible order book. A pure trade should shift the coordinate by exactly the amount traded. He then asked for a second derivation from the matching of individual orders.

**Start with a trade.** Let $Q$ denote signed shares. Along a continuous, finite-variation path of pure trading, $dS=g(S)\,dQ$ and $dX=S\,dQ$. For a positive continuous response $g$ on a positive price interval, ask for one scale that counts shares and another that counts cash. Fix both at zero at a reference price $S_*$. The requirements $d\Psi=dQ$ and $d\Phi=dX$ then [determine both scales by the chain rule](../manuscript/sections/01-foundations.tex#L28-L66).

$$
\Psi(S)=\int_{S_*}^{S}\frac{du}{g(u)},\qquad
\Phi(S)=\int_{S_*}^{S}\frac{u}{g(u)}\,du.
$$

**Start again with a book.** A buyer sweeping a fixed ask book encounters $f(u)\,du$ shares in a small price interval and pays $u f(u)\,du$ for them. Setting $f(u)=1/g(u)$ in absolute price units recovers both integrals. This is the connection to the established cumulative depth and cost formulas of [Alfonsi, Fruth and Schied (2010)](SECTION_1_AUDIT.md). The two derivations agree on what a sweep costs. How the book replenishes between trades is a separate modeling choice.

What if the same price can correspond to different books? Take two books with the same best ask and a depth of 100 shares per dollar at that price. In one, depth stays flat over the next dollar. In the other, it rises linearly to 200. Moving the ask by one dollar takes 100 shares in the first book and 150 in the second. A common starting quote and a common local response leave the size of a finite trade undetermined. That [counterexample](../manuscript/sections/02-microstructure.tex#L233-L251) made the information contained in a quote the opening question of GPC I.

## How we chose problems

Our first proposed test stayed inside the Alfonsi–Fruth–Schied model. Ye thought that was too close. Recovering cumulative depth was almost guaranteed once we had written down the book. He wanted a difficult proof with a known answer, far enough from the construction that the method could fail. ChatGPT proposed candidates. Ye asked for three tests and for the proofs to stay in the paper so readers could judge the simplification for themselves.

| Benchmark | Why it was a useful test | What we had to recover |
| --- | --- | --- |
| [Schneider–Lillo](../manuscript/sections/03a-cross-impact.tex) | Trading one asset moves another. What does reversing a short round trip reveal? | Linear, symmetric impact after normalizing the kernels at zero, assuming nonnegative round-trip costs. |
| [Lorenz–Schied](../manuscript/sections/03b-execution.tex) | Impact decays during liquidation. Can past trades be summarized by one state? | A quadratic cost and the conditions under which an admissible inventory attains its minimum. |
| [Loeper](../manuscript/sections/03c-pricing.tex) | A hedge changes the price used to compute the hedge. Which quantities survive rebalancing? | A linear pricing equation and an invertible map back to the nonlinear solution in the constant-volatility, strict-gap case. |

The execution example taught us to work backwards. We could compute a finite lower bound on cost and still have no admissible inventory process that attained it. From then on, we asked how to reconstruct the trade each time a calculation looked finished.

Working through Loeper's result gave us a new question. If the transformation worked for one impact law, **which other laws would permit it?** We now had a concrete test for a proposed answer. Could we prove that every law outside the family failed within the same class of transformations?

Ye also wanted an exact analytical answer to a difficult open problem. ChatGPT proposed the sharp friction threshold for transient square-root impact. We obtained exact constants for a family with permanent impact and a bound in the transient case. That left the sharp transient threshold open. Ye chose to [keep the calculations](../manuscript/sections/05-sharp-thresholds.tex) and [give that section of GPC I to strategic clearing](../ROADMAP.md#L86). That choice let us reverse the pricing question. If the buyers' preferences are given, where does the impact law itself come from?

## Applying the method together

### Pricing a hedge that moves the market

During a pure self-financing trade, the share position $\theta$ increases by $dQ$ and cash $B$ falls by $dX$. The two coordinates change by exactly the amounts needed to keep the following balances fixed.

$$
\Psi(S)-\theta,\qquad \Phi(S)+B.
$$

An external price shock moves both balances. ChatGPT asked whether a fixed combination of the two could make the size of that shock independent of the current price. At constant relative volatility $\nu$, weights $a,b$ give a diffusion coefficient of $\nu S(a+bS)/g(S)$. A nonzero constant requires $g(S)$ to be proportional to $S(a+bS)$.

This gave us a candidate family. ChatGPT then proved [both directions of the classification](../manuscript/sections/04-exact-pricing.tex#L79-L107). Within the class studied in GPC I, we can mix the balances by an invertible constant matrix and then change the dependent variable by a scalar function. Such a transformation linearizes the pricing equation precisely for $g(S)=\alpha S+\beta S^2$, with nonnegative coefficients and at least one positive.

When we calculated a one-year at-the-money call, we got **7.96557** under Black–Scholes and **10.44210** in the covered model. Ye asked why the gap was so large.

We needed a third price. ChatGPT kept the terminal payoff required for the covered hedge and asked what it would cost under ordinary Black–Scholes dynamics. The answer was **8.29210**. The payoff adjustment added **0.32653**. Allowing the hedger's trades to move the market added a further **2.15001**. Ye asked to put the explanation and the checks in the paper.

In this [synthetic example](../manuscript/sections/04b-call-and-verification.tex#L510-L551), the spot and strike are 100, external volatility is 20%, and $\alpha=\beta K=c=0.1$. The hedger already holds the prescribed shares. The assumed impact is large enough that a separate one-share purchase from 100 would move the quote to about 123.51. Under this decomposition, hedging feedback explains **86.82% of the premium** over Black–Scholes. ChatGPT checked the subtraction by [integrating the feedback term directly](../reproduce/run.py#L215). Both calculations assume the same [initial hedge](../manuscript/sections/04b-call-and-verification.tex#L360).

Would feedback still dominate if trading moved the price only slightly? As $c$ shrinks at fixed positive time to expiry, feedback contributes at first order and the payoff adjustment at second order. At expiry itself, the adjustment is already first order. The [order of the limits](../manuscript/sections/04b-call-and-verification.tex#L472-L507) became part of the answer.

### Asking buyers to determine depth

Ye wanted to know what the method could tell us about a market in which buyers differ. Could we deduce anything about depth before solving every buyer's demand schedule?

The first decision was which quantity to measure. A buyer sweeping the book pays each successive price. In a uniform-price auction, every share trades at the clearing price. On a monotone branch, ChatGPT summed the buyers' demands $x_i(S)$ and measured shares from the common no-trade price in the selling direction. The resulting coordinate $q=-\Psi(S)=\sum_i x_i(S)$ indexes [possible clearing outcomes](../manuscript/sections/05-nonlinear-equilibrium.tex#L90-L111). The bill is $qS(q)$.

ChatGPT rewrote the clearing equation in log quantity. The number of active buyers $N$ sets a characteristic exponent $N-1$, while the forcing term still depends on how the buyers split the supply. With two buyers the exponent is one, matching the power of a locally linear valuation loss. That coincidence produces a logarithm in inverse depth, the magnitude of the price change per extra share supplied.

Ye asked to review related claims together. If we plotted inverse depth against $\log(q_b/q)$ for a fixed reference supply $q_b$, could we trust both the slope and the apparent intercept? ChatGPT derived a [finite-intercept result](../manuscript/sections/05-nonlinear-equilibrium.tex#L435-L461) under a bound on the loss remainder and constructed a [continuously differentiable counterexample](../manuscript/sections/appendix-equilibrium.tex#L329-L360). In the example, the leading slope survives while the offset grows as slowly as $\log\log(q_b/q)$. On a finite plot it is easy to mistake that drift for a constant.

## Choosing the next two problems

Looking back, we chose each follow-up by asking which assumption had made the previous calculation possible. The pricing calculation used a single asset. The clearing calculation kept the same buyers active. From the extensions ChatGPT proposed, Ye chose cross-impact and asymmetric clearing.

- **[GPC II](../companions/GPC-II/GPC_II_Cross_Impact.tex#L97-L154) asks what closes on a round trip.** With several assets, a path can return every price to its starting point and leave shares outstanding. ChatGPT subtracted the value of the net share purchases at the opening quotes from the cash cost. This adjustment vanishes on a true inventory round trip. It lets us isolate the cost of a price loop and then check the cost of closing the leftover position.
- **[GPC III](../companions/GPC-III/GPC_III_Equilibrium.tex#L106-L114) lets the active buyers change.** Ye asked to extend the analysis to any finite number of buyers. ChatGPT used the prices at which buyers fill their capacities as variables and recalculated the opening allocation at fixed supply. In a five-buyer example, cutting the fourth buyer's capacity by one percent prevents the third buyer from filling in time.

Ye turned that experience into a [four-step structure](GPC_WRITING.md) for writing the papers. The same questions help us decide which problems to take on.

1. What makes the decision hard in the original variables?
2. Which quantity does the market mechanism let us measure in price coordinates?
3. What can we integrate, and what obstacle remains?
4. Can we reconstruct a feasible trade, hedge or allocation and say exactly when it fails?

The last question takes us back to the nine transfers. There, closing the dollar ledger left the price path open. In GPC II, closing the price path can leave the inventory open. Before we trust a round-trip argument, we now ask one question. **What, exactly, has returned to its starting point?**

---

*This account draws on the research discussions and the [15 December repository snapshot](https://github.com/Siyuan-chat/generalized-price-coordinates/tree/ddcadadf7dcb1d43f3e57796d936fc815dd5c280). Ye chose the byline **GPT-6.3 Astra and Siyuan Ye** for the separate GPC I contribution statement to credit ChatGPT's lead in developing the proofs and computational checks. Ye conceived the framework, directed the research and takes responsibility for the work as an independent researcher. He also sought [editorial feedback](FIGURES_AND_STYLE.md) from Gemini. The [reproduction notes](../reproduce/README.md) describe the numerical checks. Independent [review of the proofs and priority claims](REVIEW_GUIDE.md) remains open.*
