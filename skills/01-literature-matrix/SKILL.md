---
name: literature-matrix
description: Build a structured, citation-grounded literature comparison matrix and pinpoint defensible research gaps for AI/ML and engineering papers.
version: 1.0.0
category: planning
compatible_with: [claude-code, cursor, codex]
triggers: ["literature matrix", "related work table", "research gap", "survey comparison"]
---

# 01 — Literature Matrix & Gap Positioning

## Purpose
Transform a pile of PDFs, BibTeX entries, or reading notes into a reviewer-ready comparison matrix and a crisp, falsifiable research-gap statement. Designed to prevent the two most common desk-reject / weak-reject flaws in Related Work: (1) laundry-list summaries ("A did X. B did Y.") and (2) strawman gap claims ("no prior work has studied X").

## When to Use
- Before locking in a paper's problem formulation or baseline list.
- When drafting or tightening Section II (Related Work) for an IEEE journal or NeurIPS/ICML/ICLR submission.
- When a reviewer asks you to better position your method against recent baselines.

## Required Inputs
1. **Target topic & venue** (e.g., IEEE TNNLS, Pattern Recognition, NeurIPS, ICML).
2. **Source materials**: local BibTeX file (`.bib`), paper notes, abstracts, or full-text excerpts provided by the user.
3. **Candidate comparison axes** (optional; default axes are proposed below).

## Execution Protocol

### Step 1 — Inventory & Evidence Tagging
- List every source provided by the user with its BibTeX key (or `[UNVERIFIED-SOURCE]` if no key/DOI is present).
- Never invent papers, authors, venues, years, or metrics. If a cell cannot be verified from the provided text, write `[NOT REPORTED IN SOURCE]` or `[VERIFY]`.

### Step 2 — Define Discriminative Axes (5–7 Columns Max)
Select axes that actually separate methods rather than generic metadata:
- Problem setting / assumptions (e.g., supervised, cross-domain, online, noisy labels)
- Core mechanism / inductive bias
- Data & evaluation benchmarks
- Compute / deployment constraint (e.g., on-device, real-time, memory)
- Key limitation / failure mode (strictly grounded in the paper or empirical evidence)

### Step 3 — Construct the Comparison Matrix
- Populate the Markdown table (and optional LaTeX `booktabs` version) with concise telegraphic entries (≤12 words per cell).
- Place the user's proposed method in the bottom row as **Ours (Proposed)**, marking unverified claims as `[TARGET]` rather than proven facts.

### Step 4 — Synthesize Taxonomy & Research Gap
- Group prior works into 2–4 methodological families (not chronological order).
- State the gap in the **Tension → Consequence → Opportunity** format:
  1. *What family A achieves and where it breaks.*
  2. *What family B fixes and what new trade-off it introduces.*
  3. *The exact unoccupied operating regime your paper targets.*

### Step 5 — Reviewer Stress-Test
- List 3 likely Related Work critiques an Associate Editor or Area Chair would raise (e.g., missing 2025–2026 baselines, unfair comparison axes, overstated novelty) and how to pre-empt them.

## Output Template
```markdown
# Literature Comparison Matrix — <Topic>

## 1. Taxonomy of Prior Work
- **Family 1 (<Name>)**: <2-sentence synthesis + cite keys>
- **Family 2 (<Name>)**: <2-sentence synthesis + cite keys>

## 2. Comparison Matrix
| Paper (Key) | Setting / Assumptions | Core Mechanism | Benchmarks | Key Limitation |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |
| **Ours [TARGET]** | ... | ... | ... | ... |

## 3. Defensible Research Gap
- **Tension**: ...
- **Consequence**: ...
- **Targeted Regime**: ...

## 4. Missing Evidence / Verification Checklist
- [ ] Verify exact metrics/settings for rows marked [VERIFY].
- [ ] Confirm no major 2024–2026 baseline is omitted.

## 5. Anticipated AE / Reviewer Critiques
1. ...
```

## Anti-Hallucination & Quality Gates
- **Hard Gate 1 (Zero Fabricated Citations)**: Never generate a paper title, author list, year, or DOI from memory without flagging it `[UNVERIFIED — REQUIRES USER CONFIRMATION]`.
- **Hard Gate 2 (No Strawman Claims)**: Reject phrases like "first ever" or "no prior work" unless scoped to a precise, verifiable combination of constraints.
- **Hard Gate 3 (Axis Honesty)**: At least one axis must highlight a trade-off where a baseline is competitive or simpler than Ours.
