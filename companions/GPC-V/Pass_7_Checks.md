# Stable Exponents of Market Impact

**Pass 7 · 17 December 2026**  
[Series paper](GPC_V_Price_Impact.pdf) · [Standalone copy](Stable_Exponents.pdf) · [Common source](GPC_V_Price_Impact.tex) · [Build and split](README.md#build-and-reproduce)

The starting point was [Pass 6, f7c5535](https://github.com/Siyuan-chat/generalized-price-coordinates/commit/f7c55350d6e79c6fb1e15b7b6a0031421d5985cb). Its series paper reproduced byte for byte before the final comparison.

## Reading the changes

The first edit covered the abstract, opening argument, Figures 1 and 4 and the first paragraph of Section 9. Both 77-page editions compiled and the displayed figures were inspected before the second edit. That edit refined the exposition, updated notation and appendix references, and added a journal layout.

- The opening separates allocation from delivery rights. In Section 1.2 the test for a linear term in supply is the **deliverable** mass at target, $D'(0+)=\Pr(X=0,Y_{\max}>0)$. Its implication for linear impact uses a finite positive price derivative.
- Figure 4(a) shows three separate experiments. The protected share changes access in Theorem 3.1. The restrictions in Section 4.3 concern families of primitives. The critical slope is a single condition in the linear family. At the same slope, the curved cap in Table 3 produces a different power. The last row shows an order scale in the proportional family of Proposition 6.3. Positive finite ratios retain both supply terms.
- Figure 4(b) changes the quote at fixed supply. Section 8.2 uses price as the independent variable to distinguish two specified limiting shapes with common origin and known exponent. Appendix M.1 retains the FIFO construction on intervals away from zero.
- Equation (8.6) follows from the two tails of a common shape with fixed scaled transition location. The vertical scale cancels without a sign-independence assumption. [Bucci et al., note 28](https://arxiv.org/pdf/1811.05230#page=5) and both Pass 6 editions already give $0.45\pm0.05$ and $-0.04\pm0.02$. The point-estimate difference of $0.49$ is incompatible with an exact fit at $\lambda=\delta=1/2$, which requires $0.25$. A statistical test would need compatible samples, price definitions and joint slope uncertainties.

## Source and reference checks

The main sections retain their order. The guide on page 37 covers A–P in order. Old I, J, K, L and M are now H, I, J, K and L. Old H becomes M. N–P keep their letters. All 162 label names survive. Exactly 31 numbers change, all by the specified appendix mapping.

An environment comparison covered nine theorems, 18 propositions, four lemmas, 35 proofs and one example. It allowed spacing, the equivalent divergent count conditions, the parenthesis in Theorem 3.1 and the three local variable substitutions in L.3. No other changes were found in these blocks. The finite variable $N^2q$ remains useful at the first ask in Appendix B. The participation rate is now $\vartheta$, full reset probability is $\rho$, and L.3 uses $\lambda_J,\kappa_J,\zeta_{\mathrm{in}}$ alongside the existing $\zeta_J$. The transfer verb in L.1 was present in Pass 6.

| Build | Pages | Bookmarks | Resolved internal links | Proof guide |
| --- | ---: | ---: | ---: | ---: |
| Series | 77 | 70 | 475 | 37 |
| Standalone | 77 | 70 | 475 | 37 |
| Journal | 78 | 71 | 477 | 37 |

Repeated builds at the fixed timestamp produced identical bytes. The final logs had no unresolved references, missing glyphs, warnings or box errors. All pages rendered and the fonts were embedded. The optional journal split preserved the rendered pages and all link targets. The main file has 56 pages and the supplementary file 22, with 87 cross-file links. Readers that block local cross-file links can use the combined journal build.

The R1 and Pass 2–6 checks ran with assertions enabled. Figures 2, 5 and 6 matched the embedded curves. All 11 archived comparisons matched. The replay and joint-market outputs retained SHA-256 prefixes 9d0dec10f1e2 and 890ca192c5c0. The historical review documents use their original appendix numbering.

## SHA-256 of working paper files

~~~text
2150a0ca1e505f976595e940a643c50fc8421c6d4ba08a86be9c8865bb26856c  GPC_V_Price_Impact.tex
d6a73f4fb8a20802736fc93034cf2ed2e514666e1a3011aea974d5eae5b187fe  GPC_V_Price_Impact.pdf
75115733159c3d20c6866e58fe5616cedc2b657a5fc8b74fee318c1fbf4488e5  Stable_Exponents.tex
6e892c5fc8e0efd4602170b734bc76ed14f47b7b4d4d3d07193fb8808e867173  Stable_Exponents.pdf
505a38f0926414194af89477207f8cd970e4910ead82695f3ac391ef5b91f3d7  Journal.tex
341aafd47856efb7aaaedd24bf4de25a405bbaa1a8e64860e6803249fb18077b  split_journal.py
~~~
