# 复验五篇论文

[English](REPRODUCE.md) · 简体中文

## 标准运行

在仓库根目录使用 CPython 3.12。初次下载依赖需联网，之后可以离线计算。

~~~sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install --only-binary=:all: -r checks/requirements.txt
python -m pip check
python checks/run.py --all
~~~

只检查单篇可用 `python checks/run.py --paper IV`。保留 Python 断言。程序限制 BLAS 为单线程并使用无界面绘图。每个算例最多运行 20 分钟。脚本打印新证据目录，在其中查看 summary.json。成功需要 PASS 且退出码为零。RUNNING 表示未结束。失败会保留诊断并继续其他算例，最终返回非零。

## 覆盖范围

- I · 纯扫单、经典恒等式、定价、策略出清、细化结果及图 2 和图 3 的六组曲线数据。
- II · 库存中性路径、速率阈值、调整后的遍历与隐藏记忆。核对附表的 16 个缩放成本与 4 个极限。
- III · 均衡、多买方、容量、边界、入场大单、前向敏感性及两张 PGFPlots 表（91 行和 25 行）。
- IV · 三条执行历史、转折点、账本恒等式、小脉冲、收入分配、注资和偏离。
- V · 撮合、稳定性、有限市场、审计算例、样本对照和两幅 PDF 图，含早期笔记及 G–H 扩展的辅助检查。

[运行入口](checks/run.py)列出 29 个算例。[修订检查](checks/revision.py)对前四篇独立计算，[印刷值检查](checks/printed.py)直接读取论文。曲线容差为相对 6e-8 或绝对 1e-13。第二篇表格绝对容差为 5.1e-6，第三篇容许末位相差一，第四篇各余额容差为 1e-9。第五篇网格界检查到小数点后六位，三行八折误差检查到四位。存档 CSV 保留标签和计数，浮点容差为绝对 1.1e-6 或相对 2e-8。图形重新生成后检查 PDF 输出。

## 数据和可选面板

[第五篇数据](checks/V/data)取自历史存档的数字化图形坐标，东京使用 Sato 与 Kanazawa 的图 S17(b)，美国使用 Bucci 等人的图 1。分数比较样本内部形状，无法据此识别交易机制。原始出处见[英文指南](REPRODUCE.md)。

可选历史卖方数据须放在仓库外。运行 `python checks/run.py --paper V --panel /path/to/Data.csv`，脚本校验摘要后对照 panel.csv。常规复验和 CI 均无需这些记录。[工作流](.github/workflows/reproduce.yml)为每篇执行独立只读任务。

## 构建论文

使用 Tectonic 0.17.0，在根目录运行 `sh build.sh`，输出在 build/I 至 build/V。首次构建可能下载 TeX 包。第五篇的源文件旁需保留 priority.pdf 和 stability.pdf。编辑前可运行 `shasum -a 256 -c SHA256SUMS`，重新构建后时间戳和 PDF 标识符可能改变。
