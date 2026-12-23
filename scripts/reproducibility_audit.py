#!/usr/bin/env python3
"""reproducibility_audit.py — Audit a research code repository for reproducibility,
dependency pinning, RNG seed control, hardcoded user paths, and data-leakage patterns.

Pure Python 3 standard library. Part of Reviewer-Grade AI Research Agent Kit v1.0.1.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Dict, List

HARDCODED_PATH_RE = re.compile(r"['\"]((?:/home/|/Users/|[A-Za-z]:\\Users\\)[^'\"]+)['\"]")
SEED_RE = re.compile(r"\b(?:random\.seed|np\.random\.seed|numpy\.random\.seed|torch\.manual_seed|seed_everything|default_rng)\b")
PRE_SPLIT_FIT_RE = re.compile(r"\.(?:fit_transform|fit)\s*\(")
SPLIT_RE = re.compile(r"\btrain_test_split\s*\(")
SECRET_RE = re.compile(r"(?:api[_-]?key|secret[_-]?key|token)\s*=\s*['\"][A-Za-z0-9_\-]{12,}['\"]", re.IGNORECASE)


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit a research repository for reproducibility and leakage risks.")
    parser.add_argument("--repo", required=True, help="Path to repository directory")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown", help="Output format")
    args = parser.parse_args()

    repo = Path(args.repo)
    if not repo.is_dir():
        print(f"Error: repository directory not found: {repo}", file=sys.stderr)
        return 2

    py_files = sorted(p for p in repo.rglob("*.py") if "__pycache__" not in p.parts)
    has_readme = any((repo / name).exists() for name in ("README.md", "README.rst", "README.txt"))
    has_deps = any((repo / name).exists() for name in ("requirements.txt", "pyproject.toml", "environment.yml", "setup.py"))
    has_license = any((repo / name).exists() for name in ("LICENSE", "LICENSE.txt", "LICENSE.md"))

    seed_found = False
    hardcoded_paths: List[Dict] = []
    leakage_warnings: List[Dict] = []
    secret_warnings: List[Dict] = []

    for pf in py_files:
        rel = str(pf.relative_to(repo))
        text = pf.read_text(encoding="utf-8", errors="replace")
        lines = text.splitlines()
        if SEED_RE.search(text):
            seed_found = True

        first_fit_line = None
        first_split_line = None
        for idx, line in enumerate(lines, start=1):
            for m in HARDCODED_PATH_RE.finditer(line):
                hardcoded_paths.append({"file": rel, "line": idx, "path": m.group(1)})
            if SECRET_RE.search(line):
                secret_warnings.append({"file": rel, "line": idx})
            stripped_ln = line.lstrip()
            if not stripped_ln.startswith(("def ", "#")):
                if first_fit_line is None and PRE_SPLIT_FIT_RE.search(line):
                    first_fit_line = idx
                if first_split_line is None and SPLIT_RE.search(line):
                    first_split_line = idx

        if first_fit_line is not None and first_split_line is not None and first_fit_line < first_split_line:
            leakage_warnings.append({
                "file": rel,
                "fit_line": first_fit_line,
                "split_line": first_split_line,
                "detail": "Scaler/transformer .fit()/.fit_transform() appears BEFORE train_test_split() — potential data leakage.",
            })

    score = 100
    issues: List[str] = []
    if not has_readme:
        score -= 15
        issues.append("Missing README.md")
    if not has_deps:
        score -= 15
        issues.append("Missing dependency manifest (requirements.txt / pyproject.toml / environment.yml)")
    if not has_license:
        score -= 5
        issues.append("Missing LICENSE file")
    if py_files and not seed_found:
        score -= 20
        issues.append("No RNG seed control detected in Python files")
    if hardcoded_paths:
        score -= min(20, 10 * len(hardcoded_paths))
        issues.append(f"Found {len(hardcoded_paths)} hardcoded user-specific path(s)")
    if leakage_warnings:
        score -= 25
        issues.append(f"Found {len(leakage_warnings)} potential pre-split preprocessing leakage pattern(s)")
    if secret_warnings:
        score -= 20
        issues.append(f"Found {len(secret_warnings)} potential hardcoded secret(s)")
    score = max(0, score)

    report = {
        "repo": str(repo),
        "python_files_scanned": len(py_files),
        "score": score,
        "checks": {
            "has_readme": has_readme,
            "has_dependency_manifest": has_deps,
            "has_license": has_license,
            "seed_control_detected": seed_found,
        },
        "hardcoded_paths": hardcoded_paths,
        "leakage_warnings": leakage_warnings,
        "secret_warnings": secret_warnings,
        "remediation_items": issues,
    }

    if args.format == "json":
        print(json.dumps(report, indent=2))
        return 0

    print("# Reproducibility & Code Hygiene Audit\n")
    print(f"- **Repository**: `{repo}` ({len(py_files)} Python files scanned)")
    print(f"- **Score**: **{score} / 100**\n")
    print("## Core Checks")
    print(f"- README present: {'PASS' if has_readme else 'FAIL'}")
    print(f"- Dependency manifest present: {'PASS' if has_deps else 'FAIL'}")
    print(f"- LICENSE present: {'PASS' if has_license else 'WARN'}")
    print(f"- Explicit RNG seed control: {'PASS' if seed_found else 'FAIL'}\n")

    if leakage_warnings:
        print("## Potential Data-Leakage Risks (CRITICAL)")
        for w in leakage_warnings:
            print(f"- `{w['file']}` (fit line {w['fit_line']} before split line {w['split_line']}): {w['detail']}")
        print()
    if hardcoded_paths:
        print("## Hardcoded User Paths")
        for h in hardcoded_paths:
            print(f"- `{h['file']}:{h['line']}` -> `{h['path']}`")
        print()
    if secret_warnings:
        print("## Potential Hardcoded Secrets (CRITICAL)")
        for s in secret_warnings:
            print(f"- `{s['file']}:{s['line']}`")
        print()
    if issues:
        print("## Prioritized Remediation Checklist")
        for i, item in enumerate(issues, start=1):
            print(f"{i}. {item}")
    else:
        print("All automated checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
