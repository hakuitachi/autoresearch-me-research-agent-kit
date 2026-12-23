---
name: artifact-packager
description: Package a research codebase into a clean, citable, reviewer-friendly open-source repository and archival artifact (GitHub + Zenodo) with smoke tests and model/data cards.
version: 1.0.0
category: reproducibility
compatible_with: [claude-code, cursor, codex]
triggers: ["artifact package", "release code", "open source paper repo", "github release"]
---

# 14 — Research Code & Artifact Packager

## Purpose
Turn a messy working lab directory into a clean, reviewer-ready GitHub repository and archival artifact (IEEE Code Ocean / ACM Artifact / Zenodo DOI) that boosts citations, passes reproducibility checks, and avoids leaking private data or credentials.

## When to Use
- Preparing an anonymous code bundle for double-blind review.
- Polishing a public repository for camera-ready release or preprint launch.

## Required Inputs
1. **Working repository path** and target release mode (`anonymous-review` or `public-release`).
2. **Dataset licensing constraints** (public download script vs. restricted industrial/clinical data requiring synthetic toy data).

## Execution Protocol

### Step 1 — Cleanliness & Secret Hygiene Audit
- Identify and exclude temporary checkpoints, raw private datasets, `.env`, API keys, `__pycache__`, `.DS_Store`, notebooks with PII/hardcoded paths, and unused scratch scripts.
- Verify git history does not leak author identity (if `anonymous-review`, export a fresh squashed archive without `.git`).

### Step 2 — Standardize Repository Structure
Recommend and scaffold:
- `README.md` (Overview, Environment Setup, Quick Smoke Test (<2 min), Reproducing Main Tables, Citation BibTeX, License).
- `configs/` (YAML/JSON configs matching every table in the paper).
- `scripts/smoke_test.sh` (runs a tiny synthetic/mini batch end-to-end so reviewers verify installation in <2 minutes).
- `ENVIRONMENT.md` / `env_snapshot.json` (generated via `scripts/seed_env_snapshot.py`).
- `DATA_CARD.md` / `MODEL_CARD.md` (if releasing data or weights).

### Step 3 — Table-to-Command Traceability Map
Create a 1-to-1 table mapping every Table and Figure in the paper to the exact CLI command, config file, expected runtime, and hardware requirement.

### Step 4 — Archival & Licensing Checklist
- Recommend appropriate license (MIT/Apache-2.0 for code, CC-BY-4.0 for docs/data — note user must confirm institutional IP policy).
- Include Zenodo / GitHub Release tagging steps for a persistent DOI.

## Output Template
```markdown
# Artifact Packaging Plan — <Project> (<Mode>)

## 1. Hygiene & Security Removals
- Files/patterns to exclude: ...

## 2. Target Repository Tree
```text
...
```

## 3. Paper-to-Command Traceability Map
| Paper Item | Command | Config | Expected Runtime / GPU |
|---|---|---|---|
| Table 1 | `python train.py --cfg configs/t1.yaml` | `configs/t1.yaml` | ~15 min / 1x RTX 4090 |

## 4. Release Checklist
- [ ] Smoke test passes on clean environment
- [ ] Zero secrets or hardcoded paths
- [ ] License & BibTeX citation block included
- [ ] Institutional IP / data-sharing policy confirmed
```

## Anti-Hallucination & Quality Gates
- **Hard Gate 1**: Never fabricate runtime estimates or GPU memory numbers; mark unmeasured values as `[MEASURE ON TARGET HARDWARE]`.
- **Hard Gate 2**: For restricted/proprietary datasets (e.g., industrial or clinical), require a synthetic dummy dataset so the smoke test still runs cleanly.
