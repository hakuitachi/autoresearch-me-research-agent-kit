# IEEE & Engineering Journal Associate Editor Rubric

*Calibrated for journals such as IEEE TNNLS, IEEE TAI, IEEE/CAA JAS, Pattern Recognition, ESWA, Measurement, and Mechanical Systems / Industrial AI venues.*

## 1. Desk-Reject Screening Gate (AE First 5 Minutes)
Any **FAIL** below triggers high desk-reject risk before external review:
- **Scope Fit**: Does the problem clearly fall within the journal's published aims and readership?
- **Minimum Technical Depth**: Does the paper go beyond plugging an off-the-shelf model onto a single small dataset?
- **Baseline Freshness**: Are strong baselines from the last 18–24 months included?
- **Journal Extension Policy**: If extending a conference paper, is ≥30% genuinely new technical/experimental content explicitly declared?
- **Presentation & Citation Integrity**: Free of broken references, unreadable figures, or fabricated DOIs?

## 2. Six-Dimension Scoring Matrix (1 = Fatal Flaw, 5 = Exemplary)

| Dimension | Weight | 1–2 (Reject / Major Risk) | 3 (Borderline / Major Rev) | 4–5 (Minor Rev / Accept) |
|---|---|---|---|---|
| **Originality & Contribution** | 25% | Incremental tweak; unclear delta over prior art | Clear engineering combination; modest conceptual novelty | Distinct, well-motivated mechanism solving a genuine bottleneck |
| **Mathematical & Technical Rigor** | 20% | Undefined symbols; hand-waved claims; flawed assumptions | Mostly sound; minor notation or complexity gaps | Clean formulation, consistent notation, justified assumptions, complexity analyzed |
| **Experimental Thoroughness** | 25% | Single dataset, weak/old baselines, no ablations, leakage risk | Multiple datasets & ablations, but missing significance tests or efficiency | Diverse benchmarks, strong recent baselines, matched-budget controls, multi-seed mean±std + stats |
| **Claim-to-Evidence Calibration** | 10% | Overclaims ("first", "universal", "proves") unsupported by data | Minor overstatement in Abstract/Conclusion | Every claim tightly scoped to evidence; limitations honestly discussed |
| **Reproducibility & Engineering Utility** | 10% | Missing hyperparams, split details, or code/pseudocode | Reproducible with effort; some details omitted | Clear pseudocode, full hyperparams, leakage-free split protocol, code/artifact ready |
| **Writing & Visual Clarity** | 10% | Disorganized Related Work; illegible figures | Readable; needs tighter flow and self-contained captions | Crisp prose, clear taxonomy, publication-grade vector figures & booktabs tables |

## 3. AE Decision Thresholds
- **Reject**: Any dimension = 1 (fatal flaw such as data leakage or unfixable lack of novelty) OR weighted average < 2.6.
- **Major Revision**: Weighted average 2.6–3.6, or missing critical experiments/ablations that are feasible within 60–90 days.
- **Minor Revision**: Weighted average 3.7–4.3 with no unresolved methodological or validity flaws.
- **Accept-Ready**: Weighted average ≥ 4.4 and zero integrity/formatting blockers.
