# Changelog

## v1.0.1 — 2026-12-20
- Compliance revision (no functional changes to scripts or evals).
- Skill `08-citation-doi-verifier`: removed overclaiming wording ("Guarantee 100% citation integrity") and the absolute "eliminate hallucinated references" description. Replaced with honest, verifiable language: systematically cross-check citations and BibTeX metadata, and flag missing, inconsistent, or unverifiable entries for human verification.
- Skill `13-peer-reviewer-workbench`: moved and strengthened the peer-review confidentiality and venue AI-policy notice to the top of the file (directly after the title). It now states that confidential manuscripts under review must not be uploaded to unauthorized third-party cloud LLM APIs without explicit venue permission, that the target venue's AI-assisted review and disclosure policy must be followed, that the skill should work from the reviewer's own notes, and that the reviewer is personally responsible for the scholarly judgment in the review.
- README disclaimer wording aligned with the same non-absolute standard; package version labels updated to v1.0.1.

## v1.0.0 — 2026-12-20
- Initial release of **Reviewer-Grade AI Research Agent Kit**.
- Added 14 structured `SKILL.md` protocols covering the full research lifecycle (planning, experiment/ablation design, claim-evidence audit, AE/AC mock review, rebuttal strategy, submission letters, BibTeX/DOI verification, stats/figure audit, reproducibility audit, LaTeX preflight, camera-ready, reviewer workbench, and artifact packaging).
- Added 6 pure-stdlib Python 3 verification scripts with CLI `--help` and offline-first execution.
- Added 4 venue and workflow rubrics (IEEE Journal AE, ML Conference AC, Rebuttal Triage, Reproducibility Artifact).
- Added 8 evaluation cases with automated `evals/run_eval_checks.py` runner and synthetic `sample-project/`.
- Added drop-in adapters for Claude Code (`CLAUDE.md`), Cursor (`.cursor/rules/*.mdc`), OpenAI Codex (`AGENTS.md`), and `install.sh`.

## Free edition — 2026-12-20
- Free distribution build of v1.0.1 published by AutoResearch (https://autoresearch.me).
- Replaced the paid individual license with `LICENSE.txt` (free license). Content of skills, scripts, rubrics, and evals is identical to v1.0.1.
