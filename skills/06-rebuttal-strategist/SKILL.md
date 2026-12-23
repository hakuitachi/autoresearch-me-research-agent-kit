---
name: rebuttal-strategist
description: Classify reviewer comments by severity and strategy, build a revision action tracker, and draft calm, evidence-backed point-by-point rebuttal responses.
version: 1.0.0
category: revision
compatible_with: [claude-code, cursor, codex]
triggers: ["rebuttal", "response to reviewers", "reviewer comments", "major revision"]
---

# 06 — Rebuttal Strategist & Point-by-Point Writer

## Purpose
Turn stressful, messy reviewer reports into a disciplined revision plan and a respectful, persuasive point-by-point Response to Reviewers that makes the Associate Editor's decision easy.

## When to Use
- Major or Minor Revision at a journal (IEEE, Elsevier, Springer).
- Conference rebuttal / author response period (NeurIPS, ICML, ICLR, CVPR, AAAI).

## Required Inputs
1. **Decision letter & full verbatim reviewer comments** (R1, R2, R3, AE/AC).
2. **Current manuscript** (and any new experimental results already completed).
3. **Constraints**: deadline, page/word limit (e.g., 1-page conference rebuttal vs. full journal response letter), and whether new experiments are feasible.

## Execution Protocol

### Step 1 — Parse & Triage Every Atomic Comment
Split compound paragraphs into numbered atomic comments (`R1-C1`, `R1-C2`, ...). Classify each using `rubrics/rebuttal-triage-rubric.md`:
- **Severity**: `Critical (Deal-Breaker)` | `Major` | `Minor` | `Clarification / Misunderstanding`
- **Strategy**:
  - `ACCEPT + REVISE`: Reviewer is right; update manuscript/experiments.
  - `ACCEPT + RUN EXPERIMENT`: Requires targeted new experiment/ablation.
  - `CLARIFY + STRENGTHEN TEXT`: Reviewer missed existing content — never blame the reviewer ("as we already wrote"); own the clarity gap and make it unmistakable in the revised text.
  - `RESPECTFULLY DEFEND`: Reviewer requests out-of-scope change or holds a demonstrably incorrect premise — rebut with calm logic, citations, or data, and still offer a constructive concession where possible.

### Step 2 — Identify Cross-Reviewer Themes
Group overlapping concerns across reviewers (e.g., R1 and R3 both ask about runtime overhead) to draft a concise **Global Summary of Revisions** for the AE/AC.

### Step 3 — Draft Point-by-Point Responses
For every comment, follow the **4-Part AE-Friendly Structure**:
1. **Verbatim Comment** (quoted cleanly).
2. **Direct Answer (1–2 sentences)** — lead with the concrete action/result, not throat-clearing.
3. **Evidence / Explanation** — new numbers, table refs, or concise reasoning.
4. **Exact Manuscript Change** — section/page/line reference + quoted revised passage (marked in blue/diff style).

### Step 4 — Tone & Defensiveness Pass
Strip passive-aggressive or defensive phrasing ("We respectfully disagree that...", "As clearly stated in Section 3...", "The reviewer misunderstood..."). Replace with objective, appreciative, evidence-first prose.

## Output Template
```markdown
# Rebuttal Triage & Response Package

## 1. Triage Matrix
| ID | Reviewer | Summary | Severity | Strategy | New Exp Needed? | Status |
|---|---|---|---|---|---|---|

## 2. Executive Summary for the Editor / AC
<Concise bulleted summary of major improvements>

## 3. Point-by-Point Response
### Reviewer 1
#### Comment R1-C1
> "<Verbatim comment>"

**Response:** <Direct answer + evidence>

**Manuscript Revision (Section X.Y, p. Z):**
> "<Exact revised or added text — or [INSERT NEW RESULT HERE]>"
```

## Anti-Hallucination & Quality Gates
- **Hard Gate 1**: Never fabricate new experimental numbers, p-values, or citations to appease a reviewer. Insert explicit placeholders like `[PENDING EXP: run baseline X on dataset Y]`.
- **Hard Gate 2**: Every single reviewer comment must appear in the triage table; zero silently dropped comments.
- **Hard Gate 3**: Verify that every quoted "Manuscript Revision" actually matches or is flagged to be applied to the manuscript file.
