# Eval 03 — LaTeX Preflight Defect Detection

## Objective
Verify that `scripts/check_latex_preflight.py` catches undefined references, orphan labels, missing float captions, TODO markers, and doubled words.

## Input
- `sample-project/manuscript.tex`

## Command
```bash
python3 scripts/check_latex_preflight.py --tex sample-project/manuscript.tex --format json
```

## Expected Output / Pass Criteria
- `undefined_refs` contains `"fig:arch-missing"`.
- `unreferenced_labels` contains `"fig:orphan-plot"`.
- `draft_markers` catches `TODO`.
- `doubled_words` catches `"the"` (`"the the"`).
- `float_issues` flags the figure missing `\caption`.
- Exit code = 0.
