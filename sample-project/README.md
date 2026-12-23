# Synthetic Sample Project

This is a **fictional, synthetic** mini ML paper repository bundled with the **Reviewer-Grade AI Research Agent Kit (v1.0.1)**.

It intentionally embeds common pre-submission defects so you can verify all 6 Python scripts immediately:
- `manuscript.tex`: unanchored strong claims ("first ever", "significantly outperforms", "proves", "state-of-the-art", "always", "guarantees"), undefined `\ref{fig:arch-missing}`, unreferenced `fig:orphan-plot` missing a `\caption`, doubled word `the the`, leftover `TODO` comment, and missing citation `missingkey2026`.
- `references.bib`: duplicate key `smith2023bearing`, incomplete entry `lee2024transfer` (missing `year` & `doi`), and unused entry `unused2022baseline`.
- `results.csv`: 3-seed synthetic benchmark results for `results_to_latex_table.py`.
- `train_stub.py`: hardcoded `/home/researcher/...` path, pre-split `fit_transform()` leakage pattern, missing RNG seed control, and no `requirements.txt`.
