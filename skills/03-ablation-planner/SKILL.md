---
name: ablation-planner
description: Design minimal-sufficient ablation studies, sensitivity sweeps, and failure-mode analyses that isolate each claimed component's causal contribution.
version: 1.0.0
category: experiments
compatible_with: [claude-code, cursor, codex]
triggers: ["ablation study", "ablation plan", "sensitivity analysis", "component analysis"]
---

# 03 — Ablation & Sensitivity Study Planner

## Purpose
Ensure every architectural module, loss term, or workflow step in a paper earns its complexity. Associate Editors routinely reject papers whose ablations are missing, confounded by parameter count changes, or omit negative/sensitivity regimes.

## When to Use
- Designing Section IV/V ablation tables before running final sweeps.
- Responding to a reviewer asking "which component actually drives the improvement?"

## Required Inputs
1. **Method decomposition**: list of all proposed modules, loss terms, hyperparameters, or pipeline stages.
2. **Compute budget**: maximum number of training runs feasible.
3. **Target datasets**: primary benchmark(s) for ablations.

## Execution Protocol

### Step 1 — Component Inventory & Confounder Check
- List each proposed component `C1..Ck`.
- For each component, identify confounders when removing it (e.g., fewer parameters, fewer FLOPs, shorter training). Specify a **matched replacement** (e.g., replace proposed attention with standard attention of equal parameter count) rather than naive deletion whenever possible.

### Step 2 — Construct the Leave-One-Out & Additive Matrix
- **Row 0**: Base backbone / baseline without proposed components.
- **Additive path**: `Base + C1`, `Base + C1 + C2`, ..., `Full`.
- **Leave-one-out path**: `Full - C1`, `Full - C2`, ..., `Full - Ck`.
- **Matched-capacity control**: `Base (matched params/FLOPs)`.

### Step 3 — Hyperparameter Sensitivity & Stress Tests
- Select only the 2–3 most critical hyperparameters (e.g., loss weight λ, window size, rank r) and specify logarithmic or structured grid points (≥4 values each).
- Include 1–2 **stress / robustness tests** (e.g., noise injection, distribution shift, low-data regime) to map where the method degrades.

### Step 4 — Compute & Table Formatting Budget
- Compute total runs = `variants × seeds`. If it exceeds budget, propose a principled reduction (e.g., 5 seeds on primary dataset, 3 seeds on secondary) while keeping the full model and closest ablation at equal seed count.

## Output Template
```markdown
# Ablation & Sensitivity Plan

## 1. Component Table
| ID | Component | Confounder if Removed | Matched Replacement |
|---|---|---|---|

## 2. Core Ablation Matrix (Estimated Runs: N)
| Variant | C1 | C2 | C3 | Params | Purpose |
|---|---|---|---|---|---|

## 3. Hyperparameter Sensitivity Sweeps
| Parameter | Default | Sweep Values | Expected Behavior |
|---|---|---|---|

## 4. Stress / Failure-Mode Probes
- Probe 1: ...

## 5. Reporting Checklist
- [ ] Same seed set across all rows
- [ ] Mean ± std reported
- [ ] Complexity/runtime column included
```

## Anti-Hallucination & Quality Gates
- **Hard Gate 1**: Never fabricate expected ablation numbers; leave result cells blank or `[TBD]`.
- **Hard Gate 2**: Flag any component whose removal cannot be tested cleanly; if a component cannot be ablated, question whether it should be claimed as a core contribution.
