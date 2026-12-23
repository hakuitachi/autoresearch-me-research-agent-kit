---
name: latex-preflight
description: Run a comprehensive pre-submission LaTeX preflight covering undefined references, unreferenced figures/tables, notation consistency, template compliance, and leftover draft markers.
version: 1.0.0
category: submission
compatible_with: [claude-code, cursor, codex]
triggers: ["latex preflight", "check tex", "notation consistency", "submission check"]
---

# 11 — LaTeX Preflight & Notation Consistency Check

## Purpose
Eliminate embarrassing mechanical errors (broken `??` refs, orphan figures, inconsistent math symbols, `TODO` comments, anonymized-review leaks) before uploading the PDF to Editorial Manager, ScholarOne, or OpenReview. Pairs with `scripts/check_latex_preflight.py`.

## When to Use
- 24–48 hours before submission or revision upload.
- After merging edits from multiple co-authors.

## Required Inputs
- Main `.tex` file (and included section `.tex` files).
- Submission mode: `double-blind` or `single-blind`.

## Execution Protocol

### Step 1 — Run Deterministic Preflight Script
```bash
python3 scripts/check_latex_preflight.py --tex manuscript.tex
```

### Step 2 — Mathematical Notation Audit
Build a mini symbol table from Method/Problem Formulation:
- Verify every symbol is defined before or immediately after first use.
- Check scalar vs. vector vs. matrix typography consistency (e.g., `x` vs. `\mathbf{x}` vs. `\mathbf{X}`).
- Flag overloaded symbols (same letter used for two different quantities, e.g., `N` for both sample count and number of layers).

### Step 3 — Double-Blind Anonymization Check (if double-blind)
Scan for:
- Author names, affiliations, grant numbers, acknowledgments.
- GitHub URLs containing personal/lab usernames.
- Self-citations phrased as "In our previous work [12]" instead of third-person "In [12]".
- PDF metadata / `\hypersetup{pdfauthor=...}`.

### Step 4 — Venue Formatting Check
- Page limit (including or excluding references/appendices per venue rules).
- IEEE / Elsevier / NeurIPS class options, caption placement (tables top, figures bottom for IEEE), and overfull hbox warnings.

## Output Template
```markdown
# LaTeX Preflight Report

## 1. Script Findings
- Undefined refs: X | Unreferenced labels: Y | Draft markers (TODO/FIXME): Z | Doubled words: W

## 2. Notation Consistency Table
| Symbol | Meaning | First Defined | Inconsistencies Found |
|---|---|---|---|

## 3. Anonymization & Venue Compliance
- Mode: <Double-Blind / Single-Blind>
- Leaks found: ...
- Formatting flags: ...

## 4. Go / No-Go Verdict
- **Status**: READY / FIX BLOCKERS FIRST
```

## Anti-Hallucination & Quality Gates
- **Hard Gate 1**: Never claim the PDF compiles cleanly without running a LaTeX compiler; if no compiler was run, state `[STATIC TEX CHECK ONLY — COMPILE PDF LOCALLY]`.
