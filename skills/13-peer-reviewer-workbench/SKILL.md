---
name: peer-reviewer-workbench
description: Assist human peer reviewers in writing fair, structured, evidence-backed, and constructive reviews for IEEE journals and ML conferences while strictly preserving confidentiality.
version: 1.0.1
category: peer-review
compatible_with: [claude-code, cursor, codex]
triggers: ["write peer review", "reviewer workbench", "review this manuscript", "referee report"]
---

# 13 — Peer Reviewer Workbench (For Human Reviewers)

> [!WARNING]
> **CONFIDENTIALITY & VENUE AI-POLICY NOTICE — READ BEFORE USE**
>
> - **Do NOT upload confidential manuscripts under review to unauthorized third-party cloud LLM APIs** (including pasting excerpts or figures) unless the journal/conference has explicitly permitted it. Many venues (e.g., IEEE, Elsevier, NeurIPS, ICML) prohibit or restrict this.
> - **You MUST comply with the target journal's or conference's policy on AI-assisted peer review and its disclosure requirements.** If the policy is unclear, ask the editor or program chair before using any AI tool.
> - **Default to your own reading notes.** Use this skill to organize the reviewer's own notes and technical assessment, not to have an AI read or judge the manuscript.
> - **The reviewer is personally responsible for the scholarly judgment in the review.** This skill only helps structure wording; it does not make, and must not be presented as making, the review decision.

## Purpose
Help busy professors, postdocs, and senior PhD students organize their own technical judgment into a thorough, respectful, actionable referee report that editors value — while enforcing strict reviewer ethics and confidentiality.

## When to Use
- When you have been invited to review a manuscript and want to structure your notes, verify internal consistency, and ensure constructive tone.

## Required Inputs
1. **Reviewer's own reading notes & technical assessment** (and manuscript text only if venue policy permits).
2. **Venue rubric** (`rubrics/ieee-journal-ae-rubric.md` or `rubrics/ml-conference-rubric.md`).
3. **Preliminary recommendation** (e.g., Major Revision, Minor Revision, Reject, Accept).

## Execution Protocol

### Step 1 — Separate Verdict from Tone
- Summarize the paper's core claim and contribution in 3–4 neutral sentences (proving to the authors and AE that you read the paper carefully).

### Step 2 — Classify Issues Clearly
Group technical feedback into:
- **Major Concerns** (issues that affect validity, novelty, fairness of comparison, or reproducibility — each paired with a *concrete path to resolve*).
- **Minor Comments & Presentation** (typos, notation clarity, figure readability).
- **Questions for Authors** (specific, answerable questions for rebuttal).

### Step 3 — Constructive & Fair Tone Audit
- Remove condescending, sarcastic, or vague language ("this paper is incremental and poorly written").
- Ensure every major critique points to an exact section, equation, table, or missing control.
- Verify no coercive self-citation requests are included.

### Step 4 — Confidential Comments to the Associate Editor
Draft a brief 3–5 sentence summary for the AE highlighting the decisive factor behind the recommendation and your confidence level.

## Output Template
```markdown
# Referee Report — <Venue>

## Summary
<3-4 neutral sentences>

## Strengths
- ...

## Major Concerns (Actionable)
1. **[<Topic>, Sec. X / Table Y]**: <Specific issue> -> *Suggested resolution*: <Concrete fix or experiment>

## Minor Comments
- ...

## Questions for Authors
1. ...

## Confidential Comments to the Associate Editor
- **Recommendation**: <...> | **Confidence**: <Low/Medium/High>
- **Decisive rationale**: <2-3 sentences>
```

## Anti-Hallucination & Quality Gates
- **Hard Gate 1**: Never fabricate citations that the reviewer "demands" the authors add.
- **Hard Gate 2**: Clearly remind the user to verify compliance with the venue's confidentiality and generative-AI reviewing policy.
