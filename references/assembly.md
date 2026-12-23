# Paper assembly and final checks

Use this for an exact source-question list, or after [selection](selection.md) has established and verified a set. The source library is read-only; put finished PDFs in the user's Output folder. Do not overwrite an earlier output silently.

## Source map and inputs

For each chosen question, record the exact `qp` filename, original question and page span, retained parts and marks, new number, source Fig labels, and answer location. When answers are requested, locate the matching `ms` by replacing `_qp_` with `_ms_` or `Question Paper` with `Mark Scheme` and confirm the printed paper code and question inside both PDFs. Check the next question's start and `[Total: n]` or older subpart marks; a selected question may span pages. For a partial question, isolate only the requested parts and matching answer rows.

Even for an exact user-supplied question list, inventory the avoidance folder and compare each question's stem, values, figures and subparts against its files using the checks in [selection](selection.md). Map each retained part against the user-supplied applicable syllabus, checking whether older questions still assess current outcomes. Report conflicts or outdated content and let the user decide whether to replace explicitly chosen questions. If avoidance material or syllabus is unavailable, report what was not checked.

Use the bundled [two-page cover](../assets/cover-template.pdf) unless the user specifies another. Preserve both pages unless the user says otherwise. The bundled cover has blank school/centre fields but **sample** `FINAL`, `120 minutes`, 100 marks, 16 pages, `AL 12 Physics`, and a page-two code; replace or clear every field that does not match the actual paper. Recheck duration, marks, question count and final page count after all pages are fixed. Use the user-supplied applicable syllabus for outcome mapping. Copy complete Data/Formulae or constants pages from a suitable original `qp`, matching full syllabus, or user-specified source, record which source, and check that the chosen version fits the assembled paper.

## Build

- Copy complete original PDF question pages at print quality where possible, retaining vector text, figures, answer space and symbols. Determine spans from extracted text/coordinates **and** rendered pages. For retained subparts, remove excluded parts, associated marks, diagrams and answer space without cutting off wanted material; recalculate totals.
- Renumber visible questions in the requested order. For each figure, update its caption/label **and every** in-text `Fig.` reference from the old question prefix to the new one, including figure artwork and answer diagrams. Keep suffixes (`.1`, `.2`, …) unless duplicates require a unique remap. Never blindly replace numbers in equations, measurements or unrelated text.
- Remove only inherited page furniture: original page numbers, paper/variant codes, copyright lines and `Turn over` prompts. Keep nearby question content. Prefer actual content-layer deletion/redaction or bounded retypesetting; a white overlay alone may leave old text searchable. Inspect both rendering and extracted text.
- After cover, Data/Formulae and question content are assembled, append the **fewest** blank pages needed to make the physical question-paper page count divisible by four. Each appended page has large centered `blank page`, otherwise empty, and gets its own footer. This rule does not automatically apply to the separate mark scheme.
- Apply pagination after the final order and blank pages are fixed: physical page 1 has no number; every physical page from 2, including cover/formula/blank pages, has `current/total` using the final count. Remove any inherited or duplicate footer. Independently paginate a requested answer PDF by its **own** page count.

## Mark scheme, when requested

Prefer keeping all scoring rows of one question together on a single answer page when they fit at a legible scale. Combine relevant portions across source pages in order, removing unrelated text, grid lines, images and diagrams. If a split is necessary, break between complete scoring groups, repeat the question number and column headings, indicate continuation and keep alternatives, marks and figures with their criteria. Repaginate the MS independently and verify no rows were lost or duplicated.

Extract only retained answer rows and figures. Keep original scoring criteria, alternatives, and mark codes (`B1`, `C1`, `M1`, `A1`, etc.) with a source identifier for teacher traceability. Renumber displayed questions and Fig references to match the paper. Normalize source-page rotation before adding text; inspect formulas, special symbols, tables and embedded diagrams. Clean source headers/footers and add its requested page numbering.

## Output naming

Name final PDFs `AL_Physics_Paper{paper}_{QP|MS}_{exam}[_Makeup].pdf`. `Paper{paper}` uses the paper number (for mixed `41`/`42`/`43`, use `Paper4`), `QP` means question paper and `MS` means mark scheme. Use `MT1` for the first monthly test, the specified `MT` number for another monthly test, `Mid` for midterm, and `Final` for final. Ask if the exam type is not given or clear. Add `_Makeup` only for a makeup exam; for example `AL_Physics_Paper4_QP_MT1_Makeup.pdf` and its `MS` counterpart.

## Figure and table typography

Map every figure and table by source paper, original question, kind and suffix. Update both captions and all references (including artwork and MS) together. Preserve suffixes, punctuation, font, weight, baseline and surrounding spacing. Never replace matching numerical data. Measure the complete new label with its actual font and compare its advance with the space between adjacent glyphs. When possible replace only the changed digits in the original text run. If the new text does not fit, retypeset the bounded phrase or line and reposition following text. Do not overlay a full number in a gap left by a single digit.

## Layout and consistency checks

On reopened QP and MS files, automatically compare each edited text run's glyph coordinates with its same-line neighbours. Check for collisions, lost word spaces, displaced punctuation and clipping against page or cell edges. Compare with original spacing, allowing intentional kerning and superscripts. Check extracted labels against the map and render enlarged crops of every edit including adjacent words, such as `Fig. 3.2 shows` and `Table 1.2 for`. Inspect image-only labels visually. Repair failures and rerun the affected checks before delivery.

For title-only edits or swaps, pair each paper with its own MS and record the permitted changed regions first. Preserve the latest corrected source. Compare original and output pages at the same scale, masking only approved title or identifier regions. Require identical unaffected content, page order, question numbers, marks, diagrams and scoring rows. Check the cover, second-page code, every MS header, filenames and any HTML record against the new identity. For content edits, verify each retained part against its source and answer, and investigate unexpected differences outside intended changes.

Before final export repeat the recursive avoidance snapshot check described in the selection workflow, including for exact lists. Reconcile changed files and any affected questions before releasing the QP, MS and selection record.

## Verify before delivery

1. Every retained question/part appears once in order, and no excluded part remains in the rendered paper or answer PDF. New numbers match the paper and mark scheme.
2. For **each** question, list all figure and table captions and `Fig.` and `Table` references in question text, artwork and answers. Every reference resolves; no old source-question prefix remains. Correct and rerun the check if needed.
3. Marks sum to the cover total and answer total; cover duration and actual page count agree. The QP's count is divisible by four; each added blank page is at the end, centered, numbered, and included in the cover total. Page 1 is unnumbered; later pages have one correct `current/total` footer.
4. Render and inspect changed pages, especially first/last pages, formulas, figures, cropped boundaries, overlays and answer tables. Reopen final PDFs and check page counts and extractable text. Normalized whitespace can help locate text split by tabs or line breaks, but visual checking is still required for artwork.

Report output links, source mapping, marks, avoidance result and any unresolved repeat, figure-number or text-layer limitation. Do not claim full verification while an issue remains.
