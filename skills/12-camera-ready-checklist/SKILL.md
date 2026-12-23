---
name: camera-ready-checklist
description: Execute a systematic camera-ready verification for accepted journal and conference papers covering deanonymization, funding, ethics/COI, high-res figures, and archival artifacts.
version: 1.0.0
category: submission
compatible_with: [claude-code, cursor, codex]
triggers: ["camera ready", "final manuscript", "accepted paper checklist", "proof check"]
---

# 12 — Camera-Ready & Publication Proof Checklist

## Purpose
Ensure an accepted manuscript transitions cleanly to final publication without missing grant numbers, broken ORCIDs, low-res figures, copyright mismatches, or unaddressed reviewer minor points.

## When to Use
- Immediately after receiving an Accept / Conditional Accept decision.
- When reviewing publisher galley proofs (IEEE Author Gateway, Elsevier Proof Central, OpenReview camera-ready).

## Required Inputs
- Accepted manuscript source (`.tex`, `.bib`, figures) and final reviewer/AE comments.
- Author metadata (exact names, affiliations, ORCIDs, funding grant numbers, COI statement).

## Execution Protocol

### Step 1 — Final Reviewer Minor-Point Reconciliation
- Confirm every remaining minor typo, citation addition, or clarification requested in the acceptance letter is applied.

### Step 2 — Deanonymization & Author Metadata Audit
- Restore author names, affiliations, corresponding-author email, ORCID iDs, and author biographies/photos (for IEEE Transactions).
- Restore public GitHub / Hugging Face / Zenodo artifact URLs and verify they are live and match the paper version.
- Verify exact funding grant numbers and agency phrasing.

### Step 3 — Mandatory Policy Statements
Verify presence and accuracy of:
- Conflict of Interest / Competing Interests statement.
- Data & Code Availability statement.
- Ethics / Human-subjects / Dual-use / AI-tool disclosure (per publisher policy, e.g., IEEE / Elsevier AI disclosure rules).
- CRediT Author Contributions statement (for Elsevier journals).

### Step 4 — Production Asset & Proof Verification
- All figures vector (PDF/EPS) or ≥300 DPI TIFF/PNG; fonts embedded.
- BibTeX entries upgraded from arXiv preprints to published DOIs where available.
- Copyright / Open Access license form noted for human completion.

## Output Template
```markdown
# Camera-Ready Verification Report — <Paper Title>

## 1. Metadata & Deanonymization
- [ ] Author names, order, affiliations, ORCIDs verified
- [ ] Grant numbers & Acknowledgments restored
- [ ] Code/data URLs restored and version-tagged

## 2. Compliance Statements
- [ ] Conflict of Interest
- [ ] Data/Code Availability
- [ ] Ethics / AI Disclosure / CRediT (if required by venue)

## 3. Production & Proof Checks
- [ ] All minor acceptance-letter edits applied
- [ ] Figures vector or >=300 DPI
- [ ] References upgraded & DOI-checked
- [ ] Page budget / overlength fee policy verified

## 4. Remaining Human Actions
1. ...
```

## Anti-Hallucination & Quality Gates
- **Hard Gate 1**: Never invent grant numbers, ORCIDs, or co-author emails; mark missing items as `[AUTHOR TO PROVIDE]`.
