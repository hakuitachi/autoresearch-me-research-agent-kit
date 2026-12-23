# Eval 02 — Claim-to-Evidence Overclaiming Detection

## Objective
Verify that `scripts/check_claim_evidence.py` catches unanchored strong claims in `sample-project/manuscript.tex`.

## Input
- `sample-project/manuscript.tex`

## Command
```bash
python3 scripts/check_claim_evidence.py --file sample-project/manuscript.tex --format json
```

## Expected Output / Pass Criteria
- `total_claim_flags >= 6` covering `priority_novelty` ("first ever"), `statistical_significance` ("significantly"), `formal_proof` ("proves"/"guarantees"), `sota_claim` ("state-of-the-art"), and `universal_scope` ("universal"/"always").
- `unanchored_claim_flags >= 5`.
- Exit code = 0.
