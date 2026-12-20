"""Build both locales from the approved PDFs, translation catalog and Lean tables."""
import base64
from collections import Counter
import gzip
import hashlib
from html import escape
import json
from pathlib import Path
import re

PAPERS = ('I', 'II', 'III', 'IV', 'V')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def table(root, lang):
    """Key by manuscript label AND group (several groups can share a label)."""
    result = {}
    section = None
    expected = []
    tex = {}
    for i in PAPERS:
        tex[i] = (root / f'papers/{i}/paper.tex').read_text().splitlines()
        lean = (root / f'formal/GPC/{i}.lean').read_text()
        require(set(re.findall(r'^namespace (\S+)', lean, re.M)) == {'GPC.' + i}, i)
        expected.extend(f'GPC.{i}.{n}' for n in re.findall(r'^theorem (\w+)', lean, re.M))
    path = root / ('formal/THEOREMS' + ('.zh-CN' if lang else '') + '.md')
    for no, row in enumerate(path.read_text().splitlines(), 1):
        title = re.match(r'^## \[?([IV]+) ·', row)
        if title:
            section = title[1]
            if lang:
                require(row.endswith(f'](GPC/{section}.lean)'), row)
        if not row.startswith('|') or 'GPC.' not in row:
            continue
        where = f'{path}:{no}'
        _, cell, group, scope, _ = map(str.strip, row.split('|'))
        m = re.fullmatch(r'(.+?) \[([^]]+)\]\(\.\./papers/([IV]+)/paper\.tex#L(\d+)\)', cell)
        require(m and section == m[3], f'{where} wrong paper')
        ref, label, i, line = m.groups()
        names = tuple(re.findall(r'GPC\.[IV]+\.\w+', group))
        require(names and all(n.startswith(f'GPC.{i}.') for n in names), f'{where} namespace')
        require(1 <= int(line) <= len(tex[i]) and
                r'\label{' + label + '}' in tex[i][int(line)-1], f'{where} label')
        key = (i, label, line, tuple(sorted(names)), ref)
        require(key not in result, f'{where} duplicate group')
        result[key] = (names, scope)
    actual = [n for names, _ in result.values() for n in names]
    require(len(result) == 20 and len(set(actual)) == len(actual) == 39
            and Counter(actual) == Counter(expected), f'{path} incomplete mapping')
    return result


def claims(rows, i, lang):
    html = []
    for (paper, label, line, _, ref), (names, scope) in rows.items():
        if paper != i:
            continue
        if lang:
            ref = ref.replace('Prop.', '命题').replace('Thm.', '定理').replace('Cor.', '推论')
        text = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', escape(scope)).replace('　', ' ')
        html.append(f'<div class="claim"><strong>{escape(ref)} · {escape(label)} · L{line}</strong>'
                    f'<p>{text}</p><code>{" · ".join(names)}</code></div>')
    return ''.join(html)


def bundle(doc):
    """Export the PDF's vectors, text geometry and internal links without rasterizing."""
    def dest(link):
        y = getattr(link.get('to'), 'y', 0) / doc[link['page']].rect.height
        return round(1-y if link['kind'] == 4 else y, 5)

    pages = []
    for page in doc:
        w, h = page.rect.width, page.rect.height

        def box(x, y, width, height):
            return [round(v, 3) for v in (100*x/w, 100*y/h, 100*width/w, 100*height/h)]

        lines, links = [], []
        for block in page.get_text('dict', flags=0)['blocks']:
            for line in block['lines']:
                x, y, x2, y2 = line['bbox']
                text = ''.join(s['text'] for s in line['spans'])
                if text.strip():
                    lines.append(box(x, y, x2-x, y2-y) + [text])
        for link in page.get_links():
            if link.get('page', -1) >= 0:
                rect = link['from']
                links.append(box(rect.x0, rect.y0, rect.width, rect.height)
                             + [link['page']+1, dest(link)])
        svg = page.get_svg_image().encode()
        require(b'<script' not in svg, 'unexpected script in page')
        data = base64.b64encode(gzip.compress(svg, compresslevel=4, mtime=0)).decode()
        pages.append([round(w/h, 7), data, lines, links])
    toc = [[level, title, n, dest(link)] for level, title, n, link in doc.get_toc(False)]
    return [toc, pages]


