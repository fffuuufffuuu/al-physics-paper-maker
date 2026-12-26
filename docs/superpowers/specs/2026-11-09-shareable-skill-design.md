# Shareable AL Physics Paper Maker — Design

## Intent

Publish one reusable Codex Skill combining the existing Cambridge 9702 question-selection and paper-assembly workflows. Another teacher supplies their own past-paper library and avoidance material, without editing paths tied to this computer.

## Scope and boundaries

- Preserve the current selection rules: ask for paper number if absent; Paper 4 may mix 41/42/43 unless a variant is fixed; exclude the two newest exam years in the supplied library; map actually assessed syllabus outcomes; avoid repeats; prefer one question per source PDF; present the five-column table.
- Preserve assembly rules: source-page quality, cover and Data/Formulae pages, question/Fig renumbering, original header/footer removal, optional mark scheme, pagination from physical page 2, and numbered `blank page` pages making the question-paper count divisible by four.
- Bundle the existing two-page cover after removing its prefilled school name and centre number from appearance and text layer. Keep the original PDF unchanged. All exam-specific cover fields must still be updated per use.
- Link to the official Cambridge 9702 syllabus and require each user to supply the applicable PDF. The syllabus is not bundled in this public repository.
- Exclude past-paper PDFs, avoidance workbooks, generated papers, and machine-specific paths. Users supply library and avoidance locations; output goes outside the source library.
- Publish one public GitHub repository `al-physics-paper-maker`. MITNC-1.1 covers new Skill text and code; the bundled cover PDF retains its original rights and is explicitly excluded.

## Approach and package

One `SKILL.md` routes to focused `references/selection.md` and `references/assembly.md`. Preserve the read-only candidate helper and behavior tests, replacing hard-coded defaults with required path flags. Bundle `assets/cover-template.pdf` and link the official syllabus. Add `README.md`, `requirements.txt`, `LICENSE`, and an asset-rights notice for public use. This is a guided agent workflow, not a one-command PDF assembler.

## Acceptance

- No local absolute paths in distributable instructions or script; CLI requires explicit library/avoid locations.
- The bundled cover has no school name or centre number in rendered pixels or extracted text; it opens with the expected page count.
- Candidate-index tests and Skill structural validation pass; package links resolve.
- Public GitHub default branch contains the verified package, including binary assets.
