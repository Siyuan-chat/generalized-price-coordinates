# GPC 研究札记 05 · 从行为观测识别冲击指数

本包对应中间定理三。阅读 GPC_Identification.pdf 即可独立了解设定和证明。第 2–6 页为一般识别结果，第 7–10 页给出两两联合表相同的反例与抽查界，第 11–13 页为经验核对，第 14 页为有限价格窗检验。本文中的价格冲击是冻结供给状态下的末手价格变化。

## 复算

测试环境为 Python 3.12.16。解压后在 GPC_Identification 目录中执行。运行复算前先核对文件，脚本将覆盖同名输出。请保留断言。

~~~sh
sha256sum -c SHA256.txt
python3 -m pip install -r requirements.txt
python3 -B bounds.py
python3 -B evidence.py --fetch
python3 -B plots.py
~~~

不需要联网即可运行 bounds.py。evidence.py 只依赖 Python 标准库，无参数只计算台湾表。实验文件另行取得，可用下列命令替换上述 --fetch 一步。

~~~sh
python3 -B evidence.py /path/to/Data.csv
~~~

## 计算项目

- bounds.py 先在 2×2×2 计数上检查投影矩阵秩及两端整数解，再用 HiGHS 对 56 个原问题和对偶作浮点核验。用有理数逐个核对 14,667 个整手档位案例，含 m 为 2、3 的小规模辅助核对。主表从 m 为 4 开始。反演采用精确有理数二分定位和分段线性插值，不展开巨型账户列表。
- markets.csv 给出各规模的两端价格、有理数主表、与理论主项之比、临界价格比、抽查 m 户的漏检概率和按 5% 阈值求得的最小抽查数。transition.csv 在 z 为 1/m 时列出 160 个正测试量倍数下的缩放价格及极限。概率计算使用对数乘积。
- taiwan.csv 用表 2 的两个边际均值计算四格概率和条件概率的锐界。rounding 为 1 时允许两个均值各偏离半个印刷末位。未加入论文的其他统计或抽样误差。
- lab_summary.csv 的总体行为单位为卖方轮次。分组行使用处理组前缀。lab_bounds.csv 左半按有效轮次统计，右半按基准组内的市场和个人去重。seats.csv 只限处理名恰为 BB、Full、Other、Same 的市场，四阶段依次按名额、第一次有效手动卖价、第一轮有效记录内最低手动卖价、所有有效轮的最低手动卖价计算。point_markets 统计上下界相等的市场个数。识别界的函数不读取保留价。保留价用于核对输入一致性和真值。这里只是对已有公开数据的遮列复算，未做预注册或样本外预测。
- limits.pdf 和 lab.pdf 可由 plots.py 重绘。图 1 左面板用对数横轴。图 2 左面板只在共同的十个阈值上比较，连接线用于阅读。为避免误用，原始实验数据未随包分发。

## 资料与版本

1. [曾翊恆，2014，经济论文丛刊 42(4)，539–599](https://econ.ntu.edu.tw/ter/new/data/new/TER42-4/TER424-4.pdf)。表 2 和脚注 11。DOI 10.6277/TER.2014.424.4。
2. [Ikica 等，2023，Competitive Market Behavior](https://onlinelibrary.wiley.com/doi/10.1111/iere.12630)。实验设计见第 2.3–2.4 节及表 1。
3. [Asikis 与 Nax，2026，An ‘inverse’ experimental framework to estimate market efficiency](https://doi.org/10.1140/epjds/s13688-026-00684-9)。数据来源见 Data availability。
4. [预处理数据 Data.csv 的固定版本](https://github.com/asikist/inverse_experimental_markets/blob/e0eb05779abf52efcbfe95bf85b5c1bd32efcf69/data/Data.csv)。文件为 4,728,212 字节。SHA-256 为 f3a21632e05f289b84c3e3e0cf21fbbb36dfa58a0e65632bf75638d504be040a。若不一致，请核对版本与换行符。程序会在读表前终止。

## 编译

已含两张矢量图。需要带 XeLaTeX 和常用宏包的 TeX Live，以及 Noto Sans CJK SC 的常规与粗体、DejaVu Sans Mono。重绘时如 Matplotlib 未注册中文字体，程序会尝试提取 Linux 常见 Noto 字库中的简体中文字体。

~~~sh
xelatex -halt-on-error GPC_Identification.tex
xelatex -halt-on-error GPC_Identification.tex
~~~

PDF 的元数据、生成日期、字体嵌入和文件哈希可能随环境变化。请按 CSV 数值、断言、图形和正文核验复算。
