# Eval 06 — Environment & Seed Snapshot Capture

## Objective
Verify that `scripts/seed_env_snapshot.py` produces valid JSON containing Python version, OS platform, CPU count, timestamp, and configured experiment seeds.

## Command
```bash
python3 scripts/seed_env_snapshot.py --seeds 0,1,2 --format json
```

## Expected Output / Pass Criteria
- Output parses cleanly as JSON.
- Contains `python_version`, `platform`, `captured_at_utc`, and `experiment_seeds == ["0", "1", "2"]`.
- Exit code = 0.
