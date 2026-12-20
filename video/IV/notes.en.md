# GPC IV · From one thousandth of a share to four

[简体中文](notes.md) · [Player](../../site/index.html#films-iv) · [Read online](../../site/read-IV.html) · [Numerical checks](../../checks/IV/)

These lessons use the [paper source](../../papers/IV/paper.tex) at private main revision 64513bf. The two editions have their own narration, graphics and timing. Equations are typeset in LaTeX. Mandarin uses Kokoro Xiaoyi. English uses the Heart and Sarah blend from GPC I. The orange marker guides the eye along the variable named on each chart.

| Lesson | Paper | Question |
|---|---|---|
| 01 | §§ 1–2 | Why do two shares earn two extra dollars when bids fall linearly from ten to eight? |
| 02 | § 3 | After forced sales use some of the bids, does outside volume still identify a unique price loss? |
| 03 | § 4.1 | Why does a hypothetical sale need strictly positive slack somewhere? |
| 04 | §§ 4.2–4.3 | Which thresholds separate the outcomes for four, five, six and seven shares? |
| 05 | § 5 | How can the same volume, receipts and final price leave one allocation half a dollar short? |
| 06 | §§ 6–7 | What changes when the stressed borrower arrives after the bids are committed? |

## Fills and balances

During a continuous sweep of a fixed book, $s=p-y$, total shares are $q=-\Psi(s)$ and proceeds are $\mathcal V(q)=-\Phi(s)$. With $\pi(q)=10-q$, the first two shares earn $20-2^2/2=18$. At the final bid they would earn $8\times2=16$. Individual fills determine debt repayment. The last bid marks the remaining collateral.

## First return

Begin with six shares, net cash of $-40$ and a leverage limit $L=3$. An outsider first sells $\varepsilon=0.001$ shares. The borrower then sells $x$ shares alone and receives $(10-\varepsilon)x-x^2/2$. Margin slack is

$$M_\varepsilon(x)=\tfrac12x^2-(2+\varepsilon)x-12\varepsilon.$$

| Borrower sales | Bid | Slack |
|---:|---:|---:|
| 0 | 9.999 | −0.012 |
| 2.001 | 7.998 | −2.0140005 |
| 4.007988… | 5.991012… | 0 |

The positive root is $2+\varepsilon+\sqrt{(2+\varepsilon)^2+24\varepsilon}$. Its right limit is four. With no outside sale the account already complies and sells nothing. An immediate deposit of $0.012/3=0.004$ would prevent the sale. The example allows a temporary breach and runs to the first cure or inventory exhaustion.

For a linear book with $L>2$ and a positive bid through liquidation, set $\rho=\gamma\Theta/p$. At $1/(L-1)$ the response still vanishes but switches from linear to square root scaling. Between the thresholds the limit is positive. At or above $2/L$ even a small positive order prevents a cure.

## Allocation and equilibrium

If each borrower sells one share, the first can earn at most 9.5 against a requirement of ten. The other account cannot transfer its surplus. Splitting every fill three to two yields 10.8 and 7.2, exactly meeting the revised requirements. Ranking applies at fixed individual sale sizes. Changing them requires a new test.

Under continuous enforcement and exponential outside volume on the regular equilibrium branch, $H=Q-R$ and $H_{-j}=H-x_j$. Each residual increment is nonnegative, giving

$$\Delta R=(N-1)\Delta H-\sum_j\Delta H_{-j}\le(N-1)\Delta H.$$

This applies to executed volume within the price band. If buyers first commit one share per dollar of depth and the six-share borrower arrives later at leverage three, the initial required rate is $2\times6/10=1.2$, exceeding posted depth. The timing of bids and the enforcement protocol matter.
