# Eval 01 — BibTeX & Citation Integrity Detection

## Objective
Verify that `scripts/verify_bibtex.py` deterministically detects missing citation keys, duplicate BibTeX keys, unused entries, and incomplete metadata on `sample-project/`.

## Input
- `sample-project/references.bib`
- `sample-project/manuscript.tex`

## Command
```bash
python3 scripts/verify_bibtex.py --bib sample-project/references.bib --tex sample-project/manuscript.tex --format json
```

## Expected Output / Pass Criteria
- `missing_citation_keys` contains `"missingkey2026"`.
- `duplicate_keys` contains `"smith2023bearing"`.
- `unused_bib_keys` contains `"unused2022baseline"`.
- `incomplete_entries` flags `"lee2024transfer"` missing `"year"`.
- Exit code = 0.
