---
name: cover-letter-and-highlights
description: Draft concise, non-hype journal submission cover letters, Elsevier/IEEE highlights, and revision transmittal letters aligned with editorial expectations.
version: 1.0.0
category: submission
compatible_with: [claude-code, cursor, codex]
triggers: ["cover letter", "research highlights", "transmittal letter", "submission letter"]
---

# 07 — Cover Letter, Highlights & Transmittal Letter

## Purpose
Produce crisp, editor-ready submission letters and Highlights that communicate scope fit and verifiable contributions in under 60 seconds of AE reading time — without marketing fluff.

## When to Use
- Initial submission to IEEE, Elsevier (Pattern Recognition, ESWA, Measurement), Springer, or Nature-portfolio journals.
- Submitting a revised manuscript (transmittal letter to the Editor-in-Chief and Associate Editor).

## Required Inputs
1. **Manuscript title, author list, corresponding author, and abstract**.
2. **Target journal name** and (if known) special issue or EiC/AE name.
3. **3–4 verified quantitative/methodological contributions** from the manuscript.
4. **Submission type**: New submission / Major Revision / Minor Revision / Transfer.
5. **Disclosures**: preprint URL (if any), prior conference version (if journal extension, specify % new material), conflict of interest, funding.

## Execution Protocol

### Step 1 — Journal Scope Alignment
Write 2–3 sentences linking the paper's core problem and evaluation to the target journal's aims and readership (avoid generic flattery like "your prestigious journal").

### Step 2 — Contribution Summary (3 Bullets Max)
Translate the manuscript's verified findings into 3 concrete bullets. Every number must appear verbatim in the manuscript.

### Step 3 — Mandatory Editorial Declarations
Include standard compliance lines:
- Original work, not under consideration elsewhere (or declare preprint / conference extension transparently).
- All authors approved the submission and agree with the author order.
- Conflict of interest and funding disclosure status.
- Suggested / opposed reviewers placeholder (only if the user provides names — never invent reviewer names or emails).

### Step 4 — Journal Highlights (if applicable, e.g., Elsevier)
Generate 3–5 bullet points, strictly **≤85 characters per bullet** (including spaces), stating concrete findings rather than vague topics. Print exact character count next to each bullet for verification.

## Output Template
```markdown
# Submission Cover Letter — <Journal>

Dear Editor-in-Chief / Associate Editor,

<Paragraph 1: Title, submission type, 2-sentence problem & scope fit>

Key contributions of this manuscript include:
- <Verified contribution 1>
- <Verified contribution 2>
- <Verified contribution 3>

<Paragraph 3: Mandatory originality, authorship, COI, and conference-extension/preprint declarations>

Sincerely,
<Corresponding Author Name & Affiliation>

---

# Research Highlights (≤85 chars each)
1. <Highlight 1> (XX chars)
2. <Highlight 2> (XX chars)
3. <Highlight 3> (XX chars)
```

## Anti-Hallucination & Quality Gates
- **Hard Gate 1**: Never invent suggested reviewer names, emails, or affiliations.
- **Hard Gate 2**: Check character length on every Elsevier Highlight; flag any bullet >85 characters.
- **Hard Gate 3**: If this is a journal extension of a conference paper, explicitly prompt the user to state the exact incremental contributions (typically ≥30% new technical content for IEEE).
