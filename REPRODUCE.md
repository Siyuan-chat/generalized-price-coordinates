# Build and check the working papers

Run from the collection root with Tectonic 0.17.0. The first build may download TeX packages. Each paper gets a fresh output directory so embedded bibliographies cannot collide.

~~~sh
sh build.sh
~~~

The rebuilt PDFs are under build/I through build/V. Paper V needs priority.pdf and stability.pdf beside its TeX file. Check the distributed files before editing with `shasum -a 256 -c SHA256SUMS`. Fresh builds may differ in timestamps and PDF identifiers.

## Numerical evidence at the frozen research revision

| Paper | Private archive | Scope |
|---|---|---|
| I | [Computational companion](https://github.com/Siyuan-chat/generalized-price-coordinates/tree/432b7054de7fca77fa8e9d2a6904a2b801346ab6/reproduce) | Synthetic examples and figure data |
| II–IV | [Shared checks](https://github.com/Siyuan-chat/generalized-price-coordinates/tree/432b7054de7fca77fa8e9d2a6904a2b801346ab6/companions/verification) | Cross-impact, capacity, equilibrium and execution scripts |
| V | [Matching and stability](https://github.com/Siyuan-chat/generalized-price-coordinates/tree/432b7054de7fca77fa8e9d2a6904a2b801346ab6/companions/GPC-V/research) | Start with verify_close.py and verify_stability.py. Panel work requires a separate data file. |

Use the original directory structure for these scripts. The archive also contains exploratory work. No claim of complete theorem coverage or a fresh numerical run accompanies RC1.
