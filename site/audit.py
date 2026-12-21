"""Run from the repository root with pypdf 5.9.0."""
from pathlib import Path
from html.parser import HTMLParser
import json
import re
from pypdf import PdfReader

if not __debug__:
    raise RuntimeError("Enable assertions")

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links, self.ids, self.authors = [], set(), []
        self.feed(path.read_text())
        # reader.js creates these anchors from the embedded paper at runtime.
        reader = re.fullmatch(r'read-([IV]+)(?:\.zh)?\.html', path.name)
        if reader:
            data = path.with_name('pages-' + reader[1] + '.js').read_text()
            _, sheets = json.loads(data.split('=', 1)[1].strip().rstrip(';'))
            self.ids.update(f'page-{i+1}' for i in range(len(sheets)))

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            self.ids.add(a['id'])
        for attr in ('href', 'src'):
            if attr in a:
                self.links.append(a[attr])
        if a.get('name') == 'citation_author':
            self.authors.append(a['content'])

pages = {p.resolve(): Page(p) for p in Path('site').glob('*.html')}
assert len(pages) == 26
for path, page in pages.items():
    for link in page.links:
        if path.name in ("memo.html", "memo.zh.html") and link.startswith(("https://github.com/Siyuan-chat/generalized-price-coordinates/blob/", "https://github.com/Siyuan-chat/market-crash-reachability/blob/")):
            continue
        name, _, fragment = link.partition('#')
        target = (path.parent / name).resolve() if name else path
        assert target.is_file() and Path.cwd() in target.parents, link
        if fragment:
            assert fragment in pages[target].ids, link

for i in ('I', 'II', 'III', 'IV', 'V'):
    folder = Path('papers') / i
    source = (folder / 'paper.tex').read_text()
    pdf = PdfReader(folder / 'paper.pdf')
    lines = pdf.pages[0].extract_text().splitlines()
    authors = ['Siyuan Ye'] if i == 'I' else ['GPT-6.3 Astra', 'Siyuan Ye']
    by = ' and '.join(authors)
    assert pdf.metadata.author == by and lines[1].replace('Astra1 ', 'Astra ').replace('Ye2,∗', 'Ye') == by, i
    assert 'pdfauthor={' + by + '}' in source, i
    written = source.split(r'\author{')[1].split(r'\\')[0]
    assert re.sub(r'\$[^$]+\$', '', written) == by, i
    html = Path('site') / (i + '.html')
    assert pages[html.resolve()].authors == authors and by in html.read_text(), i
    assert f'](papers/{i})<br>{by} |' in Path('README.md').read_text(), i
    assert '**' + by + '**' in (folder / 'README.md').read_text(), i
    if i != 'I':
        for text in (source, '\n'.join(lines[:6]), html.read_text()):
            assert 'Corresponding author: Siyuan Ye' in text, i
    citation = (folder / 'citation.bib').read_text().strip()
    bib = 'Ye, Siyuan' if i == 'I' else '{GPT-6.3 Astra} and Ye, Siyuan'
    assert 'author = {' + bib + '}' in citation, i
    assert citation in Path('references.bib').read_text(), i
    print(i, by)

verification = Path('site/verification.html').read_text()
assert verification.count(' PASS ') == 29
assert len(set(re.findall(r'GPC\.[IV]+\.\w+', verification))) == 39
print('Local links checked', sum(len(p.links) for p in pages.values()))

films = re.findall(r'data-src="([^"]+\.mp4)"', Path('site/index.html').read_text())
assert len(set(films)) == len(films) == 39
assert films == re.findall(r'data-src="([^"]+\.mp4)"', Path('site/index.zh.html').read_text())
for series in ('I', 'II', 'III', 'IV', 'V'):
    folder = Path('video') / series
    expected = ['Overview'] + [f'Section-{n}' for n in range(1, 9 if series in ('III','V') else 7)]
    for name in expected:
        stem = f'GPC-{series}-{name}'
        assert f'../video/{series}/{stem}.mp4' in films
        for suffix in ('.mp4', '.zh.mp4'):
            assert (folder / (stem + suffix)).stat().st_size > 0
        tracks = ['.en.vtt', '.zh.vtt', '.zh.en.vtt', '.en.zh.vtt' if series == 'I' else '.zh.zh.vtt']
        counts = set()
        for suffix in tracks:
            text = (folder / (stem + suffix)).read_text()
            assert text.startswith('WEBVTT')
            counts.add(text.count('-->'))
        assert len(counts) == 1 and 0 not in counts
    assert all((folder / cover).is_file() for cover in ('cover.png', 'cover.zh.png'))
print('GPC I–V films and captions checked', len(films))

import base64, gzip, json
from xml.etree import ElementTree
for i in ('I', 'II', 'III', 'IV', 'V'):
    raw = Path(f'site/pages-{i}.js').read_text()
    toc, sheets = json.loads(raw.removeprefix('const paper=').rstrip().removesuffix(';'))
    assert len(sheets) == len(PdfReader(f'papers/{i}/paper.pdf').pages)
    assert all(1 <= n <= len(sheets) and 0 <= y <= 1 for _, _, n, y in toc)
    for ratio, data, lines, links in sheets:
        svg = ElementTree.fromstring(gzip.decompress(base64.b64decode(data)))
        assert svg.tag.endswith('}svg') and lines and ratio > 0
        assert all(1 <= n <= len(sheets) and 0 <= y <= 1 for *_, n, y in links)
    print(i, len(sheets), 'vector pages', len(toc), 'headings')
for name in ('index', 'I', 'II', 'III', 'IV', 'V'):
    markup = Path(f'site/{name}.html').read_text()
    assert 'application/x-tex' in markup and 'katex-error' not in markup

# Keep the two language editions aligned with the same research sources.
for page in Path('site').glob('*.zh.html'):
    original = page.with_name(page.name.replace('.zh.html', '.html'))
    assert original.is_file()
    assert original.name in pages[page.resolve()].links
    assert page.name in pages[original.resolve()].links
    assert original.read_text().count('application/x-tex') == page.read_text().count('application/x-tex')
for film in films:
    assert (Path('site') / film).with_suffix('.zh.mp4').stat().st_size > 0
# Compare each group inside its own section, including source line and scope.
import sys
sys.path.insert(0, str(Path('tools').resolve()))
from render import PAPERS, claims, table, verify_lock

root = Path.cwd()
verify_lock(root)
english = table(root, '')
for lang in ('', '.zh'):
    entries = table(root, lang)
    assert entries.keys() == english.keys()
    page = Path(f'site/verification{lang}.html').read_text()
    assert page.count('class="claim"') == 20
    for paper in PAPERS:
        section, = re.findall(r'<section id="?p' + paper + r'"?>(.*?)</section>', page, re.S)
        assert claims(entries, paper, lang) in section, (lang, paper)
print('Both tables and both verification pages: 20 groups and 39 declarations each')
for paper in ('I','II','III','IV','V'):
    outline = json.loads(Path(f'site/toc-{paper}.js').read_text().removeprefix('const labelsZH=').rstrip().removesuffix(';'))
    raw = Path(f'site/pages-{paper}.js').read_text()
    assert len(outline) == len(json.loads(raw.removeprefix('const paper=').rstrip().removesuffix(';'))[0])
print('Bilingual pages, video files, outlines and Lean names checked')
