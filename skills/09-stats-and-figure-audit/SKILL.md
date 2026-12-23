---
name: stats-and-figure-audit
description: Audit statistical reporting, multi-seed variance, significance tests, and publication-grade figure/table honesty and readability.
version: 1.0.0
category: manuscript-audit
compatible_with: [claude-code, cursor, codex]
triggers: ["stats audit", "figure audit", "error bars", "statistical significance", "table check"]
---

# 09 — Statistical Rigor & Figure/Table Audit

## Purpose
Catch statistical flaws (missing variance, p-hacking, cherry-picked baselines, uncalibrated claims of "significance") and visual defects (truncated y-axes, unreadable fonts, colorblind-unfriendly palettes, missing units) that trigger Major Revisions.

## When to Use
- After generating main result tables and figures, before locking the final PDF.
- When preparing `results.csv` for `scripts/results_to_latex_table.py`.

## Required Inputs
- Result CSVs, LaTeX tables, figure scripts, or figure descriptions/images.
- Manuscript text discussing the quantitative results.

## Execution Protocol

### Step 1 — Multi-Seed & Uncertainty Check
- Verify every primary metric reports **central tendency + dispersion** (mean ± std, or median + IQR for skewed distributions) and exact seed count `n`.
- Flag bolding of a "best" number when its `mean ± std` overlaps heavily with the runner-up and no significance test is reported.

### Step 2 — Statistical Test Validity
- Check whether the manuscript uses "significant(ly)" — if yes, verify:
  - Test named (e.g., paired t-test, Wilcoxon signed-rank, Friedman + Nemenyi for multi-dataset comparison).
  - Exact p-value threshold (`p < 0.05`, `p < 0.01`) and multiple-comparison correction (Bonferroni/Holm) when testing many pairs.
  - Effect size / practical magnitude (not just p-value on huge N).

### Step 3 — Table & Figure Honesty & Legibility Audit
Audit each figure and table against 8 IEEE/top-venue criteria:
1. Self-contained caption (defines acronyms, metrics, arrow direction `↑/↓`, and `n` seeds).
2. Axis labels with physical/mathematical units and readable font size (≥7–8pt at final column width).
3. Honest axis scaling (flag truncated y-axes that exaggerate tiny gains without explicit callout).
4. Colorblind-safe palette (Okabe-Ito / Viridis / distinct line styles & markers for grayscale print).
5. No overlapping legends or clipped labels.
6. Numerical parity between prose, tables, and plotted values.
7. Compute/efficiency column included alongside accuracy where relevant.
8. Vector format (PDF/EPS/SVG) for plots and diagrams; ≥300 DPI for raster images.

## Output Template
```markdown
# Statistics & Visual Audit Report

## 1. Statistical Reporting Checklist
| Check | Status (PASS/WARN/FAIL) | Evidence / Location |
|---|---|---|
| Multi-seed mean ± std | ... | ... |
| Significance test matches "significant" claims | ... | ... |
| Multiple-comparison correction | ... | ... |

## 2. Table & Figure Audit
| Item (Fig/Tab) | Self-Contained Caption? | Axis/Units/Scale | Grayscale/Colorblind | Issues & Fix |
|---|---|---|---|---|

## 3. Priority Fixes
1. ...
```

## Anti-Hallucination & Quality Gates
- **Hard Gate 1**: Never compute fake p-values or invent standard deviations; if raw per-seed numbers are missing, state `[RAW PER-SEED DATA REQUIRED]`.
- **Hard Gate 2**: Do not claim a figure looks clean if you only read code and did not inspect the rendered image; note `[VISUAL INSPECTION OF RENDERED PDF/PNG STILL REQUIRED]`.
