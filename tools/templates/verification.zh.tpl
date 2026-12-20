<!DOCTYPE html>
<html lang="zh-CN"><meta charset="utf-8"/><meta content="width=device-width, initial-scale=1" name="viewport"/><meta content="noindex,nofollow,noarchive" name="robots"/><meta content="default-src 'self'; object-src 'none'; connect-src 'none'; base-uri 'none'" http-equiv="Content-Security-Policy"/><title>复验与证明 · GPC</title><link href="style.css" rel="stylesheet"/>
@@header@@<main class="wrap"><div class="reading"><section><small>RC3 · 2026 年 12 月 16 日</small><h1>复验与证明</h1><p>Ubuntu 上通过了 29 项数值复验。Lean 4.19 在 macOS 和 Ubuntu 上检查了 39 项选定结果。验证范围限于列明的命题和算例，独立评审尚未完成。</p><div class="actions"><a class="btn" href="#pI">GPC I</a><a class="btn" href="#pII">GPC II</a><a class="btn" href="#pIII">GPC III</a><a class="btn" href="#pIV">GPC IV</a><a class="btn" href="#pV">GPC V</a></div>
<h3>复验研究结果</h3><p>下载并解压仓库，从根目录开始。初次安装需要联网。使用 Python 3.12，并通过 elan 安装 Lean。</p><div class="actions"><a class="btn dark" href="../README.zh-CN.md">仓库指南 →</a><a class="btn" href="../docs/RESULTS_AND_EVIDENCE.zh-CN.md">证据指南 →</a></div>
<h4>数值复验</h4><pre>python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install --only-binary=:all: -r checks/requirements.txt
python -m pip check
python checks/run.py --all</pre><p>将 <code>--all</code> 替换为 <code>--paper IV</code> 即可只运行第四篇。查看新输出目录中的 summary.json。历史卖方数据面板为可选项。</p><a class="text" href="../REPRODUCE.zh-CN.md">数值复验指南 ↓</a>
<h4>Lean 证明</h4><pre>cd formal
bash check.sh --cache</pre><p>“精确”仅指列明的命题。“有条件”需要额外前提。“特例”只覆盖更窄的模型。审计只允许 propext、Classical.choice 和 Quot.sound。</p><a class="text" href="../formal/THEOREMS.zh-CN.md">定理对应表 ↓</a>   <a class="text" href="../formal/README.zh-CN.md">构建说明 ↓</a><p>GitHub Actions · 私有快照 f9ac5df7<br/>Lean 运行 50564052688 · 数值运行 50564052668</p></section><section id="pI"><small>GPC I / 基础理论</small><h2><a href="I.zh.html">广义价格坐标 ↗</a></h2><h4>通过 4 项数值复验</h4><p> 纯扫单、经典恒等式、定价、策略出清、细化结果及图 2 和图 3 的六组曲线数据。 </p><details><summary>RC3 本地算例 · 耗时（秒）</summary><pre>I run PASS 1.24
I check_refinements PASS 0.9
I figure_data PASS 0.46
I revision PASS 0.91</pre></details><h4>7 项 Lean 结果</h4><a class="text" href="../formal/GPC/I.lean">Lean 源码 ↓</a>   <a class="text" href="../papers/I/paper.tex">论文源文件 ↓</a>@@claims_I@@</section><section id="pII"><small>GPC II / 交叉冲击</small><h2><a href="II.zh.html">交叉冲击下的临界恢复速率 ↗</a></h2><h4>通过 2 项数值复验</h4><p> 库存中性路径、速率阈值、调整后的遍历与隐藏记忆。核对附表的 16 个缩放成本与 4 个极限。 </p><details><summary>RC3 本地算例 · 耗时（秒）</summary><pre>II check_cross_impact PASS 1.43
II revision PASS 3.38</pre></details><h4>8 项 Lean 结果</h4><a class="text" href="../formal/GPC/II.lean">Lean 源码 ↓</a>   <a class="text" href="../papers/II/paper.tex">论文源文件 ↓</a>@@claims_II@@</section><section id="pIII"><small>GPC III / 拍卖</small><h2><a href="III.zh.html">统一价格拍卖中的容量区域 ↗</a></h2><h4>通过 8 项数值复验</h4><p> 均衡、多买方、容量、边界、入场大单、前向敏感性及两张 PGFPlots 表（91 行和 25 行）。 </p><details><summary>RC3 本地算例 · 耗时（秒）</summary><pre>III check_equilibrium PASS 1.82
III check_many_buyers PASS 8.59
III check_capacity PASS 13.65
III check_boundary PASS 15.13
III check_entry_blocks PASS 0.56
III figure PASS 0.38
III region PASS 4.28
III revision PASS 1.88</pre></details><h4>7 项 Lean 结果</h4><a class="text" href="../formal/GPC/III.lean">Lean 源码 ↓</a>   <a class="text" href="../papers/III/paper.tex">论文源文件 ↓</a>@@claims_III@@</section><section id="pIV"><small>GPC IV / 强制抛售</small><h2><a href="IV.zh.html">趋于零的订单与不消失的强制抛售 ↗</a></h2><h4>通过 2 项数值复验</h4><p> 三条执行历史、转折点、账本恒等式、小脉冲、收入分配、注资和偏离。 </p><details><summary>RC3 本地算例 · 耗时（秒）</summary><pre>IV gpc_execution_checks PASS 0.25
IV revision PASS 0.55</pre></details><h4>8 项 Lean 结果</h4><a class="text" href="../formal/GPC/IV.lean">Lean 源码 ↓</a>   <a class="text" href="../papers/IV/paper.tex">论文源文件 ↓</a>@@claims_IV@@</section><section id="pV"><small>GPC V / 市场冲击</small><h2><a href="V.zh.html">市场冲击的稳定指数 ↗</a></h2><h4>通过 13 项数值复验</h4><p> 撮合、稳定性、有限市场、审计算例、样本对照和两幅 PDF 图，含早期笔记及 G–H 扩展的辅助检查。 </p><details><summary>RC3 本地算例 · 耗时（秒）</summary><pre>V verify_close PASS 0.44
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
V verify_gh PASS 13.84</pre></details><h4>9 项 Lean 结果</h4><a class="text" href="../formal/GPC/V.lean">Lean 源码 ↓</a>   <a class="text" href="../papers/V/paper.tex">论文源文件 ↓</a>@@claims_V@@</section></div></main>
@@footer@@<script src="navigation.js"></script></html>