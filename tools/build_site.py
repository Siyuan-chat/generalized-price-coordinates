"""Rebuild in an isolated tree, verify, then export complete and reading-only archives."""
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile

from render import PAPERS, digest, lock, render, require, verify_lock
from structure import MD, validate

ROOT = Path(__file__).resolve().parents[1]
SUMS = 'SHA256SUMS'
GENERATED = re.compile(r'site/(?:(?:index|verification|(?:read-)?[IV]+)(?:\.zh)?\.html|(?:pages|toc)-[IV]+\.js)$')


def files(root):
    def ignore(directory, names):
        ignored = {'.git', '.DS_Store', '__pycache__', '.venv', 'results', 'Data.csv', 'lean-audit.txt'}
        if directory == root:
            ignored.add('build')
        if directory == root / 'formal':
            ignored.add('.lake')
        return [n for n in names if n not in ignored and not n.endswith('.pyc')]

    paths = set()
    for directory, dirs, names in root.walk():
        dirs[:] = ignore(directory, dirs)
        for name in ignore(directory, names):
            p = directory / name
            require(p.is_file() and not p.is_symlink(), f'not a regular file: {p}')
            paths.add(p.relative_to(root).as_posix())
    return paths


def sources():
    paths = files(ROOT)
    if (ROOT / '.git').exists():
        listing = subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT).decode()
        tracked = set(listing.rstrip('\0').split('\0'))
    else:
        tracked = {s[66:] for s in (ROOT / SUMS).read_text().splitlines()} | {SUMS}
    extra = paths - tracked
    missing = {p for p in tracked - paths if not GENERATED.fullmatch(p)}
    require(not extra and not missing, f'check release inventory: extra={extra}, missing={missing}')
    return paths


def manifest(root, paths):
    return ''.join(f'{digest(root / p)}  {p}\n' for p in sorted(paths - {SUMS}))


def verify(root):
    paths = files(root)
    require((root / SUMS).read_text() == manifest(root, paths), f'{root}: manifest or file coverage mismatch')
    return paths


def copy(src, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)


def light_text(s):
    s = re.sub(r'<section id="?(?:films(?:-[iv]+)?|journal)"?>.*?</section>', '', s, flags=re.S)
    s = re.sub(r'<script [^>]*films\.js[^>]*></script>', '', s)
    s = re.sub(r'<a [^>]*href=[^>]*#(?:films|journal)[^>]*>.*?</a>', '', s, flags=re.S)
    return re.sub(r'((?:href|content|src)="?)\.\./', r'\1', s)


def light_doc(path, s):
    """Keep references to the included papers, without editing their files."""
    prefix = '../' * path.count('/')
    lang = '.zh' if path.endswith('.zh-CN.md') else ''

    def replace(m):
        text, url = m.groups()
        if url.startswith('video/'):
            return ''
        if url.startswith('site/'):
            return f'[{text}]({prefix}index{lang}.html)'
        paper = re.fullmatch(r'(?:\.\./)*papers/([IV]+)(?:/README(?:\.zh-CN)?\.md)?/?', url)
        if paper:
            return f'[{text}]({prefix}{paper[1]}{lang}.html)'
        return m[0]

    s = re.sub(r'<!-- lessons -->.*?<!-- /lessons -->\n\n', '', s, flags=re.S)
    s = MD.sub(replace, s)
    if path.startswith('README'):
        note = ('轻量阅读包 · [打开中文主页](index.zh.html)。完整构建和视频请使用完整仓库。' if lang else
                'Reading edition · [Open the site](index.html). Use the full repository for builds and videos.')
        s = re.sub(r'^(?:Open the \[home page\]|完整仓库解压后打开).*?\n\n', '', s, flags=re.M)
        s = note + '\n\n' + s.replace(' · \n', '\n').replace('\n · [', '\n[')
    return s


def reading(full, root, paths):
    for name in sorted(paths):
        src = full / name
        if name.startswith('site/'):
            if src.name == 'films.js' or src.suffix not in ('.html', '.js', '.css', '.txt'):
                continue
            dst = root / src.name
            if src.suffix == '.html':
                dst.write_text(light_text(src.read_text()))
            else:
                copy(src, dst)
        elif name.startswith(('tools/', 'video/')) or name in {'重剪回看.html', SUMS, 'AGENTS.md', '.gitignore', '.gitattributes'}:
            continue
        elif name.startswith('papers/') and src.suffix == '.md':
            continue
        elif src.suffix == '.md':
            dst = root / name
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(light_doc(name, src.read_text()))
        else:
            copy(src, root / name)
    (root / SUMS).write_text(manifest(root, files(root)))


