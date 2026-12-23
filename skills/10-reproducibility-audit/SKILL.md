---
name: reproducibility-audit
description: Audit a research codebase for deterministic seeds, environment pinning, data leakage, hardcoded paths, and one-command reproducibility before submission or artifact release.
version: 1.0.0
category: reproducibility
compatible_with: [claude-code, cursor, codex]
triggers: ["reproducibility audit", "data leakage check", "seed audit", "code audit"]
---

# 10 — Reproducibility & Data-Leakage Audit

## Purpose
Verify that an independent researcher (or a skeptical reviewer running your supplementary code) can reproduce your numbers without hitting hardcoded paths, unpinned packages, silent data leakage, or missing seeds. Pairs with `scripts/reproducibility_audit.py` and `scripts/seed_env_snapshot.py`.

## When to Use
- Before submitting code as supplementary material or posting a GitHub repo for review.
- During lab internal pre-submission sign-off.

## Required Inputs
- Local path to the research code repository.
- Optional: target venue reproducibility checklist (NeurIPS / IEEE / ACM Artifact).

## Execution Protocol

### Step 1 — Run Automated Repo Audit & Environment Snapshot
```bash
python3 scripts/reproducibility_audit.py --repo <repo_path> --format markdown
python3 scripts/seed_env_snapshot.py --out env_snapshot.json
```

### Step 2 — Deep Data-Leakage Review (Manual Code Inspection)
Inspect data loading, preprocessing, and split logic for the 5 classic silent killers:
1. **Normalization / Scaling Leakage**: fitting `StandardScaler`, PCA, or imputer on the full dataset before train/test split.
2. **Temporal / Subject / Machine Leakage**: random row-level split on time-series windows, overlapping sliding windows across train/test, or same patient/machine/bearing in both train and test.
3. **Test-Set Model Selection**: selecting checkpoints, early stopping, or hyperparameters on the test set instead of a dedicated validation split.
4. **Feature / Label Leakage**: target-derived features or future timestamps leaking into inputs.
5. **Cherry-Picked Seed**: running 20 seeds and reporting only the best seed.

### Step 3 — Determinism & Environment Pinning
- Verify RNG seeding across Python `random`, `numpy`, `torch` (CPU & CUDA), and dataloader workers.
- Check dependency pinning (`requirements.txt` / `pyproject.toml` / `environment.yml` with exact or bounded versions).
- Check for hardcoded absolute paths (`/home/...`, `/Users/...`, `C:\...`), leaked API keys, or missing dataset download instructions.

### Step 4 — Score Against Rubric
Score the repo against `rubrics/reproducibility-artifact-rubric.md` and output a prioritized fix list.

## Output Template
```markdown
# Reproducibility & Leakage Audit Report

## 1. Automated Scan Summary
- Score: XX / 100
- Critical Blockers: N | Warnings: M

## 2. Data-Leakage Inspection
| Leakage Vector | Risk Level | File:Line | Fix |
|---|---|---|---|

## 3. Determinism & Environment Checklist
- [ ] All RNG seeds configurable via CLI/config
- [ ] Dependencies pinned
- [ ] Zero hardcoded user paths or secrets
- [ ] One-command smoke test runs end-to-end

## 4. Remediation Plan
1. ...
```

## Anti-Hallucination & Quality Gates
- **Hard Gate 1**: Never claim code "runs and reproduces Table 1" unless you actually executed it and observed matching outputs.
- **Hard Gate 2**: Every reported leakage or path issue must cite an exact `file:line`.
