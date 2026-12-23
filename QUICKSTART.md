# Quickstart Guide (5 Minutes)

## Prerequisites
- Python 3.9+ (pure standard library — no `pip install` required for any script).
- One or more of: **Claude Code**, **Cursor**, or **OpenAI Codex**.

## Step 1 — Install Into Your Paper / Code Repository
Preview first with `--dry-run`:
```bash
bash install.sh --target /path/to/your-paper-repo --tool all --dry-run
```
Then install for your preferred tool (`claude`, `cursor`, `codex`, or `all`):
```bash
bash install.sh --target /path/to/your-paper-repo --tool all
```

What gets installed:
- **Claude Code**: `.claude/skills/` + `CLAUDE.md`
- **Cursor**: `.cursor/rules/*.mdc` + `research-kit/skills/`
- **Codex**: `.codex/skills/` + `AGENTS.md`
- **Shared**: `research-kit/scripts/` + `research-kit/rubrics/`

## Step 2 — Run Deterministic Checks Before Calling the Agent
Running the Python scripts first gives your AI agent exact, ground-truth findings instead of guesses:
```bash
python3 research-kit/scripts/verify_bibtex.py --bib references.bib --tex manuscript.tex
python3 research-kit/scripts/check_claim_evidence.py --file manuscript.tex
python3 research-kit/scripts/check_latex_preflight.py --tex manuscript.tex
python3 research-kit/scripts/reproducibility_audit.py --repo .
```

## Step 3 — Invoke a Skill in Your Agent
Example prompts to paste into Claude Code, Cursor Chat, or Codex:
- **Pre-submission audit**: *"Run skill 04-claim-evidence-audit on manuscript.tex using the output of check_claim_evidence.py."*
- **Mock AE review**: *"Run skill 05-ae-mock-review on manuscript.tex calibrated to rubrics/ieee-journal-ae-rubric.md."*
- **Rebuttal triage**: *"Run skill 06-rebuttal-strategist on reviewer_comments.txt against manuscript.tex."*
- **LaTeX table from CSV**: *"Run scripts/results_to_latex_table.py on results.csv and audit the table with skill 09-stats-and-figure-audit."*

## Step 4 — Verify the Kit Works on Your Machine
Run the built-in verification suite:
```bash
python3 evals/run_eval_checks.py
```
All 8 checks should report `PASS`.
