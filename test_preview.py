import unittest
from build import ROOT, preview


class PreviewTest(unittest.TestCase):
    def test_snapshot(self):
        self.assertEqual((ROOT / "docs/index.html").read_text(), preview())