def archive(root, zip_path, unpack, light, browser):
    paths = verify(root)
    with zipfile.ZipFile(zip_path, 'w') as z:
        for p in sorted(paths):
            info = zipfile.ZipInfo(root.name + '/' + p, date_time=(2026, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            if not p.endswith(('.mp4', '.png', '.pdf')):
                info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, (root / p).read_bytes())
    with zipfile.ZipFile(zip_path) as z:
        z.extractall(unpack)
    extracted = unpack / root.name
    require(verify(extracted) == paths and (extracted / SUMS).read_bytes() == (root / SUMS).read_bytes(),
            'archive mismatch')
    validate(extracted, paths, light)
    if browser:
        site = extracted if light else extracted / 'site'
        subprocess.run(['node', ROOT / 'tools/browser.mjs', site], check=True)
    print(zip_path.name, len(paths), 'files', digest(zip_path))


def compare_tex(root):
    import pymupdf
    subprocess.run(['sh', 'build.sh'], cwd=root, check=True)
    for i in PAPERS:
        with pymupdf.open(root / f'build/{i}/paper.pdf') as a, pymupdf.open(root / f'papers/{i}/paper.pdf') as b:
            require(len(a) == len(b) and a.get_toc() == b.get_toc(), f'{i} outline changed')
            for x, y in zip(a, b):
                require(x.get_text() == y.get_text() and x.get_pixmap().digest == y.get_pixmap().digest,
                        f'{i} rebuilt PDF differs at page {x.number+1}')
            print(i, len(a), 'recompiled pages match text and rendering')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, help='new directory outside this checkout for both ZIPs')
    parser.add_argument('--browser', action='store_true', help='test both extractions in Chrome')
    parser.add_argument('--tex', action='store_true', help='recompile in scratch and compare the frozen PDFs')
    parser.add_argument('--write', action='store_true', help='update generated site files and checksums only')
    parser.add_argument('--new-edition', action='store_true', help='require --write and verify TeX before relocking')
    args = parser.parse_args()
    if args.new_edition and not args.write:
        parser.error('--new-edition requires --write')
    if args.out:
        out = args.out.resolve()
        require(not out.is_relative_to(ROOT) and not out.exists(), 'use a new external output directory')
    inputs = sources()
    if not args.write:
        verify(ROOT)
        verify_lock(ROOT)
    with tempfile.TemporaryDirectory(prefix='gpc-build-') as temp:
        scratch = Path(temp)
        full, light = scratch / 'research', scratch / 'reading'
        for name in sorted(inputs):
            if name != SUMS and not GENERATED.fullmatch(name):
                copy(ROOT / name, full / name)
        if args.tex or args.new_edition:
            compare_tex(full)
        render(full, ROOT)
        if args.new_edition:
            (full / 'tools/edition.json').write_text(json.dumps(lock(full), indent=2)+'\n')
        verify_lock(full)
        paths = files(full)
        (full / SUMS).write_text(manifest(full, paths))
        if not args.write:
            require((ROOT / SUMS).read_bytes() == (full / SUMS).read_bytes(), 'generated site drift')
        subprocess.run([sys.executable, 'site/audit.py'], cwd=full, check=True)
        reading(full, light, paths)
        for tree, filename in ((full, 'GPC-Research-I-V.zip'), (light, 'GPC-Reading.zip')):
            archive(tree, scratch / filename, scratch / 'unpacked', tree == light, args.browser)
        if args.write:
            for p in sorted(paths):
                if GENERATED.fullmatch(p) or (args.new_edition and p == 'tools/edition.json'):
                    if not (ROOT / p).exists() or digest(ROOT / p) != digest(full / p):
                        copy(full / p, ROOT / p)
            copy(full / SUMS, ROOT / SUMS)
        if args.out:
            out.mkdir(parents=True)
            for p in scratch.glob('*.zip'):
                copy(p, out / p.name)


if __name__ == '__main__':
    main()
