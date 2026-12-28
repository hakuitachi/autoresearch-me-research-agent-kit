# Reviewer-Grade AI Research Agent Kit (v1.0.1)

![Real terminal run of the kit eval suite, BibTeX verification, LaTeX preflight, and Claude Code install on the bundled sample project](docs/images/01-real-run.png)

The image above is a rendering of an actual terminal session recorded on 2026-12-26 (Asia/Shanghai). The commands and output are copied from that run; the transcript is in [docs/images/real-run.txt](docs/images/real-run.txt). The sample manuscript is synthetic.


> Free kit by [AutoResearch](https://autoresearch.me/) · Project page and ZIP download: <https://autoresearch.me/research-agent-kit/> · Not affiliated with `karpathy/autoresearch`.

GitHub Release: [v1.0.1](https://github.com/hakuitachi/autoresearch-me-research-agent-kit/releases/tag/v1.0.1) · Source zip: [v1.0.1.zip](https://github.com/hakuitachi/autoresearch-me-research-agent-kit/archive/refs/tags/v1.0.1.zip)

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


## Install

Clone this repository, then copy the kit into your paper or code project with the bundled installer. The installer copies files; it does not download anything else.

```bash
git clone https://github.com/hakuitachi/autoresearch-me-research-agent-kit.git
cd autoresearch-me-research-agent-kit

# Preview the copy without writing files
bash install.sh --target /path/to/your-paper-repo --tool all --dry-run

# Install for Claude Code, Cursor, and Codex
bash install.sh --target /path/to/your-paper-repo --tool all

# Or install one adapter: claude, cursor, or codex
bash install.sh --target /path/to/your-paper-repo --tool claude
```

What `install.sh` writes into the target project:

- **Claude Code** (`--tool claude` or `all`): `.claude/skills/` and `CLAUDE.md`
- **Cursor** (`--tool cursor` or `all`): `.cursor/rules/*.mdc` and `research-kit/skills/`
- **Codex** (`--tool codex` or `all`): `.codex/skills/` and `AGENTS.md`
- **Shared**: `research-kit/scripts/` and `research-kit/rubrics/`

A real Claude Code install of this checkout copied all 14 skill directories into `.claude/skills/`:

```text
$ bash install.sh --target /tmp/kit-run/paper3 --tool claude
=== Reviewer-Grade AI Research Agent Kit v1.0.1 Installer ===
Tools  : claude
Mode   : INSTALL

$ find /tmp/kit-run/paper3/.claude/skills -mindepth 1 -maxdepth 1 -type d | wc -l
14
```

## Real example: offline BibTeX check

This output is from the same recorded run, against the synthetic `sample-project/` files. Online DOI lookup was not requested, so the script stayed offline.

```bash
python3 scripts/verify_bibtex.py --bib sample-project/references.bib --tex sample-project/manuscript.tex
```

```text
# BibTeX & Citation Verification Report

- **BibTeX file**: `sample-project/references.bib` (4 entries)
- **LaTeX file**: `sample-project/manuscript.tex` (3 unique cited keys)
- **Online DOI/arXiv check**: SKIPPED (offline mode — pass --online to query Crossref/arXiv)

## Summary Counts
- Missing citation keys (in .tex but not .bib): **1**
- Duplicate keys in .bib: **1**
- Unused .bib entries: **1**
- Incomplete metadata entries: **1**
- DOI/identifier warnings: **2**

## Missing Citation Keys (BLOCKER)
- `missingkey2026`

## Duplicate BibTeX Keys (BLOCKER)
- `smith2023bearing`

## Incomplete Entries
- `lee2024transfer` (@inproceedings): missing `year`

## DOI / Identifier Warnings
- `lee2024transfer`: Missing DOI/arXiv identifier
- `smith2023bearing`: Missing DOI/arXiv identifier

## Unused BibTeX Entries
- `unused2022baseline`
```

The same session also reported `Summary: 8/8 eval checks passed.` from `python3 evals/run_eval_checks.py`, and the LaTeX preflight found 5 issues, including the undefined reference `fig:arch-missing`.

## Related free tools and the $59 bundle

This repository stays free under [LICENSE.txt](LICENSE.txt). These links do not change that license.

- Free browser tools: [BibTeX checker](https://draftledger.store/tools/bibtex-checker) and [LaTeX anonymization checker](https://draftledger.store/tools/latex-anonymization-checker)
- Free VS Code / Cursor extensions on Open VSX: [CiteCheck for BibTeX](https://open-vsx.org/extension/draftledger/citecheck-bibtex) and [LaTeX Preflight](https://open-vsx.org/extension/draftledger/latex-preflight)
- Tutorials: [checking a BibTeX file for retracted papers with CiteCheck](https://gist.github.com/hakuitachi/b0bf54083db74b1cf77f1b96fb97d0e3) and [checking a LaTeX manuscript before submission with LaTeX Preflight](https://gist.github.com/hakuitachi/476784c4866b2cc89ab6870c59a4b446)
- Table conversion in the editor: [Booktabs Studio on Open VSX](https://open-vsx.org/extension/draftledger/booktabs-studio), with a [demo that turns a CSV results table into booktabs LaTeX](https://github.com/microsoft/vscode-discussions/discussions/3231). Maintained by the same publisher as this kit.
- Paid bundle, separate from this free kit: [Complete Academic Publishing Bundle](https://draftledger.store/products/complete-academic-publishing-bundle) ($59, eight academic kits)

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
