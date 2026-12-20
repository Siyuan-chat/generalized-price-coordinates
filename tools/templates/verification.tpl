<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width, initial-scale=1"><meta name=robots content="noindex,nofollow,noarchive"><meta http-equiv="Content-Security-Policy" content="default-src 'self'; object-src 'none'; connect-src 'none'; base-uri 'none'"><title>Verification · GPC</title><link rel=stylesheet href=style.css>
@@header@@<main class=wrap><div class=reading><section><small>RC3 · 16 December 2026</small><h1>Verification</h1><p>29 numerical cases passed on Ubuntu. Lean 4.19 checked 39 selected results on macOS and Ubuntu. These checks cover specific claims and examples. Independent review remains open.</p><div class=actions><a class=btn href="#pI">GPC I</a><a class=btn href="#pII">GPC II</a><a class=btn href="#pIII">GPC III</a><a class=btn href="#pIV">GPC IV</a><a class=btn href="#pV">GPC V</a></div>
<h3>Reproduce the results</h3><p>Download the repository archive and start in the collection root. Initial setup needs internet access. Use Python 3.12 and install Lean through elan.</p><div class=actions><a class="btn dark" href=../README.md>Collection guide →</a><a class=btn href=../docs/RESULTS_AND_EVIDENCE.md>Evidence guide →</a></div>
<h4>Numerical replication</h4><pre>python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install --only-binary=:all: -r checks/requirements.txt
python -m pip check
python checks/run.py --all</pre><p>Replace <code>--all</code> with <code>--paper IV</code> to run a single paper. Inspect summary.json in the new output directory. The archival seller panel is optional.</p><a class=text href=../REPRODUCE.md>Numerical guide ↓</a>
<h4>Lean proofs</h4><pre>cd formal
bash check.sh --cache</pre><p>Exact refers to the listed claim. Conditional results require additional inputs. Special cases use a narrower model. The audit permits only propext, Classical.choice and Quot.sound.</p><a class=text href=../formal/THEOREMS.md>Theorem map ↓</a> &nbsp; <a class=text href=../formal/README.md>Build notes ↓</a><p>GitHub Actions · private snapshot f9ac5df7<br>Lean run 50564052688 · Numerical run 50564052668</p></section><section id="pI"><small>GPC I / Foundations</small><h2><a href="I.html">Generalized Price Coordinates ↗</a></h2><h4>4 numerical checks passed</h4><p> Pure sweeps, benchmark identities, pricing, strategic clearing, refinements and six curve datasets from Figures 2 and 3 </p><details><summary>Local RC3 cases · elapsed seconds</summary><pre>I run PASS 1.24
I check_refinements PASS 0.9
I figure_data PASS 0.46
I revision PASS 0.91</pre></details><h4>7 Lean results</h4><a class=text href=../formal/GPC/I.lean>Lean source ↓</a> &nbsp; <a class=text href=../papers/I/paper.tex>Manuscript source ↓</a>@@claims_I@@</section><section id="pII"><small>GPC II / Cross-impact</small><h2><a href="II.html">Critical Recovery Rates under Cross-Impact ↗</a></h2><h4>2 numerical checks passed</h4><p> Inventory-neutral paths, rate threshold, adjusted traversal and hidden memory. The appendix table is checked against 16 scaled costs and four limits. </p><details><summary>Local RC3 cases · elapsed seconds</summary><pre>II check_cross_impact PASS 1.43
II revision PASS 3.38</pre></details><h4>8 Lean results</h4><a class=text href=../formal/GPC/II.lean>Lean source ↓</a> &nbsp; <a class=text href=../papers/II/paper.tex>Manuscript source ↓</a>@@claims_II@@</section><section id="pIII"><small>GPC III / Auctions</small><h2><a href="III.html">Capacity Regions in Uniform-Price Auctions ↗</a></h2><h4>8 numerical checks passed</h4><p> Equilibrium, many buyers, capacity, boundaries, entry blocks, forward sensitivities and both PGFPlots tables (91 and 25 rows) </p><details><summary>Local RC3 cases · elapsed seconds</summary><pre>III check_equilibrium PASS 1.82
III check_many_buyers PASS 8.59
III check_capacity PASS 13.65
III check_boundary PASS 15.13
III check_entry_blocks PASS 0.56
III figure PASS 0.38
III region PASS 4.28
III revision PASS 1.88</pre></details><h4>7 Lean results</h4><a class=text href=../formal/GPC/III.lean>Lean source ↓</a> &nbsp; <a class=text href=../papers/III/paper.tex>Manuscript source ↓</a>@@claims_III@@</section><section id="pIV"><small>GPC IV / Forced sales</small><h2><a href="IV.html">Nonvanishing Forced Sales from Vanishing Orders ↗</a></h2><h4>2 numerical checks passed</h4><p> Three execution histories, turning point, ledger identities, small pulses, proceeds allocation, injection and deviations </p><details><summary>Local RC3 cases · elapsed seconds</summary><pre>IV gpc_execution_checks PASS 0.25
IV revision PASS 0.55</pre></details><h4>8 Lean results</h4><a class=text href=../formal/GPC/IV.lean>Lean source ↓</a> &nbsp; <a class=text href=../papers/IV/paper.tex>Manuscript source ↓</a>@@claims_IV@@</section><section id="pV"><small>GPC V / Market impact</small><h2><a href="V.html">Stable Exponents of Market Impact ↗</a></h2><h4>13 numerical checks passed</h4><p> Matching, stability, finite markets, audit cases, sample comparisons and both figure PDFs. Includes auxiliary checks for earlier notes and the G–H extension. </p><details><summary>Local RC3 cases · elapsed seconds</summary><pre>V verify_close PASS 0.44
V verify_stability PASS 14.95
V verify_ab PASS 2.4
V verify_cd PASS 0.9
V verify_e PASS 1.01
V verify_f PASS 0.63
V verify_audit PASS 0.56
V verify PASS 19.14
V compare_e PASS 0.75
V compare_impact PASS 1.0
V plot_close PASS 1.11
V plot_stability PASS 0.47
V verify_gh PASS 13.84</pre></details><h4>9 Lean results</h4><a class=text href=../formal/GPC/V.lean>Lean source ↓</a> &nbsp; <a class=text href=../papers/V/paper.tex>Manuscript source ↓</a>@@claims_V@@</section></div></main>
@@footer@@<script src="navigation.js"></script></html>