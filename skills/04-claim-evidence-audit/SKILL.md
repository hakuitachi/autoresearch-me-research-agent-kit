---
name: claim-evidence-audit
description: Audit every claim in the Abstract, Introduction, and Conclusion against concrete tables, figures, proofs, or citations to eliminate overclaiming before submission.
version: 1.0.0
category: manuscript-audit
compatible_with: [claude-code, cursor, codex]
triggers: ["claim evidence audit", "overclaiming check", "audit manuscript claims", "claim ledger"]
---

# 04 — Claim-to-Evidence Audit

## Purpose
Eliminate the #1 trigger of harsh reviewer pushback: claims in the Title, Abstract, Introduction, or Conclusion that outrun the actual experimental or theoretical evidence. Pairs directly with `scripts/check_claim_evidence.py`.

## When to Use
- Before submitting any manuscript or major revision.
- After editing the Abstract/Introduction to make sure scope did not silently expand.

## Required Inputs
- Manuscript file(s) (`.tex` or `.md`), or pasted Abstract, Introduction, Experiments, and Conclusion sections.
- Optional: output of `python3 scripts/check_claim_evidence.py <manuscript>`.

## Execution Protocol

### Step 1 — Run Automated Scan (if local files available)
Run `python3 scripts/check_claim_evidence.py <file>` to flag high-risk claim phrases ("state-of-the-art", "significantly outperforms", "proves", "guarantees", "real-time", "first", "universal").

### Step 2 — Extract Atomic Claims
Extract every non-trivial claim from:
1. Title & Abstract
2. Introduction (especially the bulleted Contributions list)
3. Method (efficiency/complexity/theoretical guarantees)
4. Conclusion & Future Work

### Step 3 — Map Each Claim to Concrete Evidence
Assign each claim one of four verdicts:
- **SUPPORTED**: Directly backed by a specific table/figure/theorem/citation with matching scope and statistical support.
- **PARTIALLY SUPPORTED**: Evidence exists, but scope is narrower than stated (e.g., tested on 2 datasets, claimed "generalizes across industrial systems"; or single-seed difference claimed as "significant").
- **UNSUPPORTED**: No table, figure, proof, or citation backs it.
- **CONTRADICTED / MISALIGNED**: Text numbers disagree with table/figure values or captions.

### Step 4 — Provide Surgical Rewrites
For every **PARTIALLY SUPPORTED** or **UNSUPPORTED** claim, provide:
- Exact original sentence (with line/section reference).
- Why an AE/reviewer will flag it.
- Two concrete options: **(A) Calibrated rewrite** (narrowing language to match evidence) or **(B) Evidence needed** (exact experiment/test required to keep the strong claim).

## Output Template
```markdown
# Claim-to-Evidence Audit Report

## Summary
- Total claims audited: N
- SUPPORTED: X | PARTIALLY SUPPORTED: Y | UNSUPPORTED: Z | CONTRADICTED: W

## Claim Ledger
| # | Location | Claim (Excerpt) | Evidence Ref | Verdict | Action |
|---|---|---|---|---|---|

## Priority Fixes (Unsupported & Contradicted First)
### Fix 1 — <Location>
- **Original**: "..."
- **Reviewer Risk**: ...
- **Option A (Calibrated Rewrite)**: "..."
- **Option B (Additional Evidence)**: ...
```

## Anti-Hallucination & Quality Gates
- **Hard Gate 1**: Never mark a claim SUPPORTED unless you directly read the supporting table/figure/theorem in the provided text.
- **Hard Gate 2**: Flag any use of the word "significant" / "significantly" when no statistical test (p-value, confidence interval, or multi-seed test) is reported.
- **Hard Gate 3**: Check numerical consistency between Abstract, main text, and Tables.
