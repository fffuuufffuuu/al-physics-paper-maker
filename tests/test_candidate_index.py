"""Behavior checks for the read-only past-paper candidate helper."""

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "candidate_index.py"


def write_pdf(path: Path, pages: list[list[str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    pdf = canvas.Canvas(str(path), pagesize=A4)
    for lines in pages:
        y = 780
        for line in lines:
            pdf.drawString(50, y, line)
            y -= 22
        pdf.showPage()
    pdf.save()


class CandidateIndexTests(unittest.TestCase):
    def run_helper(self, *args: str) -> list[dict]:
        result = subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        return [json.loads(line) for line in result.stdout.splitlines() if line.strip()]

    def test_list_uses_skill_relative_bank_and_long_names(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            script = root / "scripts" / SCRIPT.name
            script.parent.mkdir()
            shutil.copyfile(SCRIPT, script)
            library = root / "assets" / "past-papers" / "AL"
            for name in ("9702_s24_qp_42.pdf", "9702_s25_qp_42.pdf",
                         "9702 Physics June 2026 Question Paper  42.pdf"):
                write_pdf(library / name, [["1 Describe the field. [2]"]])
            result = subprocess.run(
                [sys.executable, str(script), "list", "--paper", "42", "--json"],
                cwd=library, capture_output=True, text=True, encoding="utf-8", check=True,
            )
            self.assertEqual(json.loads(result.stdout)["year"], 2024)
            self.assertIn("[2025, 2026]", result.stderr)

    def test_compare_requires_explicit_avoid_directory(self) -> None:
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "compare", "--source", "missing.pdf", "--question", "1"],
            capture_output=True, text=True, encoding="utf-8", check=False,
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("--avoid-dir", result.stderr)

    def test_list_excludes_latest_two_library_years_and_other_papers(self) -> None:
        """Catches a calendar-year cutoff or a filter that mixes paper 41 and 42."""
        with tempfile.TemporaryDirectory() as temporary:
            library = Path(temporary)
            question_pages = [
                ["Cambridge Physics 9702", "Data and Formulae"],
                [
                    "1 (a) Explain why a satellite follows a circular orbit.",
                    "Use Newton's law of gravitation and centripetal acceleration.",
                    "[Total: 8]",
                    "2 (a) Describe the electric field between two charged plates.",
                    "[Total: 7]",
                ],
            ]
            for year in (22, 24, 25):
                write_pdf(library / str(2000 + year) / f"9702_s{year}_qp_42.pdf", question_pages)
            write_pdf(library / "2022" / "9702_s22_qp_41.pdf", question_pages)

            rows = self.run_helper("list", "--library", str(library), "--paper", "42", "--json")

        self.assertEqual([(row["paper_id"], row["question"], row["marks"]) for row in rows], [
            ("9702_s22_qp_42", 1, 8),
            ("9702_s22_qp_42", 2, 7),
        ])
        self.assertIn("satellite follows a circular orbit", rows[0]["text"])
        self.assertNotIn("Data and Formulae", rows[0]["text"])

    def test_compare_finds_renumbered_copy_in_avoid_pdf(self) -> None:
        """Catches overlap prefilter missing a repeated stem after renumbering."""
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / "9702_s22_qp_42.pdf"
            avoid = root / "avoid" / "workbook.pdf"
            stem = "Calculate the acceleration of a satellite in a circular orbit around Earth using the gravitational force and the orbital radius given in the diagram."
            write_pdf(source, [["1 (a) " + stem, "[Total: 9]"]])
            write_pdf(avoid, [["Exercise 14", "5 (a) " + stem]])

            rows = self.run_helper(
                "compare", "--source", str(source), "--question", "1",
                "--avoid-dir", str(avoid.parent), "--top", "1", "--json",
            )

        self.assertEqual(rows[0]["avoid_file"], "workbook.pdf")
        self.assertGreater(rows[0]["score"], 0.3)

    def test_list_infers_legacy_question_marks_when_total_markers_are_absent(self) -> None:
        """Catches older papers disappearing because they only show subpart marks."""
        with tempfile.TemporaryDirectory() as temporary:
            library = Path(temporary)
            old_pages = [
                ["Cambridge Physics 9702", "Data and Formulae"],
                ["1 (a) State Newton's law of gravitation. [2]", "(b) Calculate orbital speed. [3]"],
                ["2 A charged sphere moves in a field.", "(a) Describe the force. [1]", "(b) Calculate the field strength. [3]"],
            ]
            for year in (10, 24, 25):
                write_pdf(library / str(2000 + year) / f"9702_s{year}_qp_42.pdf", old_pages)

            rows = self.run_helper("list", "--library", str(library), "--paper", "42", "--json")

        self.assertEqual([(row["question"], row["marks"]) for row in rows], [(1, 5), (2, 4)])
        self.assertTrue(all(row["needs_heading_review"] for row in rows))

    def test_list_keeps_questions_between_printed_totals(self) -> None:
        """Catches a modern paper losing questions without a printed [Total:]."""
        with tempfile.TemporaryDirectory() as temporary:
            library = Path(temporary)
            pages = [[
                "1 (a) Define gravitational potential. [3]",
                "[Total: 3]",
                "2 (a) Calculate the satellite period. [2]",
                "(b) Describe the orbit. [4]",
                "3 (a) State the conservation law. [2]",
                "[Total: 2]",
            ]]
            for year in (22, 24, 25):
                write_pdf(library / str(2000 + year) / f"9702_s{year}_qp_42.pdf", pages)

            rows = self.run_helper("list", "--library", str(library), "--paper", "42", "--json")

        self.assertEqual([(row["question"], row["marks"]) for row in rows], [(1, 3), (2, 6), (3, 2)])

    def test_list_deduplicates_identical_source_pdf_copies(self) -> None:
        """Catches the same exam PDF being counted twice from two library folders."""
        with tempfile.TemporaryDirectory() as temporary:
            library = Path(temporary)
            pages = [["1 (a) Describe a field. [4]", "[Total: 4]"]]
            original = library / "2022" / "9702_s22_qp_42.pdf"
            duplicate = library / "duplicate" / "9702_s22_qp_42.pdf"
            write_pdf(original, pages)
            duplicate.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(original, duplicate)
            for year in (24, 25):
                write_pdf(library / str(2000 + year) / f"9702_s{year}_qp_42.pdf", pages)

            rows = self.run_helper("list", "--library", str(library), "--paper", "42", "--json")

        self.assertEqual([(row["paper_id"], row["question"]) for row in rows], [("9702_s22_qp_42", 1)])

    def test_unmarked_question_has_unknown_marks_and_review_flag(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            library = Path(temporary)
            for year in (22, 24, 25):
                write_pdf(library / f"9702_s{year}_qp_42.PDF", [["1 Describe the field around a charged sphere."]])
            rows = self.run_helper("list", "--library", str(library), "--paper", "42", "--json")
            plain = subprocess.run(
                [sys.executable, str(SCRIPT), "list", "--library", str(library), "--paper", "42"],
                capture_output=True, text=True, encoding="utf-8", check=False,
            )

        self.assertEqual(len(rows), 1)
        self.assertIsNone(rows[0]["marks"])
        self.assertEqual(rows[0]["mark_method"], "unknown")
        self.assertIn("unknown marks", plain.stdout)
        self.assertIn("REVIEW MARKS/HEADING", plain.stdout)

    def test_avoid_comparison_reports_unreadable_pdf_without_losing_other_results(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / "9702_s22_qp_42.pdf"
            avoid = root / "avoid"
            stem = "Explain the gravitational force on a satellite moving in a circular orbit."
            write_pdf(source, [["1 (a) " + stem, "[Total: 4]"]])
            write_pdf(avoid / "readable.PDF", [[stem]])
            (avoid / "damaged.pdf").write_bytes(b"not a PDF")
            result = subprocess.run(
                [sys.executable, str(SCRIPT), "compare", "--source", str(source),
                 "--question", "1", "--avoid-dir", str(avoid), "--json"],
                capture_output=True, text=True, encoding="utf-8", check=False,
            )

        self.assertEqual(result.returncode, 2)
        self.assertIn("INCOMPLETE avoidance check", result.stderr)
        self.assertIn("damaged.pdf", result.stderr)
        self.assertIn("readable.PDF", result.stdout)


if __name__ == "__main__":
    unittest.main()
