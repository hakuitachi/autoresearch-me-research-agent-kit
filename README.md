# Reviewer-Grade AI Research Agent Kit (v1.0.1)

> Free kit by [AutoResearch](https://autoresearch.me/) · Project page and ZIP download: <https://autoresearch.me/research-agent-kit/> · Not affiliated with `karpathy/autoresearch`.

**Guides that go with this kit:**
- [Pre-submission checklist for ML and engineering papers](https://autoresearch.me/research-agent-kit/pre-submission-checklist-ml-engineering-papers/)
- [Verify BibTeX entries and DOIs before submission](https://autoresearch.me/research-agent-kit/verify-bibtex-doi-references-before-submission/)
- [Point-by-point rebuttal to reviewer comments](https://autoresearch.me/research-agent-kit/point-by-point-rebuttal-reviewer-comments/)

License: free for personal and research-group use, not for resale. See [LICENSE.txt](LICENSE.txt). This is the same content as the v1.0.1 ZIP on the project page.


**Turn Claude Code, Cursor, and OpenAI Codex into a disciplined pre-submission reviewer, rebuttal strategist, and reproducibility auditor.**

Structured around the editorial and peer-review criteria commonly applied to IEEE journal and top AI/ML conference submissions, this kit replaces vague "review my paper" prompts with **14 structured agent skills**, **4 venue-calibrated rubrics**, **6 zero-dependency Python 3 verification scripts**, **8 reproducible eval cases**, and a **working sample manuscript project** so you can verify everything in under 5 minutes.

## What's Inside
| Folder / File | Contents |
|---|---|
| `skills/` | 14 modular `SKILL.md` protocols covering literature matrix, experiment & ablation design, claim-evidence audit, AE/AC mock review, rebuttal strategy, cover letters, BibTeX/DOI verification, stats/figure audit, reproducibility audit, LaTeX preflight, camera-ready checklist, peer reviewer workbench, and artifact packaging |
| `scripts/` | 6 pure Python 3 standard-library CLI tools (`verify_bibtex.py`, `check_claim_evidence.py`, `check_latex_preflight.py`, `seed_env_snapshot.py`, `results_to_latex_table.py`, `reproducibility_audit.py`) |
| `rubrics/` | 4 editorial scoring rubrics (IEEE Journal AE, ML Conference AC, Rebuttal Triage, Reproducibility Artifact) |
| `evals/` | 8 test cases with expected outputs + automated `run_eval_checks.py` verifier |
| `sample-project/` | Complete synthetic ML paper (`manuscript.tex`, `references.bib`, `results.csv`, `train_stub.py`) with intentional defects so you can test every script immediately |
| `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/`, `install.sh` | Drop-in adapters for Claude Code, Cursor (`.mdc` rules), and OpenAI Codex |

## Quick Verification (2 Minutes)
```bash
# 1. Preview installation without modifying anything
bash install.sh --target /tmp/my-paper --dry-run

# 2. Run the automated eval suite against sample-project/
python3 evals/run_eval_checks.py

# 3. Try individual scripts on sample-project/
python3 scripts/verify_bibtex.py --bib sample-project/references.bib --tex sample-project/manuscript.tex
python3 scripts/check_claim_evidence.py --file sample-project/manuscript.tex
python3 scripts/check_latex_preflight.py --tex sample-project/manuscript.tex
python3 scripts/results_to_latex_table.py --csv sample-project/results.csv --metric accuracy
python3 scripts/reproducibility_audit.py --repo sample-project
```

See `QUICKSTART.md` for full setup instructions for Claude Code, Cursor, and Codex.

## Important Disclaimer
This kit is a structured engineering and editorial workflow tool. It **does not guarantee paper acceptance** at any journal or conference, **does not replace human academic judgment**, and applies anti-hallucination rules that prohibit inventing citations or experimental data. Always verify compliance with your target venue's generative-AI and peer-review confidentiality policies.
