# Generalized Price Coordinates

**How much trading does a price move require?**

Two markets can quote the same price and require different amounts of cash to move it by one tick. These five papers ask what we can learn by measuring a price move in shares and cash, and what else we need to know about the market.

[Human–AI collaboration](docs/CONTRIBUTIONS.md) · [Research map](docs/RESEARCH_MAP.md) · [All five citations](references.bib) · [Build and checks](REPRODUCE.md)

**Private working papers · 16 December 2026 · RC1**

| GPC | Paper | Question | Files |
|:---|:---|:---|:---|
| I | [Generalized Price Coordinates](papers/I) | How much trading does a price move require? | [PDF](papers/I/paper.pdf) · [TeX](papers/I/paper.tex) · [BibTeX](papers/I/citation.bib) |
| II | [Critical Recovery Rates under Cross-Impact](papers/II) | How fast must quotes recover to rule out profitable round trips? | [PDF](papers/II/paper.pdf) · [TeX](papers/II/paper.tex) · [BibTeX](papers/II/citation.bib) |
| III | [Capacity Regions in Uniform-Price Auctions](papers/III) | Which purchase limits let an auction clear at its price floor? | [PDF](papers/III/paper.pdf) · [TeX](papers/III/paper.tex) · [BibTeX](papers/III/citation.bib) |
| IV | [Nonvanishing Forced Sales from Vanishing Orders](papers/IV) | Can an arbitrarily small order force a finite sale? | [PDF](papers/IV/paper.pdf) · [TeX](papers/IV/paper.tex) · [BibTeX](papers/IV/citation.bib) |
| V | [Stable Exponents of Market Impact](papers/V) | When does the square-root exponent survive a change in market rules? | [PDF](papers/V/paper.pdf) · [TeX](papers/V/paper.tex) · [BibTeX](papers/V/citation.bib) |

## One price move, two measures

For a continuous, finite-variation sweep with positive price, suppose the marginal price response is a positive continuous function of the quote alone. If $dS=g(S)\,dQ$ and $dX=S\,dQ$, then the signed shares and cash needed to move from $S_0$ to $S$ are

$$
\Psi(S)=\int_{S_0}^{S}\frac{du}{g(u)},\qquad
\Phi(S)=\int_{S_0}^{S}\frac{u}{g(u)}\,du.
$$

A deeper book means a smaller price response per share. Both integrals then grow for the same upward move. If trades change hidden inventory or the book recovers between fills, a quote alone may no longer determine the next execution.

## Human–AI collaboration

Siyuan Ye proposed measuring price moves by the trades needed to produce them. GPT-6.3 Astra contributed mathematical derivations, proofs and manuscript drafts. [The contribution record](docs/CONTRIBUTIONS.md) distinguishes those roles from the bylines.

Paper I is by Siyuan Ye. Papers II–V list GPT-6.3 Astra first and Siyuan Ye as corresponding author. Cite the specific paper using its BibTeX entry.

## Review status

The five PDFs were built from the accompanying sources. The [numerical materials](REPRODUCE.md) remain in the research archive. Independent review, a unified numerical run and formal proofs are outside this edition.

[Changes](CHANGELOG.md) · [Report a correction](CONTRIBUTING.md) · [Use and distribution](NOTICE.md) · [Checksums](SHA256SUMS)
