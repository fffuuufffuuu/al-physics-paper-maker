# AL Physics Paper Maker

A single Codex Skill for selecting Cambridge 9702 AS/A Level Physics past-paper questions and assembling a printable question paper plus an optional matching mark scheme. It preserves source PDF pages where practical and requires visual/text checks before delivery. The Skill guides an agent; it is **not** a one-command PDF generator.

## Install

Place this entire repository folder at either `~/.agents/skills/al-physics-paper-maker` (user-wide) or `<your-project>/.agents/skills/al-physics-paper-maker` (project-local). Keep `SKILL.md`, `references/`, `scripts/` and `assets/` together. In the Python environment used for PDF work, install dependencies from the Skill folder with `python -m pip install -r requirements.txt`.

Then ask Codex for either an open-ended selection such as “Use Paper 4 questions from chapters 17–19 for about 50 marks; make the paper and answers,” or an exact list such as “Assemble 9702_s22_qp_42 Question 4 and 9702_m23_qp_42 Question 3.” The Skill will ask for any missing paper number, duration, exam type or required input location.

## Supply for each exam project

- A folder containing Cambridge 9702 `qp` PDFs named like `9702_s22_qp_42.pdf`, and corresponding `ms` PDFs if answers are wanted. The Skill never changes this library and the repository does not include it.
- The avoidance folder of exercise books or previously used papers, or an explicit statement that there are no avoidance files. The Skill checks it afresh for every new selection.
- An output folder outside the source library. If none is chosen, the Skill uses an `Output` folder in the active exam project, not inside its installation directory.
- The applicable syllabus PDF, supplied by the user. The [official Cambridge 9702 syllabus](https://www.cambridgeinternational.org/Images/664565-2025-2027-syllabus.pdf) is the source for 2025–2027. Use an appropriate source question paper or matching full syllabus for Data/Formulae pages.

The bundled [cover template](assets/cover-template.pdf) has its school name, centre number and top-right school-mark image removed. It still contains example exam text (`FINAL`, 120 minutes, 100 marks, 16 pages and a page-two code). The agent must replace or clear those values for every produced paper. A different cover can be supplied by the user.

## Helper and checks

`scripts/candidate_index.py` is a read-only shortlist aid; it does not verify boundaries, marks, syllabus outcomes or non-repetition by itself. Supply explicit paths:

```text
python "PATH_TO_SKILL_DIR/scripts/candidate_index.py" list --library "PATH_TO_PASTPAPERS" --paper 42 --json
python "PATH_TO_SKILL_DIR/scripts/candidate_index.py" compare --source "PATH_TO_QP_PDF" --question 4 --avoid-dir "PATH_TO_AVOID_FOLDER" --top 10
```

From the Skill folder, run `python -m unittest discover -s tests -v` to check the helper and cover asset. The finished paper still needs the page-by-page audit in [assembly](references/assembly.md), especially Fig references embedded in artwork.

## Rights

New Skill text, documentation and code are MIT-licensed. The bundled cover PDF is **not** MIT-licensed; see [asset rights](ASSET_RIGHTS.md). No original syllabus, past papers, mark schemes, avoidance workbooks or generated exams are in this repository.
