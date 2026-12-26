# AL Physics Paper Maker

A single Codex Skill for selecting Cambridge 9702 AS/A Level Physics past-paper questions and assembling a printable question paper plus an optional matching mark scheme. It preserves source PDF pages where practical and requires visual/text checks before delivery. The Skill guides an agent; it is **not** a one-command PDF generator.

## Install

Place this entire repository folder at either `~/.agents/skills/al-physics-paper-maker` (user-wide) or `<your-project>/.agents/skills/al-physics-paper-maker` (project-local). Keep `SKILL.md`, `references/`, `scripts/` and `assets/` together. In the Python environment used for PDF work, install dependencies from the Skill folder with `python -m pip install -r requirements.txt`.

Then ask Codex for either an open-ended selection such as “Use Paper 4 questions from chapters 17–19 for about 50 marks; make the paper and answers,” or an exact list such as “Assemble 9702_s22_qp_42 Question 4 and 9702_m23_qp_42 Question 3.” The Skill will ask for any missing paper number, duration, exam type or required input location.

## 教师使用前请自行准备题库

本仓库不附带历年试卷和评分标准。[Cambridge 官方说明](https://help.cambridgeinternational.org/hc/en-gb/articles/203544371-Can-I-reproduce-Cambridge-past-examination-papers-on-the-school-s-website-my-website)限制在网站上发布历年试卷。请使用学校或个人获准使用的 PDF，仅在本地组卷。

1. 打开安装后的 `al-physics-paper-maker` 文件夹，找到 `SKILL.md`。把解压后的 9702 试卷放进同级的 `assets/past-papers/AL/`，可按年份和考季分子目录。
2. 需要答案时一起放入对应评分标准。保留原文件名，`qp` 为试题，`ms` 为评分标准。自动选题会排除库中最新两个考试年份，请至少准备三个年份。
3. 已有题库可直接告诉助手文件夹路径，或在下方的 `list` 命令中加 `--library "题库路径"`。无需创建索引或清单。

```text
al-physics-paper-maker/
├── SKILL.md
└── assets/past-papers/AL/
    └── 2022/
        ├── 9702_s22_qp_42.pdf
        └── 9702_s22_ms_42.pdf
```

The repository excludes past papers and mark schemes because Cambridge restricts online redistribution. Place your authorized, extracted 9702 PDFs under `assets/past-papers/AL/` next to the installed Skill's other assets, or specify your existing library. The helper scans subfolders and accepts both short filenames and long names containing `Question Paper` or `Mark Scheme`. Automatic selection needs at least three exam years because it excludes the latest two. Git ignores locally added bank files.

## Supply for each exam project

- The avoidance folder of exercise books or previously used papers, or an explicit statement that there are no avoidance files. The Skill checks it afresh for every new selection.
- An output folder outside the source library. If none is chosen, the Skill uses an `Output` folder in the active exam project, not inside its installation directory.
- The applicable syllabus PDF, supplied by the user. The [official Cambridge 9702 syllabus](https://www.cambridgeinternational.org/Images/664565-2025-2027-syllabus.pdf) is the source for 2025–2027. Use an appropriate source question paper or matching full syllabus for Data/Formulae pages.

The bundled [cover template](assets/cover-template.pdf) has its school name, centre number and top-right school-mark image removed. It still contains example exam text (`FINAL`, 120 minutes, 100 marks, 16 pages and a page-two code). The agent must replace or clear those values for every produced paper. A different cover can be supplied by the user.

## Helper and checks

`scripts/candidate_index.py` is a read-only shortlist aid; it does not verify boundaries, marks, syllabus outcomes or non-repetition by itself. The list command defaults to the local folder above. Use `--library PATH` to override it.

```text
python "PATH_TO_SKILL_DIR/scripts/candidate_index.py" list --paper 42 --json
python "PATH_TO_SKILL_DIR/scripts/candidate_index.py" compare --source "PATH_TO_QP_PDF" --question 4 --avoid-dir "PATH_TO_AVOID_FOLDER" --top 10
```

From the Skill folder, run `python -m unittest discover -s tests -v` to check the helper and cover asset. The finished paper still needs the page-by-page audit in [assembly](references/assembly.md), especially Fig references embedded in artwork.

## Rights

New Skill text, documentation and code are licensed under MITNC-1.1. The bundled cover PDF is **not** licensed under MITNC-1.1; see [asset rights](ASSET_RIGHTS.md). The MITNC-1.1 license does not cover the contents of `assets/past-papers/`.
