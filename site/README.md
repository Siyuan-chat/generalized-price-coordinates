# Local companion site

Download the full repository, extract it and open [index.html](index.html). Keep site beside video, papers, docs and formal. All links use the repository layout. No server or external assets are needed. GitHub displays HTML source in the repository viewer.

The [verification page](verification.html) pairs local RC3 timings with the baseline Actions run identifiers. For a new edition update the static pages and rerun the byline and link checks from the repository root.

~~~sh
python -m pip install pypdf==5.9.0
python site/audit.py
~~~
