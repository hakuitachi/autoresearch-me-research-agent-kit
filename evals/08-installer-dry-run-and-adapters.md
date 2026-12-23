# Eval 08 — Multi-Tool Adapters & Installer Dry-Run

## Objective
Verify that `AGENTS.md`, `CLAUDE.md`, 4 `.cursor/rules/*.mdc` files, 4 `rubrics/*.md` files, and `install.sh --dry-run` are present and functional.

## Command
```bash
bash install.sh --target /tmp/eval-dry-run-check --tool all --dry-run
```

## Pass Criteria
- `install.sh --dry-run` exits 0, prints `[DRY-RUN]` steps, and does NOT create `/tmp/eval-dry-run-check`.
- All 4 `.cursor/rules/*.mdc` files and 4 `rubrics/*.md` files exist and are non-empty.
