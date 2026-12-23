---
name: al-physics-paper-maker
description: Select and assemble Cambridge 9702 AS/A Level physics past-paper questions into a printable PDF and optional mark scheme. Use for chapter-and-mark-based question selection or an exact source-question list; verify syllabus coverage, duplicate avoidance, question, figure and table numbering, cover, formula tables and pagination.
---

# AL Physics Paper Maker

Make a verified paper from teacher-provided 9702 past-paper PDFs. The bundled cover is under [assets](assets/). Obtain the applicable syllabus from the user; for 2025–2027, point them to the [official Cambridge 9702 syllabus](https://www.cambridgeinternational.org/Images/664565-2025-2027-syllabus.pdf). This is a guided agent workflow, not a one-command assembler.

## Choose the workflow

- For a mark target plus chapters/topics, read [question selection](references/selection.md) first. If the user also asks to 出卷, continue with [paper assembly](references/assembly.md) using its verified source map.
- For an exact list of source questions or a revision to an assembled paper, read [paper assembly](references/assembly.md) directly. Apply its syllabus and avoidance checks; do not silently substitute an explicitly requested question.
- Create an answer/mark-scheme PDF only when requested.

## Resolve inputs for this run

Use the read-only `assets/past-papers/AL/` directory relative to this Skill's `SKILL.md` unless the user specifies another library. Teachers supply the PDFs. Scan subfolders directly without a manifest. If the folder is empty, check configured fallback paths or ask for the library. Match long-form `Question Paper` filenames to `Mark Scheme` alongside the usual `_qp_` to `_ms_` convention. Verify printed codes and source pages.

Identify the avoidance folder or explicit statement that there are no avoidance files, output folder, and applicable syllabus. Ask for a missing paper number; selection also needs target marks and chapters/topics. Obtain exam duration before editing the cover, and exam type before assigning the final filename. Do not infer either from mark total. A suitable source PDF or matching full syllabus supplies any required Data/Formulae table.

Never write scripts, intermediate files, or final PDFs into the past-paper library. Keep the `Output` folder outside it; if the user has not chosen a destination, use an `Output` folder in the active exam project, not in this Skill package. Re-inventory the library and avoidance folder for each new paper. Refresh avoidance checks before delivery. Include the HTML selection record for chapter-based selections. Do not treat an absent or unreadable avoidance folder as a successful duplicate check.

The bundled [cover template](assets/cover-template.pdf) has no prefilled school name or centre number, but retains example exam type, duration, marks, page count, and a page-two code. Replace or clear all stale fields for each paper. Use a user-specified cover instead when requested.

Before delivering, apply the final checks in [paper assembly](references/assembly.md), reopen the final PDFs, and report the source mapping, marks, duplicate-check result, and any unresolved PDF text-layer or Fig-number issue.
