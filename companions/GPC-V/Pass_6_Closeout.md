# Stable Exponents of Market Impact

**Pass 6 · Working paper · 17 December 2026**

[Standalone paper](Stable_Exponents.pdf) · [Series paper](GPC_V_Price_Impact.pdf) · [Common source](GPC_V_Price_Impact.tex) · [Additional checks](check_pass6.py)

The second review covered the two 75-page copies at [e794e68](https://github.com/Siyuan-chat/generalized-price-coordinates/commit/e794e6864a5a565cd34c9e17639991631f1ddf4d). Their SHA-256 prefixes were **fe09dc76303f** (standalone), **38dbc484371f** (series) and **936408d87090** (common source). The review recommended minor revision. This note records the disposition of all three conditions for closing the review. Page numbers below refer to the two 77-page Pass 6 copies.

## Three changes to the claims

| Review | Location in Pass 6 | Resolution |
| --- | --- | --- |
| Finite-market coefficient, report p. 3 | Theorem 4.2 and the paragraph following it, p. 13. Appendix C.3, pp. 43–44 | A stationary protected implementation uses its own reset probabilities in (4.4). Convergence of the finite coefficient from arbitrary starts uses the weighted system, (4.3), independent types sampled from $\Pi$, $n_N\to\infty$, $q\downarrow0$, $N\sqrt q\to\infty$ and zero stationary probability on the relative boundary of a fresh reset set. General protected rules give two positive bounds for normalized impact with high probability. |
| Transition volume, report p. 2 | Abstract, Table 1, Proposition 6.3 and conclusion, pp. 1, 3, 24–26, 37 | For $F(l)\sim cl$, $c>0$, proportional retention with both resets and carryover, and commitments held fixed when quoting, $q_\beta\sim C\beta^2$ with $C>0$. As $q,\beta\downarrow0$, the linear estimate $bq/w_\beta$ applies for $q/q_\beta\to0$ and the square-root estimate for $q/q_\beta\to\infty$. A finite positive limit retains both terms. |
| Replication and identification, report p. 4 | Sections 1, 8.2 and 9, pp. 4, 33–35, 37. Appendix H.1, pp. 55–56 | The three-size result for a square root compares only (8.2), with a common origin and scales fixed across observations. For each $0<u<v<\kappa$ one can choose a fully restored FIFO market and scales that match the Gaussian curve on $[u,v]$. The market and the scales may depend on the interval. The new argument on p. 56 shows why the original Fig. 6 units fail and why the match cannot cover a neighborhood of zero under the stated positive task density and $0<w<1$. |

At half the transition volume, impact is asymptotically $2/(1+\sqrt5)\simeq0.618034$ times the linear estimate. Its local elasticity is about $0.723607$. At the transition itself these quantities are $1/2$ and $2/3$. The half-volume example on p. 25 separates a crossover from a sharp cutoff.

## Supporting edits

- Pages 1, 3 and 4 introduce the two groups separately, give the large-market requirements for the equal-volume comparison, and place the payment deadline after allocation in Figure 1.
- Pages 24–25 reserve $L_S$ for the finite residual limit and $B_0$ for the proportional model.
- Pages 31 and 71–73 specify the finite exogenous sequence, bounded monotone schedules, common information and small-position conditions in the martingale test. The discretionary trader ends flat on every path without a right to unwind at $m$. Only current net imbalance enters each sealed call. Past trading can affect later schedules.
- Page 33 keeps Figure 5 above the complete opening of Section 8.2. Theorem 8.1 starts on p. 34. The same page explains when zero fills among restored sellers help identify waiting. A mass of sellers with zero financing costs can confound that comparison.
- The conclusion and proof guide share p. 37. Theorem 4.2 changes current-market primitives, Section 5 varies continuous delivery limits and Proposition 6.4 varies the law of future contracts in the weak topology. Stability depends on that choice.

## Research note 1 · Why protected fills alone do not transfer the coefficient

This stress test from the second review lets weights depend on the entire state, outside the common-weight system of Theorem 4.2. It leaves the stationary formula intact.

Take even $N$, $a=b=1$, $d=0.10$, independent uniform tasks and $Z_i=(X_i-0.14)_+$. Write $C_i=1-Z_i$. Give the first half of accounts weight $h=1+2\min(1,\bar Z/0.002)$ and the rest weight one. For reports $r_i\in[0,C_i]$ fill all requests if the quota is slack. Otherwise set

$$
f_i=\min(r_i,\ell h_i r_i),\qquad \sum_i f_i=Nd .
$$

An increase in one report weakly lowers the multiplier and hence the other fills. Conservation makes the seller's own fill nondecreasing. The rule is continuous, including at slackness. Since $\sum_i h_iC_i\le2N$, a full report earns at least $0.05 C_i$. For targets $t_i=(L_i-Z_i)_+/2$ use $f_i=\min(t_i,\ell h_i C_i)$ with the multiplier clearing the binding quota. The reports $r_i=f_i/\min(1,\ell h_i)$ implement these fills. Each seller either reaches her target or reports full capacity. If targets fit, reporting targets suffices.

With all residuals zero, the population has $h=1$ and $X=\min(L/2,\lambda_0)$, where $\lambda_0-\lambda_0^2=0.10$ and $\lambda_0=(1-\sqrt{0.6})/2<0.14$. Every account resets next round. This stationary law avoids the reset boundary, with $D(p)=p^2$ near zero and impact coefficient one.

Start instead at $X_i=1$. Initially $h=3$. Whenever $h=3$, a first-half account with $L_i\ge0.30$ finishes at $X_i\ge0.15$. Reaching the target gives at least $L_i/2$ and a constrained fill gives at least $Z_i+0.15C_i$. Such accounts have expected share $0.35$ of the whole population. Binomial concentration and a union bound give a share above $1/3$ in every one of $\lceil\log_2 N\rceil$ rounds with probability tending to one. Their next residuals are at least $0.01$, so $h$ stays at three.

Let $q=1/N$, $s=\sqrt q$ and $p=1.15s$. Condition on the history through the penultimate round. At least a third of the accounts then have too much residual shortage to supply at $p$ for large $N$. Each remaining contribution is at most $(p-L_i/2)_+$, since a constrained seller has $X_i\ge0.05$. For the remaining accounts these independent upper bounds have mean $p^2$ and second moment $2p^3/3$. Their normalized average has conditional variance of order $1/(Ns)$. Thus

$$
D_N(1.15s)/q\le (2/3)(1.15)^2+o_{\mathbb P}(1),
\qquad (2/3)(1.15)^2<1.
$$

Seven consecutive tasks at most $0.14$ immediately before the last round force a reset for that round, since each update obeys $X'\le\max\{(X-0.14)_+,0.14\}$. For any fixed $\epsilon>0$, a final task below $2\epsilon s$ then gives $X\le\epsilon s$. The number of accounts meeting these independent task conditions has mean $N(0.14)^7 2\epsilon s\to\infty$. Hence the minimum shortage is $o_{\mathbb P}(s)$ and there is enough stock for the order with high probability. Subtracting the first ask yields $\Pr(I_N(q)/s>1.1)\to1$. This rules out convergence to the coefficient of the all-reset stationary law from every start.

## Research note 2 · Waiting with a zero intercept

Consider pro rata allocation under the assumptions of Section 5 with the price band (E.1) fixed. Consider the relative uniform topology on continuous admissible delivery limits satisfying $h(0)=0$. Suppose there is an $l_0\in(0,1)$ with

$$
b\omega\,\mathbb E_Q\min\{Q,h(l_0)\}>a l_0 .
$$

Since $D_\pi(p)\le p$, the customer price satisfies $\pi(Q)\ge Q$. The marginal loss at zero preparation is positive on an open interval about $l_0$. Full task support gives a positive waiting mass and linear impact. The strict inequality is open at each fixed witness $l_0$.

For density choose $C>a/(b\omega)$. Conditional on arrival, $Q>0$ almost surely, so $\mathbb E_Q\min(Q,Cl_0)/l_0\to C$ by bounded convergence. Add a nonnegative triangular bump of height $Cl_0$ at $l_0$ supported on $[l_0/2,3l_0/2]$. For small $l_0$ it enforces the strict inequality, leaves $h$ unchanged near zero and preserves (E.1) because neither $D^0(\bar p)$ nor $\gamma$ falls. The perturbation vanishes in uniform norm. This sufficient set is therefore relatively open and dense when such local changes are allowed. Globally linear or concave limits require a different argument. This observation remains separate from the manuscript.

## Verification

The [build instructions](README.md#build-and-reproduce) cover both editions. The checks used pdfTeX 1.40.26, BibTeX, Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0.

- Both clean builds were repeated with the same timestamp. Each edition has 465 resolved internal links, 70 valid bookmarks and embedded fonts. All 161 existing label numbers survived. The added label links Appendix C.3. The final logs contained no warnings, unresolved references or box errors.
- R1 and Pass 2–6 ran with assertions enabled. The numerical figures 2, 5 and 6 matched the embedded versions. All 11 archived outputs matched. The replay and four-market logs reproduced the archived bytes with SHA-256 prefixes **9d0dec10f1e2** and **890ca192c5c0**.
- The additional script uses a confluent hypergeometric representation, adaptive quadrature and price inversion. Across 33 prices for each of $1/4,1/3,1/2,0.8$, the largest absolute price error was $5.83\times10^{-15}$. The separate Pass 5 trapezoid check measures volume error. The script also checks the behavior near zero after matching slopes.
- At $N=2^{20}$, $q=1/N$ and 20 rounds, normalized impact was 1.011058 for adaptive weights from zero shortage, 1.383063 for adaptive weights from full shortage and 1.011744 for ordinary pro rata from full shortage. Adaptive weights from full shortage gave $D_N(1.15s)/q=0.688269$. These are single seeded observations. The bound above supplies the asymptotic argument.

This closes the requested internal review of the working paper. The calculations use synthetic orders. Formal proof verification, a comprehensive literature priority review and re-estimation from transaction data are outside this check.

### SHA-256 of the frozen files

~~~text
b842acf9257200556df24e4caafe2ed679b586acac8e8b55affa4826a47fffe0  GPC_V_Price_Impact.pdf
0c382ddac37746f69c210992a7310db020363abb55cce1d4a8998d8d8df2b7eb  Stable_Exponents.pdf
5265ea2eba428e5ea4b536cf9cf4efe2a2ac87b52204e5883ccbeacb88bf3400  GPC_V_Price_Impact.tex
a4e1bf2ca7b57a2672eeafb4b9418da4f2ddf2655c08f1835f8ee79db9047246  check_pass6.py
~~~
