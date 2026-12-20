# 广义价格坐标

[English](README.md) · 简体中文

**推动价格变动，需要多少交易？**

两个市场的报价都从 100 美元涨到 110 美元。如果连续扫单期间没有补单，且每上涨一美元分别要买入 30 股和 60 股，那么两边的成交均价都是 105 美元，但需要的资金分别是 31,500 美元和 63,000 美元。

[GPC I–V 精修版 · 39 课中英文视频](video/README.zh-CN.md) · [本地研究主页](site/README.zh-CN.md) · [研究脉络](docs/RESEARCH_MAP.zh-CN.md) · [数值复验](REPRODUCE.zh-CN.md) · [Lean 证明](formal/README.zh-CN.md)

完整仓库解压后打开[中文首页](site/index.zh.html)。只需论文与证据时，可按[网站构建说明](site/README.zh-CN.md)生成独立的轻量阅读包。

## 五篇工作论文

私有审阅版 RC3 · 2026 年 12 月 16 日。第一篇由 Siyuan Ye 独立署名，第二至五篇由 GPT-6.3 Astra 第一署名，Siyuan Ye 为通讯作者。[贡献记录](docs/CONTRIBUTIONS.zh-CN.md)列明研究分工。请按每篇论文的英文 BibTeX 引用。

| 编号 | 论文 | 研究问题 | 数值复验 | Lean 结果 |
|---|---|---|---:|---:|
| I | [广义价格坐标](papers/I/README.zh-CN.md) · [PDF](papers/I/paper.pdf) | 推动价格变动，需要多少交易？ | 4 | 7 |
| II | [交叉冲击下的临界恢复速率](papers/II/README.zh-CN.md) · [PDF](papers/II/paper.pdf) | 报价要恢复多快，才能排除有利可图的往返交易？ | 2 | 8 |
| III | [统一价格拍卖中的容量区域](papers/III/README.zh-CN.md) · [PDF](papers/III/paper.pdf) | 哪些购买上限能让拍卖在底价成交指定数量？ | 8 | 7 |
| IV | [趋于零的订单与不消失的强制抛售](papers/IV/README.zh-CN.md) · [PDF](papers/IV/paper.pdf) | 任意小的订单能否引发规模不趋于零的强制抛售？ | 2 | 8 |
| V | [市场冲击的稳定指数](papers/V/README.zh-CN.md) · [PDF](papers/V/paper.pdf) | 改变市场规则后，平方根指数何时依然成立？ | 13 | 9 |

## 一段价格变动，两种度量

设每股引起的边际价格响应只依赖报价，连续且为正。固定参考价格后，纯扫单的股数坐标和现金坐标为

$$
\Psi(S)=\int_{S_0}^{S}\frac{du}{g(u)},\qquad
\Phi(S)=\int_{S_0}^{S}\frac{u}{g(u)}\,du.
$$

订单簿越深，单位成交引起的报价变化越小，同样的涨幅需要更多股数和资金。若交易改变隐藏库存，或订单簿在成交之间恢复，单靠报价可能无法预测下一笔成交。

## 如何核对结果

[数值程序](checks)覆盖 29 项算例。[定理对应表](formal/THEOREMS.zh-CN.md)列出 39 项选定的 Lean 结果。各项前提、特例与论文未覆盖部分见[证据指南](docs/RESULTS_AND_EVIDENCE.zh-CN.md)。独立评审尚未完成。

[状态](docs/STATUS.zh-CN.md) · [版本](docs/VERSIONS.zh-CN.md) · [更新记录](CHANGELOG.zh-CN.md) · [报告更正](CONTRIBUTING.zh-CN.md) · [使用与分发](NOTICE.zh-CN.md) · [校验和](SHA256SUMS)
