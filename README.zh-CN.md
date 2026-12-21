# 广义价格坐标

**[研究主页](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html)** · [English](README.md) · 简体中文

**推动价格变动，需要多少交易？**

两个市场的报价都从 100 美元涨到 110 美元。如果连续扫单期间没有补单，且每上涨一美元分别要买入 30 股和 60 股，那么两边的成交均价都是 105 美元，但需要的资金分别是 31,500 美元和 63,000 美元。

[GPC I–V 精修版 · 39 课中英文视频](video/README.zh-CN.md) · [本地研究主页](site/README.zh-CN.md) · [研究脉络](docs/RESEARCH_MAP.zh-CN.md) · [数值复验](REPRODUCE.zh-CN.md) · [Lean 证明](formal/README.zh-CN.md)

完整仓库解压后打开[中文首页](site/index.zh.html)。只需论文与证据时，可按[网站构建说明](site/README.zh-CN.md)生成独立的轻量阅读包。

<!-- lessons -->
## 双语视频课程

五篇概览 · [字幕与算例](video/README.zh-CN.md)

| 课程 | 中文 | English |
|:---|:---:|:---:|
| **I**　推动价格需要多少钱？ | [▶ 05:34](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=I&film=0#films) | [▶ 06:08](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=I&film=0#films) |
| **II**　什么样的往返交易才安全？ | [▶ 03:20](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=II&film=0#films-ii) | [▶ 03:28](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=II&film=0#films-ii) |
| **III**　收紧上限，谁会买不满？ | [▶ 03:30](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=III&film=0#films-iii) | [▶ 03:32](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=III&film=0#films-iii) |
| **IV**　微小订单为何触发四股抛售？ | [▶ 03:24](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=IV&film=0#films-iv) | [▶ 03:31](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=IV&film=0#films-iv) |
| **V**　市场冲击的稳定指数 | [▶ 03:32](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=V&film=0#films-v) | [▶ 03:30](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=V&film=0#films-v) |

<details>
<summary>展开 34 节分课</summary>

| **I.1**　从预算反推价格 | [▶ 03:05](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=I&film=1#films) | [▶ 03:50](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=I&film=1#films) |
| **I.2**　订单簿深度与两种坐标 | [▶ 02:54](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=I&film=2#films) | [▶ 03:35](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=I&film=2#films) |
| **I.3**　最优执行 | [▶ 02:19](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=I&film=3#films) | [▶ 02:58](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=I&film=3#films) |
| **I.4**　期权对冲与反馈 | [▶ 02:41](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=I&film=4#films) | [▶ 03:22](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=I&film=4#films) |
| **I.5**　策略性出清 | [▶ 02:19](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=I&film=5#films) | [▶ 02:56](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=I&film=5#films) |
| **I.6**　理论的适用边界 | [▶ 02:26](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=I&film=6#films) | [▶ 02:55](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=I&film=6#films) |
| **II.1**　持仓闭合与相对成本 | [▶ 02:08](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=II&film=1#films-ii) | [▶ 02:25](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=II&film=1#films-ii) |
| **II.2**　局部临界恢复率 | [▶ 02:05](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=II&film=2#films-ii) | [▶ 02:18](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=II&film=2#films-ii) |
| **II.3**　临界点与时间分配 | [▶ 02:00](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=II&film=3#films-ii) | [▶ 02:13](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=II&film=3#films-ii) |
| **II.4**　固定区域的回路检验 | [▶ 02:01](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=II&film=4#films-ii) | [▶ 02:11](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=II&film=4#films-ii) |
| **II.5**　隐藏状态与储能检验 | [▶ 02:11](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=II&film=5#films-ii) | [▶ 02:20](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=II&film=5#films-ii) |
| **II.6**　固定期限与混合衰减 | [▶ 02:36](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=II&film=6#films-ii) | [▶ 02:48](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=II&film=6#films-ii) |
| **III.1**　统一出清与对手坐标 | [▶ 01:55](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=III&film=1#films-iii) | [▶ 01:59](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=III&film=1#films-iii) |
| **III.2**　开场、进场与买满 | [▶ 01:58](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=III&film=2#films-iii) | [▶ 02:09](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=III&film=2#films-iii) |
| **III.3**　第四位买家带来的变化 | [▶ 01:58](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=III&film=3#films-iii) | [▶ 02:07](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=III&film=3#films-iii) |
| **III.4**　改报规则与有限供给算例 | [▶ 01:49](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=III&film=4#films-iii) | [▶ 02:04](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=III&film=4#films-iii) |
| **III.5**　多买家的标量检验 | [▶ 01:39](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=III&film=5#films-iii) | [▶ 01:50](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=III&film=5#films-iii) |
| **III.6**　容量设计与约束人数 | [▶ 01:46](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=III&film=6#films-iii) | [▶ 01:58](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=III&film=6#films-iii) |
| **III.7**　从已知上限反演开场量 | [▶ 01:57](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=III&film=7#films-iii) | [▶ 02:05](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=III&film=7#films-iii) |
| **III.8**　容量边界与百分之一的削减 | [▶ 02:19](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=III&film=8#films-iii) | [▶ 02:31](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=III&film=8#films-iii) |
| **IV.1**　成交与资产负债表 | [▶ 01:56](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=IV&film=1#films-iv) | [▶ 01:55](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=IV&film=1#films-iv) |
| **IV.2**　逐笔合规与外部深度 | [▶ 02:01](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=IV&film=2#films-iv) | [▶ 02:09](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=IV&film=2#films-iv) |
| **IV.3**　首次恢复合规 | [▶ 02:07](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=IV&film=3#films-iv) | [▶ 02:15](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=IV&film=3#films-iv) |
| **IV.4**　线性买盘的两条临界线 | [▶ 02:11](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=IV&film=4#films-iv) | [▶ 02:22](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=IV&film=4#films-iv) |
| **IV.5**　多账户的收入分配 | [▶ 01:57](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=IV&film=5#films-iv) | [▶ 02:11](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=IV&film=5#films-iv) |
| **IV.6**　均衡报价与放大上界 | [▶ 03:22](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=IV&film=6#films-iv) | [▶ 03:31](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=IV&film=6#films-iv) |
| **V.1**　从库存到价格 | [▶ 01:55](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=V&film=1#films-v) | [▶ 02:01](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=V&film=1#films-v) |
| **V.2**　拍卖前的账户与激励 | [▶ 01:52](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=V&film=2#films-v) | [▶ 02:02](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=V&film=2#films-v) |
| **V.3**　谁能成交？ | [▶ 01:49](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=V&film=3#films-v) | [▶ 02:02](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=V&film=3#films-v) |
| **V.4**　稳定性与其他幂次 | [▶ 01:59](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=V&film=4#films-v) | [▶ 02:16](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=V&film=4#films-v) |
| **V.5**　有限市场与转折尺度 | [▶ 01:47](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=V&film=5#films-v) | [▶ 01:59](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=V&film=5#films-v) |
| **V.6**　背景交易与带符号收益 | [▶ 01:39](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=V&film=6#films-v) | [▶ 01:46](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=V&film=6#films-v) |
| **V.7**　用交易规则检验幂律 | [▶ 01:42](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=V&film=7#films-v) | [▶ 01:51](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=V&film=7#films-v) |
| **V.8**　模拟与已发表的曲线 | [▶ 01:58](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html?series=V&film=8#films-v) | [▶ 02:13](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html?series=V&film=8#films-v) |

</details>
<!-- /lessons -->

## 五篇工作论文

工作论文 RC3 · 2026 年 12 月 16 日。第一篇由 Siyuan Ye 独立署名，第二至五篇由 GPT-6.3 Astra 第一署名，Siyuan Ye 为通讯作者。[贡献记录](docs/CONTRIBUTIONS.zh-CN.md)列明研究分工。请按每篇论文的英文 BibTeX 引用。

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
