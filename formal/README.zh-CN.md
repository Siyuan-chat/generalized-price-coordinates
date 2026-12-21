# Lean 复核指南

[English](README.md) · 简体中文

[定理对应表](THEOREMS.zh-CN.md) · [源码](GPC) · [工作流](../.github/workflows/lean.yml)

使用 Bash、Git、Python 3 和通过 elan 安装的 Lean 4.19.0。Lake 清单锁定 Mathlib 和传递依赖。在 formal 目录运行

~~~sh
bash check.sh --cache
~~~

已有依赖时用 `bash check.sh`。若系统无法运行原生缓存工具，可先执行英文指南给出的解释执行命令。审计逐项检查 39 个结果、论文行号与标签、证明捷径及传递公理，只允许 propext、Classical.choice 和 Quot.sound。依赖额外假设的结论只在这些假设下成立。公理检查不验证经济解释。
