"""Negative controls use a separate, temporary miniature checkout."""
from pathlib import Path
import tempfile
import unittest

import pymupdf

from build_site import ROOT, SUMS, copy, files, manifest, verify
from render import table, verify_lock


class Integrity(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for path in files(ROOT):
            if path.startswith(('papers/', 'formal/GPC/', 'formal/THEOREMS', 'site/pages-', 'tools/edition.')):
                copy(ROOT / path, self.root / path)
        self.cn = self.root / 'formal/THEOREMS.zh-CN.md'
        verify_lock(self.root)

    def reseal(self):
        (self.root / SUMS).write_text(manifest(self.root, files(self.root)))
        verify(self.root)

    def test_same_page_count_different_pdf(self):
        pdf = self.root / 'papers/II/paper.pdf'
        with pymupdf.open(pdf) as original:
            count = len(original)
        with pymupdf.open() as blank:
            for _ in range(count):
                blank.new_page()
            pdf.write_bytes(blank.tobytes())
        self.reseal()
        with self.assertRaisesRegex(ValueError, 'papers/II/paper.pdf'):
            verify_lock(self.root)

    def test_wrong_paper(self):
        self.cn.write_text(self.cn.read_text().replace('../papers/II/', '../papers/IV/', 1))
        self.reseal()
        with self.assertRaisesRegex(ValueError, 'wrong paper'):
            table(self.root, '.zh')

    def test_wrong_namespace(self):
        self.cn.write_text(self.cn.read_text().replace('GPC.II.', 'GPC.IV.', 1))
        self.reseal()
        with self.assertRaisesRegex(ValueError, 'namespace'):
            table(self.root, '.zh')

    def test_same_paper_swapped_scope(self):
        lines = self.cn.read_text().splitlines()
        a, b = [n for n, row in enumerate(lines) if 'GPC.I.' in row][:2]
        left, right = [lines[n].rsplit(' | **', 1) for n in (a, b)]
        lines[a], lines[b] = left[0]+' | **'+right[1], right[0]+' | **'+left[1]
        self.cn.write_text('\n'.join(lines)+'\n')
        self.reseal()
        with self.assertRaisesRegex(ValueError, 'claims.zh'):
            verify_lock(self.root)

    def test_missing_manifest_entry(self):
        self.reseal()
        (self.root / 'unlisted.txt').write_text('test')
        with self.assertRaisesRegex(ValueError, 'coverage'):
            verify(self.root)


if __name__ == '__main__':
    unittest.main(verbosity=2)
