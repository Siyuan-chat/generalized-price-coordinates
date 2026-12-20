"""Run from the repository root with pypdf 5.9.0."""
from pathlib import Path
from html.parser import HTMLParser
import re
from pypdf import PdfReader

if not __debug__:
    raise RuntimeError("Enable assertions")

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links, self.ids, self.authors = [], set(), []
        self.feed(path.read_text())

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
assert len(pages) == 12
for path, page in pages.items():
    for link in page.links:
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
assert len(set(films)) == len(films) == 7
for film in films:
    path = (Path('site') / film).resolve()
    assert path.parent == Path('video/I').resolve() and path.stat().st_size > 0
    for lang in ['en', 'zh']:
        assert path.with_suffix('.' + lang + '.vtt').read_text().startswith('WEBVTT')
assert Path('video/I/cover.png').is_file()
print('GPC I films and caption pairs checked', len(films))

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
for name in ('index', 'I', 'II', 'III', 'IV'):
    markup = Path(f'site/{name}.html').read_text()
    assert 'application/x-tex' in markup and 'katex-error' not in markup
