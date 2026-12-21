# 本地研究主页

[English](README.md) · 简体中文

[在线打开](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.zh.html)

下载完整仓库，解压后用现代浏览器打开 [中文主页](index.zh.html) 或 [English](index.html)。GitHub 仓库页面默认显示 HTML 源码。保持各文件夹的相对位置不变。

论文页提供中文摘要和双语目录，英文正文沿用原论文的矢量页面。支持查找英文原文、跳页、缩放、引用返回、深色模式。搜索按 PDF 文本行匹配，跨行和数学符号可能搜不到。公式使用本地 KaTeX 0.16.22。

## 重建和验收

在五篇版仓库根目录使用 Python 3.12。浏览器测试还需 Node.js 22 和 Chrome，可用环境变量 `CHROME` 指定可执行文件。第一次安装依赖需要联网。

~~~sh
python -m pip install --only-binary=:all: -r tools/requirements.txt
python tools/test_site.py
python tools/build_site.py --browser --out ../gpc-dist
~~~

输出目录须为仓库外的新目录。完整包 `GPC-Research-I-V.zip` 解压后打开 `research/site/index.zh.html`。轻量包 `GPC-Reading.zip` 解压后打开 `reading/index.zh.html`，包含五篇原文、检索、目录、索引、引用和证明资料，省去视频入口及媒体文件。请保留所选包解压后的相对目录。离线阅读无需安装依赖，外部文献和历史运行链接需要联网。

不带参数执行 `python tools/build_site.py` 会在临时目录生成双语站点，对照当前版本，分别打包、解压并检查路径与校验清单。加 `--browser` 会在两个解压目录各运行一遍真实导航测试。加 `--tex` 会调用根目录的 `build.sh`，需 Tectonic 和所用 TeX 包，检查重新编译的 PDF 目录、逐页文本和渲染。`python site/audit.py` 可单独执行基础检查。

## 维护入口

- [模板](../tools/templates)管理页面正文、共用导航和页脚。[目录数据](../tools/catalog.json)按篇号保存双语问题、中文标题及以原文书签为键的中文目录。英文标题、页图、文本位置和链接来自交付 PDF，引用来自各篇 BibTeX。摘要和译文保留人工审订。
- 两种语言的定理对应表分别生成复验卡片，按篇号、标签、行号和声明组核对。呈现顺序可以不同。[版本记录](../tools/edition.json)绑定源文件、阅读资源及每组证明范围。仅重算普通清单无法绕过版本检查。
- 编辑模板或目录数据后，新增文件先加入 Git 索引，运行 `python tools/build_site.py --write`，复核差异后重跑上述验收。此命令只更新派生网页、阅读资源和清单。未跟踪文件、缺失文件或越界路径会阻止打包。
- 新论文版本经审定并另行放入 `papers/` 后，先同步译文、表格和展示信息，再用 `--write --new-edition` 核对重编译结果并更新版本记录。生成器始终在临时目录编译，不回写论文和媒体。
