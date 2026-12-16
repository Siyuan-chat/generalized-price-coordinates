# 平方根冲击何时出现？

2026 年 12 月 16 日的整合研究札记 07。独立保存，未改原稿。阅读 GPC_Synthesis.pdf，编辑 GPC_Synthesis.tex。PDF 带有每页书签。

## 建议阅读顺序

- 第 1–4 页定义两个角色、行为分布、两侧基准和固定半仓主定理。第 2 页列出原定理一至六的用途。
- 第 5–12 页依次证明账户生成、库存分配、广义价格坐标反演、动态恢复及数量窗。第 8 页式 (7) 是反循环审查的核心。
- 第 13–19 页检查有限账户、长期风险、曲率、统计识别、同价规则、观察时点及敞口分布的影响。
- 第 20–21 页将固定半仓改成可变的总持仓比例，给出总体的充要判据和有限样本序列的正反向结论。逆向只需检验零长期风险、无取整、完全排序的子模型。几乎所有比例不能替代指定比例。
- 第 22–24 页说明数据、仿真及审查结论。第 25–26 页给出论文构成、参考文献和可拒绝的检验。

研究对象是冻结计划时的边际重新出清价。单次反演不能识别母单全程响应或随机冲击的尾部。合成账户用于核对理论预测。历史实验数据只用于部分识别。数值核对不构成数学证明。

## 文件与复现

压缩包内的 SHA256.txt 用于校验随包文件。input_hashes.txt 另列此次审查所用旧稿的版本。旧稿与外部原始数据不随包分发。

在解压后的 GPC_Synthesis 目录运行以下命令。测试使用 Python 3.12.16，建议使用独立虚拟环境。复现程序在临时目录计算并逐字节比较结果，不改动归档表格。

```bash
sha256sum -c SHA256.txt
python3 -m pip install -r requirements.txt
python3 -B reproduce.py
```

离线默认复核八张表。要核对全部十一张表，指定已下载的 Data.csv 或允许程序从公开仓库的固定版本下载并校验摘要。以下两条任选其一。

```bash
python3 -B reproduce.py --data /path/to/Data.csv
python3 -B reproduce.py --fetch
```

- audit.py 进行有限账本、边际价、反演及恢复检查，并生成 accounts.csv、summary.csv。随机种子 20261216。五组人数各 128 个市场，每个市场独立重置后测试三种数量。三笔测试共用同一个初始市场状态。
- accounts.csv 每行一个市场。s 是价格尺度，Q 是 u 等于 1 时的 N 乘相对量，等于用单户容量计的数量。实际测试的相对量是 s 的平方乘 u。A_over_s 为样本加权启动量除以 s。ratio025、ratio1、ratio4 把实际冲击除以对应预测值。summary.csv 最后三列是 ratio1 的跨市场分位数。
- rechecks/p4、p5、p6 分别复核此前的局部供给、部分识别、库存计划与调整结果。p5/evidence.py 固定了实验数据版本、哈希及样本筛选。台湾表格数字是论文已报告的均值，不涉及逐笔数据。
- [公开实验数据](https://github.com/asikist/inverse_experimental_markets/tree/e0eb05779abf52efcbfe95bf85b5c1bd32efcf69/data)和[台湾收盘竞价研究原文](https://econ.ntu.edu.tw/ter/new/data/new/TER42-4/TER424-4.pdf)对应文档第 22 页，来源和识别限制见该页。

## 编译

已附两张矢量图。只需文档时直接运行两次 XeLaTeX。使用 TeX Live 2025、Noto Sans CJK SC 常规和粗体、DejaVu Sans Mono。重新生成插图时先运行 python3 -B plots.py。请在副本内执行重绘和编译，PDF 元数据会随时间及软件环境改变。

```bash
xelatex -halt-on-error GPC_Synthesis.tex
xelatex -halt-on-error GPC_Synthesis.tex
```
