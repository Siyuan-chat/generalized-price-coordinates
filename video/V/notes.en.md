# GPC V · Stable exponents of market impact

[简体中文](notes.md) · [Bilingual player](../../site/index.html#films-v) · [Read online](../../site/read-V.html) · [Reproduce](../../checks/V/)

Based on the [paper](../../papers/V/paper.tex) at main commit 9125945. Mandarin uses Kokoro Xiaoyi. English mixes Heart and Sarah. Each edition has its own timing and diagrams with LaTeX equations.

| Film | Paper | Question |
|---|---|---|
| [Stable exponents of market impact](GPC-V-Overview.mp4) | V | What happens when size quadruples? |
| [From inventories to prices](GPC-V-Section-1.mp4) | § 1 | Why measure above the first ask? |
| [Preparing the auction](GPC-V-Section-2.mp4) | § 2 | How do ideal sales differ from fills? |
| [Who gets to trade?](GPC-V-Section-3.mp4) | § 3–4 | How can the queue create an atom at zero? |
| [Stability and other powers](GPC-V-Section-4.mp4) | § 5.1–5.2 | What changes are admissible? |
| [Finite markets and transitions](GPC-V-Section-5.mp4) | § 5.3 | Can a finite sample resolve the transition? |
| [Signed returns in a noisy window](GPC-V-Section-6.mp4) | § 6 | When does a square root look linear? |
| [Testing powers against trading rules](GPC-V-Section-7.mp4) | § 7–8 | Can a power be excluded across all scenarios? |
| [Simulations and published curves](GPC-V-Section-8.mp4) | § 9–10 | Why does the error ranking change? |

## A fourfold order

Each seller supplies the part of the normalized premium above its shortage. For a zero lower endpoint, integrating the active fraction and inverting depth gives the premium above the first ask.

$$D(p)=\int_0^p H(u)\,du,\qquad I(q)=bD^{-1}(q).$$

In §9, $m=2$, $a_D=b=1$, $d=1/16$, $F(l)=2l-l^2$ and $\rho=1/2$. Under protected access from round two, $H(p)\sim 2p$. Under persistent rationing with fixed FIFO over many rounds, $H(0)\to 1-d/\mu\approx0.4933$.

Evaluate the two leading terms at 0.0001 and 0.0004. The square root gives 0.01 and 0.02. Multiplying by 2.03 gives 0.000203 and 0.000812. These calculations illustrate asymptotics. The simulation in §9 uses 65,536 pairs and 60 rounds.

## What can change?

For independent residuals and tasks with local powers $\nu,\alpha$, inventory and financing marginal powers $\lambda,\sigma$ yield $\delta=\lambda/(1+\nu+\alpha\min(1,\lambda/\sigma))$. The dynamics must separately justify the residual law. Uniqueness of the stable positive power is relative to the weighted primitive space of §5.1.

For divisible shares the protected limit requires $N\sqrt q\to\infty$. In the three independent-pair experiments of §5.3 the corresponding transition counts scale as $Ne^2$, $Ne$ and $N\sqrt e$.

## A measurement check

With fair independent signs and common feasible states, compare $q$ to $a=\chi\sqrt r$. For $q/a\to0$ the averaged response scales as $qa^{\delta-1}$ under §6. A linear response divided by a square root doubles over a fourfold range. The best worst relative error is $(2-1)/(2+1)=1/3$.

Compare omitted-bin RMSE within rows only. The US ranking changes at the narrower cutoff. Identifying priority would require allocation and inventory records alongside a common price baseline.

| Sample | Bins | Flow average | Mixed depth | Logarithm |
|---|---|---|---|---|
| Tokyo | 41 | 0.0330 | 0.0827 | 0.3378 |
| US | 90 | 0.0522 | 0.0570 | 0.0647 |
| US up to 1% | 75 | 0.0556 | 0.0527 | 0.0572 |
