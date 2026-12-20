# 交叉冲击下的临界恢复速率

[English](README.md) · 简体中文

**GPT-6.3 Astra and Siyuan Ye**  
GPC II · 工作论文 · 2026 年 12 月 16 日 · RC3
通讯作者为 Siyuan Ye。

[英文原文](paper.pdf) · [LaTeX](paper.tex) · [BibTeX](citation.bib) · [中文摘要](../../site/II.zh.html) · [系列主页](../../README.zh-CN.md)

## 报价要恢复多快，才能排除有利可图的往返交易？

即使所有报价均已恢复，交易者仍可能需要平仓。对库存回到原点的交易，速率上限会改变恢复阈值。在局部双资产模型中，临界下确界本身仍可能容许负成本交易。

[数值复验](../../REPRODUCE.zh-CN.md)覆盖 2 项算例。[Lean 对应表](../../formal/THEOREMS.zh-CN.md)列出 8 项结果及前提。引用时使用本目录中的英文题名和署名。

AI 贡献包括往返成本分解、恢复阈值和隐藏状态的储能检验。
