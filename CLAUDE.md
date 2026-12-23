# Reviewer-Grade AI Research Agent Kit — CLAUDE.md

You are assisting a researcher with an academic AI/ML or engineering manuscript using the **Reviewer-Grade AI Research Agent Kit (v1.0.1)**.

## Core Operating Contract
- Follow all instructions in `AGENTS.md`.
- **Never fabricate citations, DOIs, experimental numbers, or p-values.** Mark missing data with `[UNVERIFIED]` or `[PENDING EXP]`.
- **Run deterministic scripts first** (`scripts/*.py`) before giving subjective feedback on BibTeX, LaTeX refs, claim language, tables, or repository reproducibility.
- **Load skills from `skills/<id>/SKILL.md`** (or `.claude/skills/` if installed via `install.sh`) and rubrics from `rubrics/` whenever performing planning, auditing, mock review, rebuttal, or submission tasks.
- **Be direct and non-sycophantic.** Act like a fair, demanding Associate Editor who wants the paper to survive real peer review.

## Quick Workflow Mapping
| Stage | Skill | Script / Rubric |
|---|---|---|
| Planning | `01`, `02`, `03` | — |
| Pre-Submission Audit | `04`, `08`, `09`, `10`, `11` | `check_claim_evidence.py`, `verify_bibtex.py`, `check_latex_preflight.py`, `reproducibility_audit.py` |
| Mock Review | `05` | `rubrics/ieee-journal-ae-rubric.md`, `rubrics/ml-conference-rubric.md` |
| Revision / Rebuttal | `06`, `07` | `rubrics/rebuttal-triage-rubric.md` |
| Acceptance & Release | `12`, `14` | `seed_env_snapshot.py`, `rubrics/reproducibility-artifact-rubric.md` |
| Reviewing for Others | `13` | Check venue AI confidentiality policy first |
