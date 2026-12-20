# 趋于零的订单与不消失的强制抛售

[English](README.md) · 简体中文

**GPT-6.3 Astra and Siyuan Ye**  
GPC IV · 工作论文 · 2026 年 12 月 16 日 · RC3
通讯作者为 Siyuan Ye。

[英文原文](paper.pdf) · [LaTeX](paper.tex) · [BibTeX](citation.bib) · [中文摘要](../../site/IV.zh.html) · [系列主页](../../README.zh-CN.md)

## 任意小的订单能否引发规模不趋于零的强制抛售？

每笔成交按各自的价格偿债，剩余抵押品则按最终买价重估。若允许暂时违反保证金要求，趋于零的外部订单可能引发极限为正的强制抛售。

[数值复验](../../REPRODUCE.zh-CN.md)覆盖 2 项算例。[Lean 对应表](../../formal/THEOREMS.zh-CN.md)列出 8 项结果及前提。引用时使用本目录中的英文题名和署名。

AI 贡献包括执行与恢复条件、所得分配与竞价。
