---
name: citation-doi-verifier
description: Audit BibTeX files and manuscript citations for missing keys, unused entries, incomplete metadata, and optional DOI/arXiv lookups to flag references that may be fabricated, incomplete, or outdated.
version: 1.0.1
category: integrity
compatible_with: [claude-code, cursor, codex]
triggers: ["verify citations", "check bibtex", "DOI verification", "hallucinated references"]
---

# 08 — Citation, BibTeX & DOI Verification Workflow

## Purpose
Systematically cross-check citations and BibTeX metadata before submission, and flag missing, inconsistent, or unverifiable entries for human verification. No automated check can certify that every reference is correct; final verification against the primary source remains the author's responsibility. Nothing destroys credibility with an Associate Editor faster than a fabricated DOI, mismatched author/year, or an arXiv preprint cited when the peer-reviewed journal/conference version already exists. Pairs with `scripts/verify_bibtex.py`.

## When to Use
- Before every journal or conference submission.
- After any AI-assisted drafting or literature synthesis step.

## Required Inputs
- Path to `.bib` file and `.tex` (or `.md`) manuscript.
- Network availability (optional: `--online` queries Crossref / arXiv APIs; offline mode still audits syntax, duplicates, missing fields, and citation-key cross-checks).

## Execution Protocol

### Step 1 — Run Deterministic BibTeX Audit
Execute:
```bash
python3 scripts/verify_bibtex.py --bib references.bib --tex manuscript.tex
# Optional online DOI/arXiv check:
python3 scripts/verify_bibtex.py --bib references.bib --tex manuscript.tex --online
```

### Step 2 — Resolve Structural Defects
1. **Missing keys** (`\cite{...}` not in `.bib`): locate the real source or remove the citation.
2. **Duplicate keys / duplicate titles**: merge and update `\cite{}` references consistently.
3. **Incomplete metadata**: every `@article` needs `author`, `title`, `journal`, `year`, and ideally `volume/pages` + `doi`; every `@inproceedings` needs `author`, `title`, `booktitle`, `year`.
4. **Unused entries**: clean out dead entries before submission to avoid leaking unrelated drafts.

### Step 3 — Claim-to-Source Fidelity Check
For the top 10 most load-bearing citations (e.g., SOTA baselines, theoretical theorems, benchmark definitions):
- Verify that the cited paper actually says what the manuscript claims it says.
- Flag any arXiv preprint that has since been published at a peer-reviewed venue and recommend upgrading the entry.

### Step 4 — Format Consistency Pass
- Protect acronyms and proper nouns in BibTeX titles with braces (e.g., `{IEEE}`, `{ResNet}`, `{Li}-ion`).
- Standardize venue abbreviations (IEEE abbreviated vs. full names per target journal style).

## Output Template
```markdown
# Citation & BibTeX Integrity Report

## 1. Automated Script Summary
- Total .bib entries: N | Cited in .tex: M
- Missing keys: X | Unused keys: Y | Duplicate keys: Z | Incomplete entries: W
- Online DOI/arXiv check: <RAN / SKIPPED (offline)>

## 2. Critical Fixes Required Before Submission
| Key | Issue | Recommended Action |
|---|---|---|

## 3. Preprint-to-Published Upgrade Candidates
- `<key>`: Currently arXiv -> check if published version exists.

## 4. Citation-Claim Spot Check
- [ ] Top load-bearing citations verified against primary text.
```

## Anti-Hallucination & Quality Gates
- **Hard Gate 1**: Never guess or complete a DOI from memory. Only record DOIs returned by Crossref/publisher metadata or provided directly by the user.
- **Hard Gate 2**: If `--online` cannot run, explicitly report `DOI EXISTENCE NOT VERIFIED ONLINE` in the output.
