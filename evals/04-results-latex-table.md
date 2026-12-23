# Eval 04 — Multi-Seed CSV to Publication-Grade Booktabs Table

## Objective
Verify that `scripts/results_to_latex_table.py` computes multi-seed mean ± std, bolds the best method, and underlines the second-best method per dataset.

## Input
- `sample-project/results.csv` (metric: `accuracy`)

## Command
```bash
python3 scripts/results_to_latex_table.py --csv sample-project/results.csv --metric accuracy
```

## Expected Output / Pass Criteria
- Output contains `\toprule`, `\midrule`, `\bottomrule`.
- `LiteDiagNet (Ours)` cells are wrapped in `\mathbf{...}` (best on Bearing-A and Bearing-B).
- `PatchTST-Fault` cells are wrapped in `\underline{...}` (runner-up on Bearing-A and Bearing-B).
- Exit code = 0.
