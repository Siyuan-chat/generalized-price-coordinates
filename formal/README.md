# Lean proofs for GPC I–V

English · [简体中文](README.zh-CN.md)

[Theorem correspondence and limitations](THEOREMS.md) · [Proof modules](GPC) · [CI](../.github/workflows/lean.yml)

This library covers 39 named results in the five RC3 working papers. It separates statements proved from model primitives, reductions with explicit hypotheses and narrower cases. The manuscript references are checked against the source at this revision.

| Paper | Count | Starting point |
|---|---:|---|
| [I](GPC/I.lean) | 7 | Normalized coordinates and the bounded-variation mesh estimate |
| [IV](GPC/IV.lean) | 8 | First feasible sale and the discontinuous interior regime on a linear book |
| [II](GPC/II.lean) | 8 | Quadratic minimax, radial barrier and the smooth example |
| [III](GPC/III.lean) | 7 | Contact intervals, box faces and anchor bounds |
| [V](GPC/V.lean) | 9 | Depth integration, power transfer and uniqueness of a stable exponent |

## Reproduce

Use Bash, Git, Python 3 and Lean 4.19.0 via elan. The Lake manifest pins Mathlib at c44e0c8ee63ca166450922a373c7409c5d26b00b and fixes its transitive dependencies. From this directory run

~~~sh
bash check.sh --cache
~~~

This downloads the required Mathlib modules, builds the local library and checks the table and each named theorem. With dependencies already available use `bash check.sh`. On systems where the native cache binary cannot run, use the interpreted fetch before the regular check.

~~~sh
lake env lean --run .lake/packages/mathlib/Cache/Main.lean get $(awk '/^import Mathlib[.]/ {print $2}' GPC/Base.lean)
bash check.sh
~~~

The audit requests Lean's transitive axiom list for every mapped theorem. The allowlist is propext, Classical.choice and Quot.sound. The audit rejects missing or extra table entries, stale manuscript line labels, unapproved axioms and proof shortcuts. A result with a model assumption is proved **under that assumption**. A clean axiom report cannot certify that an economic interpretation matches a Lean definition.

The [numerical checks](../REPRODUCE.md) run separately. Auxiliary Theorem J belongs to a different research manuscript.
