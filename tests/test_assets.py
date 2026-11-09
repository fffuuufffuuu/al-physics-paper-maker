"""Checks that public PDF assets open and the shared cover is school-neutral."""

from pathlib import Path
import unittest

import pymupdf
from pypdf import PdfReader


ROOT = Path(__file__).resolve().parents[1]


class AssetTests(unittest.TestCase):
    def test_cover_omits_prefilled_school_and_centre_number(self) -> None:
        path = ROOT / "assets" / "cover-template.pdf"
        self.assertTrue(path.is_file(), "Bundled cover is missing")
        cover = PdfReader(str(path))
        self.assertEqual(len(cover.pages), 2)
        with pymupdf.open(path) as document:
            page = document[0]
            self.assertFalse(page.get_textbox(pymupdf.Rect(190, 208, 500, 239)).strip())
            self.assertFalse(page.get_textbox(pymupdf.Rect(150, 290, 280, 322)).strip())
            self.assertFalse(page.get_images(full=True), "Top-right school-mark image remains")

if __name__ == "__main__":
    unittest.main()
