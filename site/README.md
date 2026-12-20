# Local companion site

English · [简体中文](README.zh-CN.md)

Download the full repository, extract it and open [index.html](index.html). Keep site beside video, papers, docs and formal. All links use the repository layout. No server or external assets are needed. GitHub displays HTML source in the repository viewer.

The [verification page](verification.html) pairs local RC3 timings with the baseline Actions run identifiers. For a new edition update the static pages and rerun the byline and link checks from the repository root.

~~~sh
python -m pip install pypdf==5.9.0
python site/audit.py
~~~

## Reading the papers

Select **Read online** in the paper list. Each reader includes the full typeset paper, a linked outline, page search, page jump, zoom, a return button for citations, and dark mode. Use a modern browser with DecompressionStream support. Files work offline. Search matches text on individual lines in the PDF. Mathematical symbols and words split across lines may be difficult to find.

The five page bundles contain compressed SVG pages, selectable text positions and link destinations from the corresponding PDFs. Refresh them after a PDF revision. The home page and paper abstracts use pre-rendered KaTeX 0.16.22 with embedded WOFF2 fonts. See [the license](KaTeX-LICENSE.txt). The paper PDFs remain the authoritative versions.
