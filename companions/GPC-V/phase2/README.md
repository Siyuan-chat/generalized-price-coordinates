# GPC 有限交易者市场

2026 年 12 月 16 日的研究札记与可复算实验。先看 GPC_Finite_Market.pdf 第 5–8 页的两阶段市场。第 4 页的三人市场是另一种行为设定，例子共用撮合与结算代码。第 9 页为按公开表格构造的识别反例。没有接入任何私有数据，也没有以冲击曲线拟合交易行为。

## 复算

在解压目录下运行。程序会更新同目录的 CSV 和 results.txt，可先复制目录保留原始结果。不要传入 Python 的 -O 参数，核对使用 assert。

```bash
python3 -m pip install -r requirements.txt
python3 reproduce.py
```

核对程序只需要 NumPy 与 SciPy。运行环境为 Python 3.12.16。没有随机采样，无需种子。转移行先以整数权重枚举，再用双精度数求平稳分布，尾数可能随平台略有差异。可将运行结果与包内 results.txt 对照。

图已预生成。选择重画时，另需 Noto Sans CJK SC 字体与可选的绘图依赖。TeX 源文件可直接使用预生成图，安装含 fontspec、amsmath、amssymb、booktabs、fancyhdr、xcolor、geometry 与 hyperref 的 XeLaTeX、Noto Sans CJK SC 和 DejaVu Sans Mono 后编译两次。

```bash
python3 -m pip install -r figures_requirements.txt
python3 plots.py
xelatex -halt-on-error GPC_Finite_Market.tex
xelatex -halt-on-error GPC_Finite_Market.tex
```

## 代码和表格

| 文件 | 用途 |
|---|---|
| market.py | 有限账户、可行性检查、挂单保留和替换、同价分配、统一价出清与逐户结算 |
| chain.py | 组成全部 636 个状态，枚举两套转移矩阵并检查唯一闭合类，写入 states.csv 和 stationary.csv |
| ladder.py | 第 5–7、11 页。等分辨率 n = K = M 的主实验，生成 depth.csv、impact.csv、split.csv |
| check.py | 检验部分成交、撤改、冻结资源、整数分配与不同分辨率下的界，生成 scales.csv |
| cells.py | 检验四格表反例并写入 cells.csv。以频数压缩合成账户，避免逐户复制 |
| reveal.py | 用有理数计算有限成本分布、可行界与菜单选择 |
| plots.py | 重新生成 priority.pdf 与 within.pdf |
| reproduce.py | 依次运行所有数值核对。可再传入 --figures 重画图 |

## 读数约定

- time 表示时间优先。pro 表示最大余数法实现的按比例分配，同余数时按原顺序。程序按委托逐笔分配。三人市场每人每轮最多一单，两阶段首轮每个卖方只有一单。模型不包含策略拆单争夺尾数的均衡。
- 订单行为 (side, limit, lots, time) 的四元组。买方为 +1，卖方为 −1。call 返回结算后状态、净买入量向量与挂单余量。默认当轮到期。传入 expire=False 可保留原优先级。amend 整组替换，调用方提供严格递增的事件序号。封闭数值实验不需要无限时间戳。
- states.csv 前七列是每户现金、库存和前价。pi_time、pi_pro 是同一状态在两套平稳分布中的概率。后六列是状态给定时的条件统计。trade 为成交概率，volume 为平均成交手数，move 为价格改变概率，tie_changes_owner 为更换规则改变净分配的概率，any_3plus 和 price2 是当前状态指示量。stationary.csv 用各规则自己的平稳分布加权。
- depth.csv 的 k 是相对于 m 的溢价档数，volume 为该档累计可成交手数。impact.csv 的 above_best_ticks 扣除各自最佳卖价。Q 为整数需求，q 为 Q/(nK)。scales.csv 中 I 为档数增量除以 K，limit 为比较基准 q 或 sqrt(q)。所有整数 Q 均被核验，仅抽取 2 的幂保存。
- split.csv 的 premiums 相对于首轮成交价，记录每笔执行后的价格序列。批次程序只用于有足够资金、足额供给的例子。达到可卖上限后 inverse 将拒绝更大的需求，call 本身允许部分成交。
- cells.csv 的 Q1 是首轮成交量，Q2_available 为原点起第 k 档累计可卖量。spread 与 pooled 分别为小额触价格内分散和集中的情况，后缀 _all 让未触价者也回来。Q2 的标准化与主实验不同，为 B M²。
- results.txt 记录计算检查。所有输入参数写在相应程序中。界的数值检查是证明的补充。模型没有给出真实市场的参数估计或大单执行建议。

## 四格权重

曾翊恆，2014，《投資人如何在收盤集合競價時間決定委託價、量積極度？探究資訊揭露對自然人與機構投資人之影響》，《經濟論文叢刊》42(4)，第 558 页表 2 第三栏。[论文](https://doi.org/10.6277/TER.2014.424.4) · [表格](https://econ.ntu.edu.tw/ter/new/data/new/TER42-4/TER424-4.pdf#page=20)

使用公布的四格百分数作汇总约束。原表统计的是股票内新增委托占比的跨股均值。自然人一行原始百分比之和为 99.999%。在反例中以该行之和归一化。没有把百分数当作原研究的人数、卖单条件概率或真实账户轨迹。
