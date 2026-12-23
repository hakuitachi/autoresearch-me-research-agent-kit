# Eval 05 — Reproducibility & Data-Leakage Audit

## Objective
Verify that `scripts/reproducibility_audit.py` detects pre-split preprocessing leakage, hardcoded user paths, missing RNG seed control, and missing dependency manifests.

## Input
- `sample-project/`

## Command
```bash
python3 scripts/reproducibility_audit.py --repo sample-project --format json
```

## Expected Output / Pass Criteria
- `leakage_warnings` is non-empty (flags `train_stub.py` `fit_transform` before `train_test_split`).
- `hardcoded_paths` flags `/home/researcher/private_datasets/bearing_v2`.
- `checks.seed_control_detected` is `false`.
- `checks.has_dependency_manifest` is `false`.
- `score < 50`.
