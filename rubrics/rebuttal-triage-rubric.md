# Reviewer Comment Triage & Rebuttal Quality Rubric

## 1. Severity Classification
| Severity | Definition | Typical Examples | Required Action |
|---|---|---|---|
| **Critical (Deal-Breaker)** | Threatens validity, novelty, or fairness; AE will reject if unresolved | Missing SOTA baseline, suspected data leakage, flawed proof, core claim unsupported | Must resolve with new experiment, proof fix, or major framing adjustment |
| **Major** | Substantive gap that lowers score by 1–2 points | Missing ablation, no runtime/memory analysis, unclear hyperparameter sensitivity | Resolve with targeted experiment/analysis + visible manuscript addition |
| **Minor** | Presentation, notation, or localized clarity issue | Typo, figure font size, missing citation, symbol definition | Fix 100% cleanly and quote exact revised line |
| **Clarification** | Reviewer missed something already in paper | Asking for detail already in Section 3.2 | Never blame reviewer; clarify politely AND make the manuscript text harder to miss |

## 2. Response Strategy Selection
- **ACCEPT + RUN EXPERIMENT**: Default for Critical/Major empirical gaps when compute & deadline allow.
- **ACCEPT + REVISE**: Default for writing, notation, limitation scope, and missing citations.
- **CLARIFY + STRENGTHEN TEXT**: Default when the information existed but was buried.
- **RESPECTFULLY DEFEND**: Use sparingly (<20% of comments) only when a request is genuinely out-of-scope or based on a factual misunderstanding — always back with data/logic and offer a constructive addition (e.g., discussing the point in Limitations/Future Work).

## 3. Rebuttal Quality Gate (Before Sending)
- [ ] **100% Coverage**: Every atomic sub-question has an explicit response.
- [ ] **Answer-First Structure**: First sentence states what was done/found, not filler gratitude.
- [ ] **Zero Defensive Language**: No "as we clearly stated", "the reviewer failed to notice", or "we strongly disagree".
- [ ] **Exact Diff Traceability**: Every claimed manuscript edit cites section/page/table and quotes the new text.
- [ ] **Zero Fabricated Numbers**: Every new number comes from an actual logged run.
