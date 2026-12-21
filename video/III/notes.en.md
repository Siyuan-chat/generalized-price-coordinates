# GPC III · Capacity Regions in Uniform-Price Auctions

[简体中文](notes.md) · [Player](../../site/index.html#films-iii) · [Read online](../../site/read-III.html) · [Numerical checks](../../checks/III/)

The course follows the [paper](../../papers/III/paper.tex) at private main revision 131defd. Mandarin uses Kokoro Xiaoyi and English retains the Heart and Sarah blend. Each edition has independent narration, graphics and timing. Equations use LaTeX.

## Eight lessons

| Lesson | Paper | Question |
|---|---|---|
| 01 | §§ 1–2 | Why measure rival purchases? How do partial fills enter the comparison? |
| 02 | §§ 3–4 | Why must the highest buyer open with a block? What resolves zero over zero at entry? |
| 03 | §§ 5–6 | How can a fourth buyer destroy feasibility? |
| 04 | §§ 7–8 | How does residual optimality correspond to unilateral bidding? How can a tighter limit restore a slope? |
| 05 | § 9 | Why can checking both ends of an interval miss a violation? |
| 06 | § 10 | How many buyers must reach a limit in the worst case when the designer chooses capacities? |
| 07 | § 11 | With capacities given, how do we recover the opening from the terminal total? |
| 08 | §§ 12–13 | Which side of the boundary are we on? How can a later limit affect an earlier fill? |

## From deviations to a price coordinate

Write the price drop as $y=P-S$. At fixed realized supply $q$, every extra share purchased by rivals reduces the residual for buyer $i$ by one. A lower uniform price saves money on every retained share. With marginal surplus $g_i$ the interior condition is

$$x_i\,dy=g_i\,dQ_{-i}.$$

Rival purchases thus measure the price move in traded units. The ten-share example illustrates residual supply. The six-share and four-share increments illustrate pro rata rationing at a block, without assuming this particular jump can occur in equilibrium.

At each supply the auction selects the first point covering it, filling the same fraction of all increments at a jump. A unilateral change must respect the buyer's capacity and preserve coverage of the supply range. The terminal quantity permits at most one ex post equilibrium. Existence also requires valid slopes, entry and capacity conditions.

## Three numerical checks

**A tighter cap can restore feasibility.** Section 8 uses $P=2$, $Y=0.0301$, $d=(-1,0,0.01,0.03)$ and $A_i=x$. At the same opening $r=0.0005$, choosing the third limit to bind at $y=0.0299$ changes the first buyer's normalized slope after the fourth entry from −0.117249 to 0.086421. Terminal supply in the tighter market is approximately 0.00052171701. [Four buyers](../../checks/III/check_equilibrium.py)

**Both endpoints can pass while the interior fails.** Section 9 uses $d=(-1,0,1,1.05)$ and $Y=4$ in the limiting system. The first normalized slope is positive just after 1.05 and just before 4. At $5/3$ it lies in $[-0.009110,-0.008921]$. The formal solution violates monotonicity. [Many buyers](../../checks/III/check_many_buyers.py)

**A tighter cap can also destroy feasibility.** In the five-buyer example, $P=2$, $Y=0.051$, $q=0.00005$, $d=(-1,0,0.002,0.010,0.050)$, $A_i=x$ and $K_1=K_2=K_5=1$. Entries below are fractions of total supply.

| Capacity share | Original corner | Boundary with buyer 3 just filling after a 1% cut to buyer 4 |
|---|---:|---:|
| Buyer 3 | 0.004105336181 | 0.004104567987 |
| Buyer 4 | 0.018729742157 | 0.018542444736 |

The actual cut holds buyer 3 at the original limit, about 0.768 parts per million of total supply above the new boundary. The region chart uses parts per thousand and the close-up uses parts per million. The exclusion follows from exact contacts $c_3=d_4,c_4=d_5$ and the comparison result. Rounding the corner first can change the classification. [Boundary checks](../../checks/III/check_boundary.py)

## Scope

- For distinct entries and the paper's smooth declining valuations, the worst-case minimum count is $N-3$ for $N\ge4$ when the top buyer remains slack and capacities may be designed for a sufficiently small positive target.
- For predetermined limits the inversion tests characterize equilibria continuous after the opening. If later jumps are possible, use the completed graph. [Entry blocks](../../checks/III/check_entry_blocks.py)
- The ordered region requires every middle buyer to fill by the next entry. Section 12 assumes slack first, second and final limits and the stated supply and slope bounds for the interval result. Identifying the ordered region with the entire feasible region requires additional conditions such as forced successive contacts. [Capacity checks](../../checks/III/check_capacity.py)

**Lessons 02 and 07.** The entry diagram illustrates a necessary condition for a later block. Only the unique previously active buyer still strictly below capacity and above zero just after entry can add to the block. If both of the first two caps cover the target $q_b$, no later block is possible. The two-buyer split in lesson 01 illustrates rationing.

### Three checks before accepting a demand schedule

A half fill is an example of rationing. The uniqueness result in lesson 1 is conditional on existence at the specified total. Lesson 4 fixes the opening quantity at 0.0005 and varies buyer 3’s cap. Lesson 5 checks a point between entries. At a price drop of 5/3, even the upper bound on the slope is negative.

In lesson 6, count earlier buyers who fill exactly at entry. In the five-buyer construction buyers 3 and 4 suffice. Under the stated conditions with buyer 1 unconstrained, the worst-case count is N − 3. For the trial in the overview and lesson 8, keep the target total fixed and recompute the opening. In millionths of supply, buyer 3’s unchanged cap of about 4105.336 exceeds the new boundary of about 4104.568 by about 0.768. The proof uses the exact corner.
