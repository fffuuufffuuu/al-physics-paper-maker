# Shareable AL Physics Skill Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Publish a portable single-skill package for AL physics question selection and paper assembly.

**Architecture:** One entrypoint routes into two references. A read-only Python helper accepts explicit input paths; a PDF asset provides the approved cover, while the syllabus, source papers and avoidance files remain external.

**Tech Stack:** Codex Skill Markdown, Python 3.12, `pypdf`, `reportlab`, PDF render/check tools, Git/GitHub.

**Spec:** `docs/superpowers/specs/2026-11-09-shareable-skill-design.md`

## Global Constraints

- Public repository `al-physics-paper-maker`; one installable Skill; retain original local skills and cover unchanged.
- Bundle a school-neutralized two-page cover; link the official syllabus and exclude source papers, avoidance files and generated output.
- MITNC-1.1 covers newly written Skill text and code only; the bundled cover retains original rights.
- No absolute machine-specific paths in distributable code or instructions.

## Review Focus

- Missing library path must fail clearly: Task 2 test.
- Missing avoid directory must not count as a duplicate check: Task 2 test and Task 3 instruction.
- Cover text may survive a visual-only overlay: Task 1 extraction and render check.
- User-supplied syllabus may be mistaken for Data/Formulae: Task 3 instruction check.
- A local commit is not proof of publication: Task 4 GitHub read-back.

---

### Task 1: Prepare shareable PDF assets

**Files:** Create `assets/cover-template.pdf`, `ASSET_RIGHTS.md`.

- [ ] Inspect the source cover and record identifiers.
- [ ] Remove identifiers from the copied cover's content and appearance, preserving the original.
- [ ] Reopen the cover; verify page count, extract text and render it.

### Task 2: Make the index helper portable

**Files:** Create `scripts/candidate_index.py`, `tests/test_candidate_index.py`.

**Interfaces:** `list --library PATH --paper NN`; `compare --source PDF --question N --avoid-dir PATH`.

- [ ] Copy the existing helper and tests.
- [ ] Add failing tests for missing `--library` and `--avoid-dir`.
- [ ] Remove hard-coded defaults and require both flags in their respective commands.
- [ ] Run all behavior tests and check for machine paths.

### Task 3: Write the single Skill and public-use files

**Files:** Create `SKILL.md`, `references/selection.md`, `references/assembly.md`, `README.md`, `requirements.txt`, `LICENSE`, `.gitignore`.

- [ ] Port both workflows without changing selection, assembly or naming rules.
- [ ] Document installation, required external inputs, bundled asset rights and limitations.
- [ ] Validate the Skill, links and absence of hard-coded local paths.

### Task 4: Publish and verify

**Files:** Git repository metadata and commit only.

- [ ] Review package file list and make a local commit.
- [ ] Create a public GitHub repository and push using an authenticated route.
- [ ] Read back public visibility, remote tree and asset metadata.
