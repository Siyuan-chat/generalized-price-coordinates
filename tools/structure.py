"""Check both extracted distributions without requiring an HTTP server."""
from collections import defaultdict
from html.parser import HTMLParser
import json
import posixpath
import re
from urllib.parse import unquote, urlsplit

from render import PAPERS, require

MD = re.compile(r'\[([^\]]*)\]\(([^)]+)\)')


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids, self.links, self.sections = set(), [], []
        self.feed(path.read_text())
        # reader.js creates these anchors from the embedded paper at runtime.
        reader = re.fullmatch(r'read-([IV]+)(?:\.zh)?\.html', path.name)
        if reader:
            data = path.with_name('pages-' + reader[1] + '.js').read_text()
            _, sheets = json.loads(data.split('=', 1)[1].strip().rstrip(';'))
            self.ids.update(f'page-{i+1}' for i in range(len(sheets)))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            require(attrs['id'] not in self.ids, f"duplicate id {attrs['id']}")
            self.ids.add(attrs['id'])
            if tag == 'section':
                self.sections.append(attrs['id'])
        for name in ('href', 'src', 'data-src', 'poster'):
            if attrs.get(name):
                self.links.append(attrs[name])
        if attrs.get('name') == 'citation_pdf_url':
            self.links.append(attrs['content'])


def validate(root, paths, light=False):
    prefix = '' if light else 'site/'
    pages = {p: Page(root / p) for p in paths if p.endswith('.html')}
    docs = {p for p in paths if p.endswith('.md')}
    graph = defaultdict(set)
    replay = '重剪回看.html'
    require(len(pages) == (26 if light else 27), 'unexpected page count')
    require((replay in pages) == (not light), 'replay belongs only in the full edition')
    if not light:
        links = pages[replay].links
        for lang in ('', '.zh'):
            home = 'site/index' + lang + '.html'
            require('../' + replay in pages[home].links, 'missing replay link')
            jumps = {v for v in links if v.startswith(home + '?series=')}
            require(len(jumps) == 39, 'expected one replay per lesson and language')
        posters = [v for v in links if v.startswith('data:image/jpeg;base64,')]
        require(len(posters) == 39, 'missing replay previews')
        pages[replay].links = [v for v in links if v not in posters]
    counts = {'html': 0, 'markdown': 0}

    def add(path, url):
        if posixpath.basename(path) in ("memo.html", "memo.zh.html") and url.startswith(("https://github.com/Siyuan-chat/generalized-price-coordinates/blob/", "https://github.com/Siyuan-chat/market-crash-reachability/blob/")):
            return
        u = urlsplit(url)
        if path in docs and u.scheme in ('http', 'https', 'mailto'):
            return
        require(not u.scheme and not u.netloc and not u.path.startswith('/'), url)
        target = posixpath.normpath(posixpath.join(posixpath.dirname(path), unquote(u.path))) if u.path else path
        if target not in paths and target + '/README.md' in paths:
            target += '/README.md'
        require(target in paths or any(p.startswith(target + '/') for p in paths), f'{path} -> {url} (missing or outside package)')
        if u.fragment and target in pages:
            require(unquote(u.fragment) in pages[target].ids, f'{path} invalid anchor: {url}')
        if u.fragment.startswith('L') and u.fragment[1:].isdigit():
            require(1 <= int(u.fragment[1:]) <= len((root / target).read_bytes().splitlines()), url)
        graph[path].add(target)
        counts['html' if path in pages else 'markdown'] += 1

    for path, page in pages.items():
        for url in page.links:
            add(path, url)
        if light:
            require(not any('video/' in x or '#films' in x or '#journal' in x for x in page.links), path)
    for path in docs:
        for _, url in MD.findall((root / path).read_text()):
            add(path, url)

    def reach(start, allowed):
        todo, seen = [start], {start}
        while todo:
            more = graph[todo.pop()] & allowed - seen
            seen.update(more)
            todo.extend(more)
        return seen

    for lang in ('', '.zh'):
        home = prefix + 'index' + lang + '.html'
        names = {prefix + n + lang + '.html' for n in ('index', 'verification', 'memo', *PAPERS)}
        names.update(prefix + 'read-' + i + lang + '.html' for i in PAPERS)
        require(names <= pages.keys() and names - {home} <= graph[home], home)
        require(all(home in reach(p, names) for p in names), f'no way home: {lang}')
        require(pages[home].sections[0] == 'papers', 'paper list below media')
        suffix = '.zh-CN' if lang else ''
        require('docs/CONTRIBUTIONS' + suffix + '.md' in graph[home], 'contribution locale')
        if not light:
            missing = docs - reach('README' + suffix + '.md', docs)
            require(missing == {'AGENTS.md'}, f'unreachable documents: {missing}')
    print('Light' if light else 'Full', len(pages), 'pages,', len(docs), 'documents, local links', counts)
