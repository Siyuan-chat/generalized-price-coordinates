# Writing a GPC paper

Open with a decision that a trader, a hedger or an auction participant could face. State what the decision maker knows, what stays fixed and what would count as failure. Return to that decision in the last paragraph of the argument.

In the abstract, name generalized price coordinates and identify the difficulty that motivates them. Describe the reduction before the result. A reader should be able to identify both the original family of paths, equations or constraints and the smaller calculation that replaces it. State the hypotheses that make the reduction exact.

Write the opening and headings as statements. Use connected paragraphs for the economic motivation, comparisons with prior work and interpretation of formulas. Reserve numbered remarks for points a reader might cite separately, such as the origin of a sharp constant. Distinguish exact bounds from estimates in the sentence reporting each value. Give each symbol a consistent role within the paper.

Use the four steps to plan the introduction and each major application. Keep their names out of the manuscript headings. Let the economic question lead to the choice of coordinates in connected paragraphs. Give the reader the main result and, when it helps, one governing identity. Introduce technical changes of variables with the model. A neutral heading such as *Main results* or *Main contributions* can group the theorem references. In the proofs, carry the same objects through the change of variables, the test and the reconstruction. Rectification, construction of a potential and separation of an operator are mathematical tools used within these steps.

## 1. Primal Obstruction

Summarize the available results in the original variables. Cite the closest argument at the level of a proposition, equation or example. Identify the first step at which its assumptions cease to apply here. A change in settlement convention or boundary condition can change the question.

Give one example of information the natural variables conceal. A price loop can leave shares outstanding. A filled capacity at the next entry can conceal whether the buyer filled early or exactly on time. Write out the original objective or constraint that makes the difference consequential.

## 2. Price-Coordinate Pullback

Derive the coordinate from the resource or constraint that the mechanism actually measures. Specify orientation, origin, units and domain. Give the differential identity in both sets of variables. If a quote alone loses information, retain the missing state, a completed graph, or the part of the history that affects the next move.

Explain the gain in one equation. For example, holding the opening fixed and prescribing the price of each contact makes earlier fills independent of later contact prices. A market with unknown switching points now has a triangular derivative. If prior work already uses price, identify exactly what the extra coordinate changes.

## 3. Integrability vs. Obstruction

Integrate the part that is exact. Write the term left over, what is held fixed when computing it, and any remaining inversion or path search. A useful scalar test needs both directions of the argument. Show why a feasible outcome passes it and how passing the test produces an admissible outcome.

Distinguish three claims that require different evidence.

- An invariant is unchanged under a specified class of motions.
- A scalar criterion decides a specified question. Any strictly increasing rescaling that fixes zero preserves a sign criterion. Retain the maximizing components if the identity of the binding constraint matters.
- Uniqueness requires a normalization and a class of alternatives. If the scalar decides only strict cases or the proof needs several constraints, say exactly what is unresolved.

## 4. Pushforward & Sharp Threshold

Reconstruct a trade, hedge or equilibrium in the original variables. Reimpose inventory closure, cash accounting, the terminal supply or whatever condition the transformation set aside. State how a reader can recognize each side of the threshold, including equality. Supply a witness for sharpness, or state which side is only a bound.

End with a comparative static or a counterexample. Change one input, recompute all endogenous quantities and show the economic effect. Distinguish a local boundary from a global description, an implicit equation from an elementary formula, and a sign proof from a numerical check.

## Applying the four steps

The rows refer to the [foundational manuscript](Generalized_Price_Coordinates.pdf) and [Papers II–IV](../companions/README.md). Symbols are local to each application.

| Application | Primal obstruction | Price-coordinate pullback | Integrable part and remaining test | Reconstruction and boundary |
| --- | --- | --- | --- | --- |
| I · Book | A quote need not determine the next fill. | Require unit displacement per share and per unit of notional. | Integrate $1/g$ and $S/g$ after testing scalar closure. | Invert cumulative depth on its range. Check that the observed book and settlement rule give the stated cost. |
| I · Hedge | A trade changes the quote used to compute the hedge. | Use $\Psi-\theta$ and $\Phi+B$ for holdings $\theta$ and cash $B$. | Pure trading cancels. External diffusion must still satisfy the compatibility test for the chosen transformation. | Verify the Gamma gap and reconstruct the hedge. In the symmetric at-the-money case the feedback premium is first order and the terminal adjustment is second order. |
| I · Depth | Preferences and market depth are jointly unknown. | Normalize allocations and take log quantity. | Integrate the aggregate operator while retaining the allocation-dependent forcing. | Compare its characteristic exponent with the forcing exponent. Two active buyers can give logarithmic divergence of inverse depth. |
| II · Round trips | A closed price path may require further trading. | Subtract the initial quote times the share displacement. Use the relative cost form $\beta$. | Remove an exact differential. With a speed bound, optimize the leading remainder and compare it with recovery. | Close inventory with a circle. The two-asset critical infimum has coefficient $1/4$. Higher terms can decide equality. |
| III · Ordered contacts | Fixed supply changes the opening after a capacity change. | Keep the opening block. Prescribe the first contact prices and integrate the opponent quantity equation past each cap. | Match supply and test the maximum signed slack at the next entries. Retain all tied buyers. | Invert the triangular derivative plus its rank-one correction. Cutting a later limit can move the market outside an earlier face. |
| III · Overlapping entries | A missed contact need not violate equilibrium. | Follow active and frozen buyers over each price interval. | Test the whole interval. At regular profiles the least depth margin controls local feasibility. | Recheck the event sequence and the terminal match. A transverse isolated minimum gives a local normal. Singular events require separate analysis. |
| IV · Margin compliance | Marking every share at the final bid can understate debt repayment. | Use $-\Psi$ for shares and $-\Phi$ for proceeds on the bid side. | Integrate binding inventories and test strict increase of outside volume $H=Q-R$. A temporary breach also depends on the endpoint and signed area of $H-h$. | On a linear book the two critical exposure ratios separate a vanishing sale, a positive limiting sale and failure to restore compliance. |
| IV · Equilibrium bids | A forced sale on a fixed book can exceed the order that triggered it. | Recover $Q$ from posted bids and form the residuals $H_{-j}=H-x_j$. | Summing residual increments gives the gap to the amplification bound. | For buyers anticipating continuous enforcement, each additional outside share induces at most $N-1$ forced shares on the regular branch. Proposition 10 gives a sequence approaching that bound. |

## Final read

From the first two pages a reader should be able to explain the failure of the direct calculation, the market rule that selects the coordinate, the remaining test and the consequence of reaching the boundary.

Check every central proposition against that account. If an introduction promises a single number, point to the proof of sufficiency and to the treatment of equality. If the paper promises a sharp threshold, point to its extremizing construction or limiting sequence. If the proposed reduction fails somewhere, use that example to identify the information a stronger model must retain.
