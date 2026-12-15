# Generalized Price Coordinates | Editorial verification

[Single-file LaTeX](Generalized_Price_Coordinates_figures_full.tex) · [Typeset manuscript](Generalized_Price_Coordinates.pdf) · [Compared revision](https://github.com/Siyuan-chat/generalized-price-coordinates/commit/73d6802c4c307e5ee4a2ef0480d41e6daead4b4b)

The editorial brief cites `ddcadadf`. The comparison uses `73d6802`, which includes the two subsequent revisions on matching, settlement and notation. The pass covers the abstract, introduction, all 21 numbered subsections in Sections 1–5, Appendix A.1–A.5, three figures and two tables.

## A. Register and headings

**Question marks fell from 25 to 0.** Both the merged source and the extracted PDF text have zero. The abstract is one paragraph of 235 words counting each inline mathematical expression as one unit (238 whitespace-separated source tokens). It defines GPC before describing the benchmarks, the pricing classification and the clearing results. The introduction retains Livermore, generalized coordinates in mechanics and the two settlement mechanisms. Table 1 now uses four declarative column headings and names five market settings.

The inventory below covers all 27 former headings affected. The number of `\paragraph` headings fell from 37 to 22. The three remarks have their own counter.

| Location | Former heading or headings | Disposition |
|---|---|---|
| Introduction, before Table 1 | The state problem. · Measuring price in transaction units. · What integrates and what remains. · From coordinates to financial thresholds. | Integrated into the opening argument |
| Introduction, after Table 1 | From order books to classical models. · Reconstructing a hedge. · Recovering depth from strategic demand. | Main results and organization. |
| 1.2 | Resource boundaries. | Incorporated into the discussion of the range of the notional coordinate |
| 1.3 | What a quote records. · When the ask determines a sweep. | The subsection opens with the book measures. The second heading becomes *Exact scalar closure.* |
| 1.3, after Proposition 6 | Previously unheaded | Remark 1, *Failure of scalar closure and domain compatibility* |
| 1.4 | The AFS book, resilience and two-sided trading · Matching at a fixed reference quote. · Two sides at the same midpoint. | *The Alfonsi–Fruth–Schied order book* · First paragraph integrated · *Two-sided books and midpoint insufficiency.* |
| 2.1 | How reciprocity forces linear cross-impact · What reversal identifies. | *Cross-impact reciprocity and linearity* · Remark 2, *Scope of the frozen-kernel test* |
| 2.3 | Linearizing the pricing equation with two coordinates · Which other impact laws admit this reduction? | *Two-coordinate linearization of permanent-impact pricing* · Transition integrated into the text |
| 3 and 3.4 | A hedge that moves the quote. · Initial endowment and settlement. | Section opening integrated · Remark 3, *Initial endowment and settlement conventions* |
| 3.5 | Scale of the illustration. | Numerical illustration. |
| 4 | Who determines market depth? · Strategic schedules. | Incorporated into the comparison of marginal settlement and uniform pricing, followed by the literature discussion |
| 4.5 | What remains after subtracting the logarithm? | Subleading asymptotics and the two-buyer intercept. |
| 5.1 | Three tests for a price coordinate | Three diagnostic criteria |
| 5.1, I–III | I. Is the quote a sufficient state? · II. Do the increments integrate? · III. Can the trader implement the result? | I. State sufficiency. · II. Integrability and potentials. · III. Economic reconstruction. |

## B. Defensive language and logical qualifications

**Zero new disclaimers.** The baseline and revision both returned zero matches for the prohibited disclaimer constructions, including `we do not claim`, `does not imply`, `is not asserted`, `does not establish equivalence`, `outside the scope`, `requires separate analysis` and `rather than claiming`. The review also covered section endings, literature comparisons, the text immediately following proofs and all three remarks.

| Location | Phrases checked | Editorial decision |
|---|---|---|
| Introduction and 1.3 | “without exhausting the book”, “retains only part”, “only the starting quote”, “rather than an externally specified impact equation”, “even if the depths agree” | State the common admissible domain and derive fills from price priority. Remark 1 gives the counterexamples. |
| 1.4 and 2.1 | “still requires both depletion states”, “only the initial kernel values”, “generates no impact”, “even if … a negative eigenvalue” | State the two-state requirement, the zero-rate normalization and the exact implication of symmetry in the frozen limit. |
| 2.2, 3 and 3.5 | “may have to track”, “must still reconstruct”, “with no external price move” | Specify the matrix-valued state, the inverse map and the fixed external price in the illustration. Remark 3 distinguishes endowment, settlement and liquidation. |
| 4 and 5 | “depends only on”, “may vary”, “more generally”, “Return to the two books” | Identify the dependence on buyer number, allow allocation shares to vary and state the conclusion for the common order domain. |
| Technical restrictions retained | “no cancellations”, “only half”, “generally depends”, “outside positive prices”, “may be heterogeneous”, “may represent”, “possibly improper”, “fail to integrate”, “cannot vanish in finite time” | These specify assumptions, model alternatives, domain conventions or mathematical implications. The term “without bound” describes a divergent integral. |
| Protected results and proofs | “if and only if”, “requires no growth condition”, “no absolutely continuous representation”, “no arbitrage”, “no larger than”, “without differentiating”, “no other finite obstruction”, “cannot cover” | Retained verbatim. Removing these qualifications would change a mathematical statement or argument. |

## C. Symbols, abbreviations and references

| Check | Result |
|---|---|
| First uses | The abstract and introduction independently define generalized price coordinates (GPC). Section 1.4 names Alfonsi, Fruth and Schied before using AFS. Section 2 expands PDE before Figure 1. Section 3.4 spells out stochastic differential equations. Corollary 16 identifies the Black–Scholes subscript. |
| Figures | Figure 2 spells out *at-the-money*. Figure 3 defines *boundary-value problem (BVP)* and retains all three parameter sets. |
| Flow and pricing | Section 1.1 retains *rate-independent*. The introduction displays the combination $c_0(\Psi-\theta)+c_1(\Phi+B)$ inline. Section 3.5 identifies $O_v(Kc^2)$ as the integrated quadratic remainder at fixed positive maturity. |
| Clearing | Section 4.2 points to Section 4.3, where the text following the aggregate equation defines $\mathcal L_N$. The new `subsec:eq-normal` and existing `subsec:eq-normal-form` both resolve to the same Section 4.3 destination on page 28. |
| Local notation | $D$ denotes displacement in 1.4 and the Gamma gap in pricing. $\mathcal D$ denotes aggregate depth. Section 4.3 explicitly resets $y$ to $F-S$. The holding $z_i$ is distinct from $\zeta_i=x_i/y$, log distance $L$ from the diagonal matrix $\Lambda$, and the execution weight $\gamma(t)$ from the normal density $\varphi$. |
| Derivatives | In A.2 and A.4, primes on schedules refer to $y$. In A.3 a dot uses $t=\log(y/y_{\rm ref})$. A.4 writes $ds/d\tau$ explicitly with $\tau=\log(Y/y)$. A.5 defines the dot anew as $d/dL$. |
| Appendix destinations | Section 4.5 names Appendix A for Theorem 26 and A.5 for the proof of Theorem 23 and the counterexample. Section 4.6 opens with Appendix A and links to Proposition 24 and Theorems 25–27. All destinations were checked in the PDF. |
| LaTeX | All 130 existing labels retain their numbers. The source has 131 labels, 72 `\ref` calls, 135 `\eqref` calls and 39 citation commands. Every earlier reference target remains present. All 253 internal PDF links resolve. Reflow moved some content between pages. |

## D. Mathematical invariants and build checks

**No theorem statement, hypothesis, proof step, displayed equation or numerical datum changed.** The comparison below uses the two complete merged sources. The audit checks preservation of the mathematics and reproducibility of the examples.

| Object | Verification |
|---|---|
| Statements and proofs | All 14 theorem, 10 proposition, 3 corollary and 27 proof environments are byte-identical, including their hypotheses and titles. Assumptions in surrounding prose were checked for domain, regularity, admissibility, settlement and boundary conventions. |
| Displayed mathematics | Exact matches for 70 `equation`, 5 `align`, 3 `align*` and 88 `\[ … \]` blocks. The additional inline notation identifies existing definitions, the noise combination and asymptotic orders. |
| Figures and tables | All five `tikzpicture` blocks match byte for byte, including the PGFPlots coordinates. Table 2 matches in full. Table 1 contains descriptive entries. All 434 decimal strings match in order. |
| Bibliography | The modular bibliography and the embedded bibliography each match their respective baselines. All 29 cited entries resolve. |
| Numerical checks | All five suites passed with 587 records. The figure and refinement scripts passed. Seven CSV and three JSON outputs match the baseline byte for byte. |
| Typesetting | Modular, merged and isolated single-file builds with pdfLaTeX and BibTeX each produced 39 pages with identical text and rasterized pages. No unresolved citations or references, missing glyphs or underfull or overfull boxes. The EPS converter logged the disabled shell escape setting. All diagrams use native TeX graphics. |
| Page checks | Theorem 12 remains complete on page 17 after removal of `samepage`, with a full preceding page. Figure 2 and Table 2 share page 26. Theorem 23 and Figure 3 share page 32. Appendix A.5 and the counterexample occupy page 37. |

The SHA-256 digest of the 54 statement and proof blocks concatenated in source order, without separators, is `62339709ffb1f19a755b66f8a72bc8dace0df194e87b18ed5acb110cff0d3667` in both files.
