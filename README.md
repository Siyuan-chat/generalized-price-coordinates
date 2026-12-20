# Generalized Price Coordinates

English · [简体中文](README.zh-CN.md)

[Read the papers](#working-papers) · [Results and evidence](docs/RESULTS_AND_EVIDENCE.md) · [Status](docs/STATUS.md) · [Versions](docs/VERSIONS.md) · [Local site](site/README.md) · [GPC I–V · 39 revised lessons in English and Mandarin](video/README.md)

Open the [home page](site/index.html) after extraction. The [site guide](site/README.md) also explains how to build a standalone reading edition.

**How much trading does a price move require?**

Two markets can quote the same price and require different amounts of cash to move it by one tick. These five papers ask what we can learn by measuring a price move in shares and cash, and what else we need to know about the market.

[Human–AI collaboration](docs/CONTRIBUTIONS.md) · [Research map](docs/RESEARCH_MAP.md) · [All five citations](references.bib) · [Lean proofs](formal/THEOREMS.md) · [Numerical checks](REPRODUCE.md)

## Working papers

**Private working papers · 16 December 2026 · RC3**

| GPC | Paper and authors | Question | Files |
|:---|:---|:---|:---|
| I | [Generalized Price Coordinates](papers/I)<br>Siyuan Ye | How much trading does a price move require? | [PDF](papers/I/paper.pdf) · [TeX](papers/I/paper.tex) · [BibTeX](papers/I/citation.bib) |
| II | [Critical Recovery Rates under Cross-Impact](papers/II)<br>GPT-6.3 Astra and Siyuan Ye | How fast must quotes recover to rule out profitable round trips? | [PDF](papers/II/paper.pdf) · [TeX](papers/II/paper.tex) · [BibTeX](papers/II/citation.bib) |
| III | [Capacity Regions in Uniform-Price Auctions](papers/III)<br>GPT-6.3 Astra and Siyuan Ye | Which purchase limits let an auction clear at its price floor? | [PDF](papers/III/paper.pdf) · [TeX](papers/III/paper.tex) · [BibTeX](papers/III/citation.bib) |
| IV | [Nonvanishing Forced Sales from Vanishing Orders](papers/IV)<br>GPT-6.3 Astra and Siyuan Ye | Can an arbitrarily small order force a finite sale? | [PDF](papers/IV/paper.pdf) · [TeX](papers/IV/paper.tex) · [BibTeX](papers/IV/citation.bib) |
| V | [Stable Exponents of Market Impact](papers/V)<br>GPT-6.3 Astra and Siyuan Ye | When does the square-root exponent survive a change in market rules? | [PDF](papers/V/paper.pdf) · [TeX](papers/V/paper.tex) · [BibTeX](papers/V/citation.bib) |

Siyuan Ye is the corresponding author for II–V. The collection citation describes the project. For attribution, use the BibTeX file in each row.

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

## Formal verification

[Theorem map](formal/THEOREMS.md) · [Lean sources and build](formal) · [Proof workflow](.github/workflows/lean.yml)

The Lean library checks 39 selected results across I–V. For example, [Paper IV](formal/GPC/IV.lean) constructs the first feasible sale on a linear book and proves a positive limiting sale between the exposure thresholds. The map identifies additional assumptions, special cases and open proof obligations for each paper.

## Numerical replication

[Run all five papers](REPRODUCE.md) · [Source and inputs](checks) · [GitHub Actions](.github/workflows/reproduce.yml)

After installing the pinned Python 3.12 dependencies, run `python checks/run.py --all`. The 29 cases include checks against printed values and regenerated figures. Each run writes a new summary and per-paper evidence. The separate archival seller panel is optional. These finite checks complement the analytical arguments. Independent review remains open.

[Changes](CHANGELOG.md) · [Report a correction](CONTRIBUTING.md) · [Use and distribution](NOTICE.md) · [Checksums](SHA256SUMS)
