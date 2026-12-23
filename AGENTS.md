# Reviewer-Grade AI Research Agent Kit — AGENTS.md

This repository uses the **Reviewer-Grade AI Research Agent Kit (v1.0.1)**, structured around editorial and peer-review criteria for AI/ML and engineering manuscripts.

## Non-Negotiable Academic Integrity Rules
1. **Zero Fabricated Citations**: Never invent a paper title, author, venue, year, arXiv ID, or DOI. If a citation cannot be verified from user-supplied files or an explicit API check, mark it `[UNVERIFIED — CONFIRM SOURCE]`.
2. **Zero Fabricated Results**: Never invent experimental numbers, p-values, error bars, or ablation rows. Use `[PENDING EXP]` or `[TBD]`.
3. **Claim-to-Evidence Parity**: Never write "significantly outperforms", "state-of-the-art", "proves", or "first" unless backed by an explicit table, statistical test, or proof in the workspace.
4. **Evidence-Anchored Critique**: Every review critique or audit finding must cite a specific file, section, line, equation, table, or figure.
5. **No Outcome Guarantees**: Mock reviews identify risks and improve rigor; they never guarantee acceptance at any journal or conference.

## Available Skills (`skills/`)
Load the matching `SKILL.md` on demand when the user's task matches:
- `skills/01-literature-matrix/SKILL.md` — Literature comparison matrix & research gap positioning
- `skills/02-idea-and-experiment-design/SKILL.md` — Falsifiable hypotheses, strong baselines, leakage-free evaluation
- `skills/03-ablation-planner/SKILL.md` — Confounder-free ablation & sensitivity plans
- `skills/04-claim-evidence-audit/SKILL.md` — Claim-to-evidence ledger & overclaiming rewrites
- `skills/05-ae-mock-review/SKILL.md` — Multi-perspective R1/R2/AE mock peer review
- `skills/06-rebuttal-strategist/SKILL.md` — Reviewer comment triage & point-by-point rebuttal drafting
- `skills/07-cover-letter-and-highlights/SKILL.md` — Submission cover letters & ≤85-char highlights
- `skills/08-citation-doi-verifier/SKILL.md` — BibTeX & DOI/arXiv integrity workflow
- `skills/09-stats-and-figure-audit/SKILL.md` — Statistical rigor & figure/table honesty audit
- `skills/10-reproducibility-audit/SKILL.md` — Code determinism, environment pinning & data-leakage audit
- `skills/11-latex-preflight/SKILL.md` — LaTeX preflight, cross-refs, notation & anonymization check
- `skills/12-camera-ready-checklist/SKILL.md` — Post-acceptance camera-ready & proof verification
- `skills/13-peer-reviewer-workbench/SKILL.md` — Structured, ethical referee report drafting for human reviewers
- `skills/14-artifact-packager/SKILL.md` — Open-source code & archival artifact packaging

## Deterministic Verification Scripts (`scripts/`)
Always prefer running these zero-dependency Python 3 scripts over eyeballing:
- `python3 scripts/verify_bibtex.py --bib <file.bib> --tex <file.tex> [--online]`
- `python3 scripts/check_claim_evidence.py --file <manuscript.tex|.md>`
- `python3 scripts/check_latex_preflight.py --tex <manuscript.tex>`
- `python3 scripts/seed_env_snapshot.py --out <snapshot.json>`
- `python3 scripts/results_to_latex_table.py --csv <results.csv> --metric <col>`
- `python3 scripts/reproducibility_audit.py --repo <dir>`

## Venue Rubrics (`rubrics/`)
Reference `rubrics/ieee-journal-ae-rubric.md`, `rubrics/ml-conference-rubric.md`, `rubrics/rebuttal-triage-rubric.md`, and `rubrics/reproducibility-artifact-rubric.md` during reviews and audits.
