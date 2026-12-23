# Reproducibility & Research Artifact Scoring Rubric (100 Points)

*Aligned with IEEE, ACM Artifact Evaluation (Available / Functional / Reusable), and NeurIPS Reproducibility checklists.*

## Scoring Breakdown

| Category | Max Points | Pass Criteria |
|---|---|---|
| **1. Documentation & Onboarding** | 20 | Clear `README.md` with problem overview, installation steps, dataset instructions, and Paper-to-Command table |
| **2. Environment & Dependency Pinning** | 15 | `requirements.txt`, `pyproject.toml`, or `environment.yml` present with explicit versions + hardware/OS snapshot |
| **3. Determinism & Seed Control** | 20 | CLI/config `--seed` sets Python, NumPy, and framework RNGs; multi-seed evaluation supported |
| **4. Leakage-Free Data Handling** | 20 | No pre-split scaling/fitting; entity/time-aware splits documented; no test-set tuning |
| **5. Hygiene & Portability** | 15 | Zero hardcoded user paths (`/home/...`, `/Users/...`), zero secrets/API keys, clean `.gitignore` |
| **6. Smoke Test & Archival Readiness** | 10 | <2-minute smoke test script runs on tiny/synthetic data; License and BibTeX citation included |

## Readiness Tiers
- **85–100 (Artifact-Ready)**: Ready for public GitHub release, Zenodo DOI, or ACM/IEEE artifact badge submission.
- **65–84 (Submission-Acceptable with Fixes)**: Core structure exists; resolve warnings (e.g., pin deps, add smoke test) before camera-ready.
- **< 65 (Not Ready)**: High risk of reviewer failure when running supplementary code; fix all Critical blockers first.
