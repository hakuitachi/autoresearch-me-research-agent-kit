---
name: ae-mock-review
description: Run a rigorous multi-perspective mock peer review (R1 Methodologist, R2 Empirical/Domain Reviewer, and Associate Editor / Area Chair meta-review) using venue-specific rubrics.
version: 1.0.0
category: peer-review
compatible_with: [claude-code, cursor, codex]
triggers: ["mock review", "AE review", "simulate peer review", "pre-submission review"]
---

# 05 — AE / AC Multi-Perspective Mock Review

## Purpose
Simulate a realistic, non-sycophantic peer review before submitting to an IEEE journal (e.g., TNNLS, Pattern Recognition, ESWA, Measurement, TAI) or top ML conference (NeurIPS, ICML, ICLR). Surfaces fatal flaws while you can still fix them.

## When to Use
- 1–2 weeks before submission (time to run 1–2 targeted experiments or rewrite framing).
- Before submitting a Major Revision to verify that original criticisms are genuinely resolved.

## Required Inputs
1. **Manuscript** (`.tex`, `.md`, or extracted text) + optional supplementary material.
2. **Target venue** (loads `rubrics/ieee-journal-ae-rubric.md` or `rubrics/ml-conference-rubric.md`).
3. **Optional**: Author's known weak spots they want stress-tested.

## Execution Protocol

### Step 1 — Load Venue Rubric
Read the matching rubric from `rubrics/`. Calibrate expectations to that venue (e.g., IEEE journals weight mathematical rigor, engineering applicability, and thorough experimental comparisons; ML conferences weight novelty, conceptual clarity, and reproducible benchmarks).

### Step 2 — Independent Reviewer Passes (Distinct Personas)
Generate two genuinely independent reviews without softening criticism:
- **Reviewer 1 (Theory & Methodology Specialist)**: Audits problem formulation, assumptions, notation consistency, novelty vs. prior work, complexity, and proofs/derivations.
- **Reviewer 2 (Empirical & Experimentalist Specialist)**: Audits datasets, baselines, data leakage, ablations, error bars, statistical validity, visual clarity, and reproducibility.

Every weakness **must** cite a specific section, equation, table, or figure from the manuscript. Generic critiques ("experiments could be stronger") are forbidden.

### Step 3 — Associate Editor / Area Chair Meta-Review
Synthesize R1 and R2 into an editorial decision simulation:
- **Simulated Decision**: Desk-Reject Risk / Reject / Major Revision / Minor Revision / Accept-Ready.
- **Decisive Factors**: Top 3 issues that actually determine the outcome (separating deal-breakers from cosmetic edits).
- **7-Day Pre-Submission Action Plan**: Ranked by impact-to-effort ratio.

## Output Template
```markdown
# Mock Peer Review Report — <Venue>

## Reviewer 1 (Methodology & Novelty)
- **Summary** (3–4 sentences)
- **Strengths** (2–4 concrete points)
- **Major Weaknesses** (numbered, with section/table/eq refs)
- **Minor Issues & Questions**
- **Score / Recommendation**

## Reviewer 2 (Experiments & Reproducibility)
- **Summary**
- **Strengths**
- **Major Weaknesses** (numbered, with section/table/eq refs)
- **Minor Issues & Questions**
- **Score / Recommendation**

## Associate Editor / Area Chair Meta-Review
- **Simulated Decision**: <...>
- **Top 3 Deal-Breakers**:
  1. ...
- **Prioritized Pre-Submission Revision Plan**:
  | Priority | Issue | Concrete Fix | Effort (S/M/L) |
  |---|---|---|---|
```

## Anti-Hallucination & Quality Gates
- **Hard Gate 1 (No Sycophancy)**: Do not praise unsupported claims. If the paper has a fatal leakage or missing-baseline flaw, call it out clearly.
- **Hard Gate 2 (Evidence-Anchored Critiques)**: Every weakness must quote or reference an exact section/table/line in the provided manuscript. If a section is missing from the input, state `[NOT PROVIDED IN INPUT]` instead of guessing.
- **Hard Gate 3 (No Outcome Guarantees)**: Clearly note that mock review surfaces risks and never guarantees acceptance at any venue.
