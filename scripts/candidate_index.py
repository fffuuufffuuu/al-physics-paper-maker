"""Read-only candidate inventory and avoidance-text prefilter for 9702 PDFs.

Requires pypdf. Output is a shortlist aid, not verified question boundaries,
syllabus mapping, or proof that a diagram is not repeated.
"""

from __future__ import annotations

import argparse
from bisect import bisect_right
from hashlib import sha256
import json
import re
import sys
from pathlib import Path

from pypdf import PdfReader


DEFAULT_LIBRARY = Path(__file__).resolve().parents[1] / "assets" / "past-papers" / "AL"
LONG_QP = re.compile(
    r"9702 Physics (?:March|June|November) (20[0-9]{2}) Question Paper\s+([0-9]{2})\.pdf",
    re.IGNORECASE,
)
QP_NAME = re.compile(r"^9702_([msw])(\d{2})_qp_(\d{2})\.pdf$", re.IGNORECASE)
TOTAL = re.compile(r"\[\s*Total\s*:\s*(\d+)\s*\]", re.IGNORECASE)
WORD = re.compile(r"[a-z]+|\d+(?:\.\d+)?", re.IGNORECASE)
HEADING = re.compile(r"(?m)^[ \t]*(\d{1,2})[ \t]+(?=\(|[A-Z])")
SUBPART_MARK = re.compile(r"\[\s*(\d{1,2})\s*\]")


def clean_text(value: str) -> str:
    value = re.sub(r"\.{5,}|_{5,}", " ", value)
    return " ".join(value.split())


def read_questions(path: Path) -> list[dict]:
    """Index sequential question headings; marks/boundaries need source review."""
    reader = PdfReader(str(path), strict=True)
    page_texts = [page.extract_text() or "" for page in reader.pages]
    page_offsets = []
    offset = 0
    for text in page_texts:
        page_offsets.append(offset)
        offset += len(text) + 1
    combined = "\n".join(page_texts)
    questions: list[dict] = []
    headings = []
    expected = 1
    for match in HEADING.finditer(combined):
        if int(match.group(1)) == expected:
            headings.append(match)
            expected += 1
    for index, heading in enumerate(headings):
        end = headings[index + 1].start() if index + 1 < len(headings) else len(combined)
        text = combined[heading.start() : end]
        totals = TOTAL.findall(text)
        if len(totals) == 1:
            marks = int(totals[0])
            method = "printed_total"
        else:
            subpart_marks = SUBPART_MARK.findall(text)
            marks = sum(int(value) for value in subpart_marks) if subpart_marks else None
            method = "summed_subparts" if subpart_marks else "unknown"
        questions.append(
            {
                "question": index + 1,
                "marks": marks,
                "end_page": bisect_right(page_offsets, max(heading.start(), end - 1)),
                "text": clean_text(text),
                "needs_heading_review": method != "printed_total",
                "mark_method": method,
            }
        )
    return questions


def source_files(library: Path) -> tuple[list[tuple[Path, int, str]], list[int]]:
    if not library.is_dir():
        raise ValueError(f"Library not found: {library}")
    found: list[tuple[Path, int, str]] = []
    for path in library.rglob("*"):
        if not path.is_file() or path.suffix.lower() != ".pdf":
            continue
        match = QP_NAME.fullmatch(path.name)
        if match:
            found.append((path, 2000 + int(match.group(2)), match.group(3)))
        elif long_name := LONG_QP.fullmatch(path.name):
            found.append((path, int(long_name.group(1)), long_name.group(2)))
    years = sorted({year for _, year, _ in found})
    if len(years) < 3:
        raise ValueError(f"Provide 9702 question papers from at least three exam years in {library} or use --library PATH (latest two years excluded)")
    return found, years[-2:]


def print_row(row: dict, as_json: bool) -> None:
    if as_json:
        print(json.dumps(row, ensure_ascii=False))
    else:
        marks = f"{row['marks']} marks" if row['marks'] is not None else "unknown marks"
        review = "\tREVIEW MARKS/HEADING" if row["needs_heading_review"] else ""
        print(
            f"{row['paper_id']}\tQ{row['question']}\t{marks}"
            f"\tend PDF page {row['end_page']}{review}\t{row['text'][:180]}"
        )


