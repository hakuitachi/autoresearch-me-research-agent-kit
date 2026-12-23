---
name: idea-and-experiment-design
description: Convert a research idea into falsifiable hypotheses, strong baselines, leakage-free evaluation protocols, and a minimal-sufficient experiment plan.
version: 1.0.0
category: planning
compatible_with: [claude-code, cursor, codex]
triggers: ["experiment design", "research hypothesis", "baseline selection", "evaluation protocol"]
---

# 02 — Idea & Experiment Design Protocol

## Purpose
Prevent months of wasted compute and "weak evaluation" rejections by turning a raw research idea into an AE-grade experimental blueprint before writing training code or drafting the paper.

## When to Use
- Starting a new paper or major revision requiring new experiments.
- Auditing whether your planned benchmarks and baselines will satisfy IEEE journal or top ML conference reviewers.

## Required Inputs
1. **Core research question & proposed method** (1–3 paragraphs).
2. **Target venue** (journal vs. conference; domain such as CV, NLP, industrial AI, robotics, tabular, time-series).
3. **Available compute & data constraints** (GPU budget, dataset access, wall-clock limit).

## Execution Protocol

### Step 1 — Falsifiable Hypothesis Decomposition
Rewrite the idea as 2–4 concrete hypotheses (`H1`, `H2`, `H3`):
- Each hypothesis must state: *Independent variable (mechanism)* → *Expected measurable effect* → *Falsification criterion (what result would disprove it)*.

### Step 2 — Baseline Matrix (No Weak-Baseline Trap)
Specify four tiers of baselines:
1. **Classical / Simple Baseline** (sanity check; proves the problem isn't trivial).
2. **Canonical Strong Baseline** (widely cited standard in the subfield).
3. **Recent SOTA (last 18–24 months)** (prevents "outdated baselines" rejection).
4. **Matched-Compute / Matched-Parameter Control** (proves gains come from the method, not extra parameters or epochs).

### Step 3 — Leakage-Free Evaluation Protocol
Define explicitly:
- Train / validation / test split unit (subject-level, machine-level, time-ordered, or stratified; explicitly ban random splits where temporal/entity leakage exists).
- Hyperparameter tuning budget (same search budget for Ours and tuned baselines).
- Primary and secondary metrics (including failure/worst-group or latency/memory metrics).
- Multi-seed policy (minimum 3 seeds for heavy models, ≥5 seeds for light/medium models) and statistical test plan.

### Step 4 — Compute-Prioritized Execution Order
Order experiments into **Stage A (Go/No-Go Sanity Check)**, **Stage B (Main Tables)**, and **Stage C (Ablations & Stress Tests)** so dead-end ideas fail fast.

## Output Template
```markdown
# Experiment Blueprint — <Project>

## 1. Falsifiable Hypotheses
| ID | Mechanism | Measurable Effect | Falsification Criterion |
|---|---|---|---|
| H1 | ... | ... | ... |

## 2. Benchmark & Split Protocol
- Datasets: ...
- Split unit & leakage guard: ...
- Seeds & significance test: ...

## 3. Baseline Matrix
| Tier | Method | Why Included | Budget Parity Rule |
|---|---|---|---|

## 4. Staged Execution Plan
- **Stage A (Go/No-Go)**: ...
- **Stage B (Main Comparison)**: ...
- **Stage C (Ablations & Failure Analysis)**: ...

## 5. Pre-Mortem: Top 3 Ways Reviewers Could Attack This Protocol
1. ...
```

## Anti-Hallucination & Quality Gates
- **Hard Gate 1**: Never cite benchmark numbers from memory as if they were run; mark all literature numbers as `[FROM LITERATURE — VERIFY PROTOCOL PARITY]`.
- **Hard Gate 2**: Every claimed contribution in the Introduction must map to at least one hypothesis and one planned table/figure.
- **Hard Gate 3**: Explicitly flag any temporal, entity, or preprocessing leakage risk.
