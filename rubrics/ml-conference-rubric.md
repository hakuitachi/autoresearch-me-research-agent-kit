# Top AI / ML Conference Area Chair Rubric

*Calibrated for NeurIPS, ICML, ICLR, CVPR, ACL, and AAAI peer review.*

## 1. Core Conference Evaluation Axes (1–4 Scale per Axis)

| Axis | 1 (Poor) | 2 (Fair) | 3 (Good) | 4 (Excellent) |
|---|---|---|---|---|
| **Quality / Soundness** | Flawed math, data leakage, or invalid evaluation | Minor technical gaps; weak statistical support | Technically solid; claims mostly supported | Rigorous theory/experiments; air-tight controls & error bars |
| **Clarity** | Hard to follow; missing method details | Understandable with effort; dense notation | Clear structure, intuition, and visuals | Exemplary exposition; effortless to reproduce from text |
| **Significance** | Narrow impact; unlikely to be adopted | Useful incremental improvement on niche task | Meaningful advance for a sub-community | High-impact insight, method, or benchmark likely to shape future work |
| **Originality** | Direct reuse of existing work | Reasonable synthesis of known ideas | Fresh framing or non-obvious mechanism | Genuinely creative idea that challenges assumptions |

## 2. Conference-Specific Rejection Triggers
1. **Unfair Compute / Tuning Parity**: Tuning Ours extensively while running baselines with default hyperparams.
2. **Missing Strong Recent Baselines**: Comparing only against 2020–2022 methods when 2024–2026 SOTA exists.
3. **Unablated Complexity**: Adding 3–4 modules/losses without isolating each component's gain.
4. **Overclaiming Generalization**: Testing on 1–2 small benchmarks while claiming broad foundation-level capability.
5. **Double-Blind Anonymity Leak**: GitHub usernames, grant numbers, or first-person self-citations exposing identity.

## 3. Area Chair Meta-Review Synthesis Rules
- Weight **reviewer confidence and specificity** over raw score averaging.
- A single concrete, verified flaw (e.g., train/test leakage, broken proof) outweighs three vague "nice paper" reviews.
- Check whether weaknesses are **fixable in a 1-week rebuttal** (clarification + small ablation) vs. **require a full resubmit** (new core benchmark or redesign).
