"""Split Journal.pdf at the two TeX bookmarks. Requires pypdf (tested with 6.21.4).

The printed folios stay in the combined edition's numbering. Keep the two
outputs in one directory for readers supporting remote GoTo actions.
"""
import argparse
from collections import Counter
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from pypdf.constants import PageLabelStyle
from pypdf.generic import ArrayObject, Fit, NameObject, NullObject, TextStringObject


def actions(doc):
    for page in doc.pages:
        for item in page.get('/Annots', []):
            link = item.get_object()
            if link.get('/Subtype') == '/Link':
                yield link['/A']


def outline_nodes(nodes):
    for node in nodes:
        if isinstance(node, list):
            yield from outline_nodes(node)
        else:
            yield node


def split(source, folder):
    pdf = PdfReader(source)
    headings = {item.title: pdf.get_destination_page_number(item)
                for item in pdf.outline if not isinstance(item, list)}
    lo, hi = headings['Online Supplement'], headings['Computational materials']
    n = len(pdf.pages)
    if not 0 < lo < hi < n:
        raise ValueError('The supplement must occupy its own block of pages.')
    parts = {'Manuscript.pdf': [*range(lo), *range(hi, n)],
             'Online_Supplement.pdf': list(range(lo, hi))}
    owner = {p: name for name, pages in parts.items() for p in pages}
    destinations = pdf.named_destinations
    target = {key: owner[pdf.get_destination_page_number(dest)]
              for key, dest in destinations.items()}
    folder.mkdir(parents=True, exist_ok=True)
    for name, pages in parts.items():
        out = PdfWriter()
        by_page = {p: i for i, p in enumerate(pages)}
        for p in pages:
            out.add_page(pdf.pages[p])
        title = pdf.metadata.title
        if pages[0] == lo:
            title += ' - Online Supplement'
        out.add_metadata({'/Title': title, '/Author': pdf.metadata.author})
        for i, p in enumerate(pages):
            if i == 0 or p != pages[i-1] + 1:
                j = i
                while j + 1 < len(pages) and pages[j+1] == pages[j] + 1:
                    j += 1
                out.set_page_label(i, j, style=PageLabelStyle.DECIMAL, start=p + 1)
        for key, dest in sorted(destinations.items()):
            if target[key] != name:
                continue
            idx = by_page[pdf.get_destination_page_number(dest)]
            arr = ArrayObject([out.pages[idx].indirect_reference, *dest.dest_array[1:]])
            out.add_named_destination_array(TextStringObject(key), arr)

        def add_outline(nodes, parent=None):
            last = None
            for item in nodes:
                if isinstance(item, list):
                    add_outline(item, last)
                    continue
                p = pdf.get_destination_page_number(item)
                last = None
                if p in by_page:
                    xyz = [None if isinstance(v, NullObject) else v for v in item.dest_array[2:]]
                    fit = Fit.xyz(*xyz) if item['/Type'] == '/XYZ' else Fit.fit()
                    last = out.add_outline_item(item.title, by_page[p], parent, fit=fit, is_open=False)
        add_outline(pdf.outline)
        for action in actions(out):
            if action['/S'] == '/GoTo':
                other = target[action['/D']]
                if other != name:
                    action[NameObject('/S')] = NameObject('/GoToR')
                    action[NameObject('/F')] = TextStringObject(other)
        out.write(folder / name)

    docs = {name: PdfReader(folder / name) for name in parts}
    link_count = outline_count = 0
    for name, doc in docs.items():
        assert doc.page_labels == [str(p + 1) for p in parts[name]]
        assert all(0 <= doc.get_destination_page_number(d) < len(doc.pages)
                   for d in doc.named_destinations.values())
        counts = Counter()
        for action in actions(doc):
            kind = action['/S']
            if kind in ('/GoTo', '/GoToR'):
                other = name if kind == '/GoTo' else action['/F']
                assert action['/D'] in docs[other].named_destinations
            counts[kind] += 1
        link_count += sum(counts.values())
        outline_count += len(list(outline_nodes(doc.outline)))
        print(name, len(doc.pages), 'pages', dict(counts))
    assert outline_count == len(list(outline_nodes(pdf.outline)))
    assert link_count == len(list(actions(pdf)))
    print('Verified all links and bookmark counts. Supplement folios', lo + 1, 'through', hi)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path, nargs='?', default=Path('Journal.pdf'))
    parser.add_argument('--out', type=Path, default=Path('submission'))
    args = parser.parse_args()
    split(args.source, args.out)
