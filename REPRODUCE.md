# Reproducing GPC I–V

English · [简体中文](REPRODUCE.zh-CN.md)

## Run the five papers

Use CPython 3.12 from the collection root. The first installation requires access to Python wheels. The calculations then run offline.

~~~sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install --only-binary=:all: -r checks/requirements.txt
python -m pip check
python checks/run.py --all
~~~

To check one paper use `python checks/run.py --paper III`. Roman numerals I through V are accepted. `--output DIR` selects the parent of a new run directory. Keep assertions enabled. The runner sets single-threaded BLAS and uses a headless plotting backend.

Each run prints its evidence directory. Open **summary.json** there. A successful run ends with PASS and exits zero. Each case gets up to 20 minutes. A failed case retains its diagnostic and the runner continues through the remaining cases before exiting nonzero. A RUNNING summary is incomplete. Numerical comparisons and sampled cases do not establish general proofs.

## Coverage

| Paper | Cases | Numerical evidence |
|---|---:|---|
| [I](papers/I) | 4 | Pure sweeps, benchmark identities, pricing, strategic clearing, refinements and six curve datasets from Figures 2 and 3 |
| [II](papers/II) | 2 | Inventory-neutral paths, rate threshold, adjusted traversal and hidden memory. The appendix table is checked against 16 scaled costs and four limits. |
| [III](papers/III) | 8 | Equilibrium, many buyers, capacity, boundaries, entry blocks, forward sensitivities and both PGFPlots tables (91 and 25 rows) |
| [IV](papers/IV) | 2 | Three execution histories, turning point, ledger identities, small pulses, proceeds allocation, injection and deviations |
| [V](papers/V) | 13 | Matching, stability, finite markets, audit cases, sample comparisons and both figure PDFs. Includes auxiliary checks for earlier notes and the G–H extension. |

The [runner](checks/run.py) enumerates cases. [Revision checks](checks/revision.py) add independent calculations for I–IV. [Printed values](checks/printed.py) are read from the actual manuscripts. Curve coordinates allow relative error 6e-8 and absolute error 1e-13. The II table permits 5.1e-6 absolute error. III permits one last displayed digit. IV checks each balance to 1e-9. V reproduces the grid bounds to six decimals and the three printed rows of eight-fold errors to four decimals. Archived CSV comparisons preserve labels and counts and allow 1.1e-6 absolute or 2e-8 relative float differences. Figure files are regenerated and checked for PDF output, not compared byte for byte.

## Inputs and scope

The [private research snapshot](https://github.com/Siyuan-chat/generalized-price-coordinates/tree/432b7054de7fca77fa8e9d2a6904a2b801346ab6) holds the original scripts under reproduce, companions/verification and companions/GPC-V/research. The historical sharp-friction draft is outside this collection.

[Paper V inputs](checks/V/data) are digitized figure coordinates from the archive GPC_Crossover_Test_reproduction.zip (Git blob 8076d146c3b6039dc0c1d72f8ae150eb75d229e1). Tokyo uses Sato and Kanazawa, Figure S17(b). US uses Bucci et al., Figure 1, with inset coordinates for a supplementary comparison. The scores compare shapes within each sample. They do not identify a trading mechanism. Files alongside the scripts are archived reference outputs. Recomputed files go to the run directory.

### Optional historical seller panel

Note 09 uses separate [experimental records](https://github.com/asikist/inverse_experimental_markets/blob/e0eb05779abf52efcbfe95bf85b5c1bd32efcf69/data/Data.csv). Keep the raw CSV outside the repository. Run `python checks/run.py --paper V --panel /path/to/Data.csv` to add this check. The script verifies the SHA-256 digest before reading records, then compares the aggregate table against panel.csv. The five manuscripts and CI require no seller records.

## GitHub Actions

[The workflow](.github/workflows/reproduce.yml) checks the snapshot, installs pinned packages and runs one job per paper with read-only repository permissions. Review the five job conclusions and their private evidence artifacts. No publishing step is included.

## Build and check the working papers

Run from the collection root with Tectonic 0.17.0. The first build may download TeX packages. Each paper gets a fresh output directory so embedded bibliographies cannot collide.

~~~sh
sh build.sh
~~~

The rebuilt PDFs are under build/I through build/V. Paper V needs priority.pdf and stability.pdf beside its TeX file. Check the distributed files before editing with `shasum -a 256 -c SHA256SUMS`. Fresh builds may differ in timestamps and PDF identifiers.