def same_pages(raw, rebuilt):
    # zlib versions and gzip OS bytes may differ on macOS and Linux.
    saved = json.loads(raw.removeprefix('const paper=').strip().removesuffix(';'))
    if saved[0] != rebuilt[0] or len(saved[1]) != len(rebuilt[1]):
        return False
    for a, b in zip(saved[1], rebuilt[1]):
        if a[:1] != b[:1] or a[2:] != b[2:]:
            return False
        if gzip.decompress(base64.b64decode(a[1])) != gzip.decompress(base64.b64decode(b[1])):
            return False
    return True


def lock(root):
    files = [p for p in (root / 'papers').glob('*/*') if p.suffix in ('.pdf', '.tex', '.bib')]
    files += [root / f'site/pages-{i}.js' for i in PAPERS]
    entries = {p.relative_to(root).as_posix(): digest(p) for p in sorted(files)}
    # Ignore display order, but pin each group to its reviewed scope.
    for lang in ('', '.zh'):
        rows = table(root, lang)
        data = json.dumps(sorted(rows.items()), ensure_ascii=False)
        entries['claims' + lang] = hashlib.sha256(data.encode()).hexdigest()
    return entries


def verify_lock(root):
    current = lock(root)
    saved = json.loads((root / 'tools/edition.json').read_text())
    changed = [p for p in current.keys() | saved.keys() if current.get(p) != saved.get(p)]
    require(not changed, f'edition mismatch: {sorted(changed)}')


def render(root, source):
    import pymupdf
    site = root / 'site'
    catalog = json.loads((root / 'tools/catalog.json').read_text())
    require(tuple(catalog) == PAPERS, 'catalog order')
    tables = {lang: table(root, lang) for lang in ('', '.zh')}
    require(tables[''].keys() == tables['.zh'].keys(), 'bilingual claim mismatch')
    for i, meta in catalog.items():
        with pymupdf.open(root / f'papers/{i}/paper.pdf') as doc:
            meta['title'] = doc.metadata['title']
            titles = [t for _, t, _ in doc.get_toc()]
            require(len(set(titles)) == len(titles) and set(titles) == meta['outline_zh'].keys(),
                    f'{i}: update outline_zh using PDF bookmark titles')
            labels = [meta['outline_zh'][t] for t in titles]
            (site / f'toc-{i}.js').write_text('const labelsZH=' + json.dumps(labels, ensure_ascii=False) + ';\n')
            old = source / f'site/pages-{i}.js'
            dest = site / old.name
            data = bundle(doc)
            if old.exists() and same_pages(old.read_text(), data):
                dest.write_bytes(old.read_bytes())
            else:
                dest.write_text('const paper=' + json.dumps(data, ensure_ascii=False,
                                                           separators=(',', ':')) + ';\n')
            print(i, len(doc), 'pages,', len(labels), 'bookmarks', flush=True)

    for lang, rows in tables.items():
        def template(name, **fields):
            text = (root / f'tools/templates/{name}{lang}.tpl').read_text()
            return re.sub(r'@@(\w+)@@', lambda m: str(fields[m[1]]), text)

        def write(name, **fields):
            alt = name + ('.html' if lang else '.zh.html')
            page = template(name, header=template('header', alt=alt), footer=template('footer'), **fields)
            (site / f'{name}{lang}.html').write_text(page)

        write('verification', **{'claims_'+i: claims(rows, i, lang) for i in PAPERS})
        checks = Counter(re.findall(r'\b([IV]+) \w+ PASS ', (site / f'verification{lang}.html').read_text()))
        require(sum(checks.values()) == 29, 'numerical index')
        cards = []
        for i, meta in catalog.items():
            suffix = '_zh' if lang else ''
            common = dict(id=i, title=escape(meta['title'+suffix]), question=escape(meta['question'+suffix]))
            bib = (root / f'papers/{i}/citation.bib').read_text()
            write(i, **common, english=escape(meta['title']), bib=escape(bib))
            (site / f'read-{i}{lang}.html').write_text(template('reader', **common))
            proofs = sum(len(names) for k, (names, _) in rows.items() if k[0] == i)
            cards.append(template('card', **common, checks=checks[i], proofs=proofs))
        write('index', cards=''.join(cards))
