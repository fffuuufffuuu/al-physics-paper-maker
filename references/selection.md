# Question selection

Use this when the user asks for suitable questions by paper, mark target and chapters/topics. Read the original syllabus and PDFs; the index is a shortlist aid, not evidence that a question is complete, correctly marked or non-repeated.

## Eligibility and candidate pool

1. Ask for a missing paper number, target marks or chapter/topic scope. Record any mark tolerance, required/forbidden topics, syllabus edition, duration and answer-PDF request.
2. Usually select from one **paper number**. In `41`, `42`, `43`, the first digit is Paper 4 and the second is the variant/time zone. For Paper 4 without a variant restriction, mix `41`/`42`/`43` if useful; when an exact variant is specified, use only it. Do not assume mixed variants for other papers without direction.
3. For Paper 5, explain that its planning/analysis/evaluation emphasis may not assess every content outcome named by a chapter, even when that chapter appears as context. Resolve the objective before claiming broad content coverage.
4. Inventory all 9702 `qp` PDFs in the user-supplied library. Exclude the **two newest exam years present in that library**, not the two newest calendar years. State the excluded years. If fewer than three years exist, explain that the requested exclusion leaves no eligible pool.

## Search, verify and de-duplicate

Locate `scripts/candidate_index.py` relative to this Skill's `SKILL.md`. Run `python <skill-dir>/scripts/candidate_index.py list --library <library-path> --paper 42 --json` for an exact two-digit paper code. For unrestricted Paper 4, run it separately for `41`, `42` and `43`, then combine results. `--term` is an optional OR prefilter. The helper needs `pypdf`; its `UNINDEXED`, `needs_heading_review`, unknown-mark and inferred-mark flags require manual PDF/OCR review, not silent exclusion. A missing keyword hit does not rule out a diagram-based question.

Open or render every shortlisted source question. Confirm printed paper code, original question number, full page span and subparts, marks, figures, and the corresponding `_ms_` PDF if answers are wanted. Treat extracted boundaries/marks as provisional until checked in the source PDF.

Inventory the user's avoidance folder and its subfolders **before choosing**. For each shortlisted question run `python <skill-dir>/scripts/candidate_index.py compare --source <exact-qp-pdf> --question <original-number> --avoid-dir <avoidance-folder> --top 10`; compare stems, numbers, diagrams and subparts visually as well as by text. Exact reuse and close variants conflict. Inspect unreadable/scanned pages with OCR or visual review. If the helper reports `INCOMPLETE`, retain its available results and inspect each named unreadable file; do not claim a full duplicate check until that is resolved. If the user explicitly asked for a conflicting source question, report it and ask before substitution.

## Syllabus and set choice

Extract every numbered outcome in the requested chapters from the applicable syllabus. Record its printed code (for example `12.1(3)`) and actual wording. Read **all parts** of each candidate and map only outcomes genuinely assessed, including cross-chapter outcomes; a topic mentioned as context is not enough. Build an outcome-by-candidate matrix with verified marks and repeat status.

Seek marks near the user's target while maximizing distinct requested outcomes and avoiding severe chapter imbalance. Prefer one question from each original source PDF; use a second only when its added coverage or mark fit materially improves the set, and explain why. Never silently drop an outcome, exceed a stated tolerance, or relax a hard constraint. State specific uncovered outcomes and the trade-off when complete coverage is infeasible.

## Selection result

Present one row per question, in this exact column order:

| 试卷编号 | 题号 | 涉及考纲（编号＋考纲内容） | 考题内容简述 | 总分值 |
|---|---:|---|---|---:|

Use the full source identifier without `.pdf` (for example `9702_s22_qp_41`), **original** question number, all genuinely assessed outcomes with code and original syllabus wording, a concise Chinese task summary, and verified whole-question marks. Below the table state target vs actual marks, excluded years, coverage and specific gaps, repeat-check result, and any one-per-source exception.

If the user asked only for a shortlist, stop here. If they asked for 出卷, pass the verified source map to [assembly](assembly.md) and recheck the final PDFs against this table.
