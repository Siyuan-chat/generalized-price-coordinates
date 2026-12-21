# Local companion site

English · [简体中文](README.zh-CN.md)

[Open online](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html)

Download the full repository, extract it and open [index.html](index.html). Keep site beside video, papers, docs and formal. All links use the repository layout. No server or external assets are needed. GitHub displays HTML source in the repository viewer.

The [verification page](verification.html) pairs local RC3 timings with the baseline Actions run identifiers.

## Reading the papers

Select **Read online** in the paper list. Each reader includes the full typeset paper, a linked outline, page search, page jump, zoom, a return button for citations, and dark mode. Use a modern browser with DecompressionStream support. Files work offline. Search matches text on individual lines in the PDF. Mathematical symbols and words split across lines may be difficult to find.

The five page bundles contain compressed SVG pages, selectable text positions and link destinations from the corresponding PDFs. The home page and paper abstracts use pre-rendered KaTeX 0.16.22 with embedded WOFF2 fonts. See [the license](KaTeX-LICENSE.txt). The paper PDFs remain the authoritative versions.

## Rebuild and test

Use Python 3.12 at the collection root. Browser tests need Node.js 22 and Chrome. Set `CHROME` to override the executable. The initial dependency installation needs network access.

~~~sh
python -m pip install --only-binary=:all: -r tools/requirements.txt
python tools/test_site.py
python tools/build_site.py --browser --out ../gpc-dist
~~~

Choose a new directory outside this checkout. Extract `GPC-Research-I-V.zip` and open `research/site/index.html`. For a standalone copy without videos, extract `GPC-Reading.zip` and open `reading/index.html`. Keep each extracted tree together. Reading works offline. External publications and past run records require a connection.

With no flags, `python tools/build_site.py` regenerates the bilingual site in temporary storage, compares it with the checkout, then builds, extracts and validates both archives. Add `--browser` for navigation and layout tests on both extractions. Add `--tex` to invoke `build.sh` with Tectonic and compare the outline, text and rendered pages with the approved PDFs. Run `python site/audit.py` for just the basic checks.

## Maintaining the collection

- Edit the [page templates](../tools/templates) for shared navigation, footers and authored content. The [catalog](../tools/catalog.json) holds questions, translated titles and translations keyed by original bookmark title. PDF metadata, vectors, text positions, destinations and BibTeX come from the approved files. Abstracts and translations remain editorial inputs.
- Both Lean tables feed verification cards grouped by paper, label, line and declarations. Order may differ. The [edition lock](../tools/edition.json) also binds each group to its scope and binds the sources to the reader bundles.
- Stage new files and run `python tools/build_site.py --write` to refresh generated pages, reader assets and the manifest. Review the diff and rerun the tests above. The packager rejects unknown files, missing inputs and paths outside the archive.
- For an approved new edition supplied separately in `papers/`, update translations, mappings and display metadata first. Use `--write --new-edition` to check the recompiled PDFs and refresh the lock. The builder writes no files in the paper or video directories.