def list_candidates(args: argparse.Namespace) -> None:
    files, excluded = source_files(args.library)
    print(f"Excluded latest library years: {excluded}", file=sys.stderr)
    selected = sorted(
        (path, year)
        for path, year, paper in files
        if paper == args.paper and year not in excluded
    )
    if not selected:
        raise ValueError(f"No eligible 9702 qp_{args.paper} PDFs")
    unique: dict[str, tuple[Path, int]] = {}
    for path, year in selected:
        prior = unique.get(path.stem)
        if prior is not None:
            if sha256(path.read_bytes()).digest() != sha256(prior[0].read_bytes()).digest():
                raise ValueError(f"Different PDFs share exam ID {path.stem}: {prior[0]} and {path}")
            print(f"Identical duplicate source skipped: {path}", file=sys.stderr)
            continue
        unique[path.stem] = (path, year)
    failures = []
    for path, year in unique.values():
        try:
            questions = read_questions(path)
        except Exception as exc:
            failures.append(f"{path}: {type(exc).__name__}: {exc}")
            continue
        if not questions:
            print(f"UNINDEXED: no question boundaries found in {path}", file=sys.stderr)
        for question in questions:
            row = {"paper_id": path.stem, "year": year, "source": str(path), **question}
            if args.term and not any(term.lower() in row["text"].lower() for term in args.term):
                continue
            print_row(row, args.json)
    if failures:
        raise ValueError("INCOMPLETE candidate index; unreadable PDFs: " + "; ".join(failures))


def shingles(value: str, size: int = 5) -> set[tuple[str, ...]]:
    tokens = WORD.findall(value.lower())
    return {tuple(tokens[i : i + size]) for i in range(max(0, len(tokens) - size + 1))}


def overlap_score(candidate: set[tuple[str, ...]], page_text: str) -> float:
    other = shingles(page_text)
    if not candidate or not other:
        return 0.0
    return len(candidate & other) / min(len(candidate), len(other))


def compare_avoid(args: argparse.Namespace) -> None:
    if not args.avoid_dir.is_dir():
        raise ValueError(f"Avoid folder not found: {args.avoid_dir}")
    questions = read_questions(args.source)
    if args.question < 1 or args.question > len(questions):
        raise ValueError(f"Question {args.question} not found by [Total:] markers in {args.source}")
    candidate = shingles(questions[args.question - 1]["text"])
    if not candidate:
        raise ValueError("Candidate has no extractable question text; inspect visually")
    results: list[dict] = []
    unreadable: list[str] = []
    pdfs = sorted(path for path in args.avoid_dir.rglob("*") if path.is_file() and path.suffix.lower() == ".pdf")
    if not pdfs:
        raise ValueError(f"No PDFs found under {args.avoid_dir}")
    for path in pdfs:
        try:
            reader = PdfReader(str(path), strict=True)
            texts = [page.extract_text() or "" for page in reader.pages]
        except Exception as exc:
            unreadable.append(f"{path}: {type(exc).__name__}: {exc}")
            continue
        for index, text in enumerate(texts):
            if len(clean_text(text)) < 30:
                unreadable.append(f"{path.name}: PDF page {index + 1}")
            for window in (1, 2):
                if index + window > len(texts):
                    continue
                score = overlap_score(candidate, " ".join(texts[index : index + window]))
                if score:
                    results.append(
                        {
                            "avoid_file": path.name,
                            "avoid_path": str(path),
                            "page_start": index + 1,
                            "page_end": index + window,
                            "score": round(score, 3),
                        }
                    )
    if unreadable:
        print("Pages needing OCR/visual review: " + "; ".join(unreadable), file=sys.stderr)
    print("Text overlap is a prefilter; inspect stems, numbers, diagrams, and subparts.", file=sys.stderr)
    for row in sorted(results, key=lambda item: item["score"], reverse=True)[: args.top]:
        if args.json:
            print(json.dumps(row, ensure_ascii=False))
        else:
            print(
                f"{row['score']:.3f}\t{row['avoid_file']}"
                f"\tPDF pages {row['page_start']}-{row['page_end']}"
            )
    if unreadable:
        raise ValueError("INCOMPLETE avoidance check; OCR/visual review required: " + "; ".join(unreadable))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    listing = subparsers.add_parser("list", help="List candidate questions for one exact paper code")
    listing.add_argument("--library", type=Path, default=DEFAULT_LIBRARY, help="Override the local AL folder")
    listing.add_argument("--paper", required=True, help="Exact two-digit code, e.g. 42; not 4x")
    listing.add_argument("--term", action="append", help="Optional text prefilter; repeat for OR search")
    listing.add_argument("--json", action="store_true", help="Emit full-text JSON lines")
    listing.set_defaults(run=list_candidates)
    comparison = subparsers.add_parser("compare", help="Rank avoidance PDF pages by text overlap")
    comparison.add_argument("--source", type=Path, required=True)
    comparison.add_argument("--question", type=int, required=True)
    comparison.add_argument("--avoid-dir", type=Path, required=True)
    comparison.add_argument("--top", type=int, default=10)
    comparison.add_argument("--json", action="store_true")
    comparison.set_defaults(run=compare_avoid)
    args = parser.parse_args()
    try:
        if args.command == "list" and not re.fullmatch(r"\d{2}", args.paper):
            raise ValueError("--paper must be one exact two-digit code such as 42")
        args.run(args)
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
