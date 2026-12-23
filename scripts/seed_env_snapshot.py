#!/usr/bin/env python3
"""seed_env_snapshot.py — Capture a reproducible environment & RNG seed snapshot (JSON or Markdown).

Pure Python 3 standard library. Part of Reviewer-Grade AI Research Agent Kit v1.0.1.
"""
from __future__ import annotations

import argparse
import datetime
import json
import os
import platform
import subprocess
import sys
from pathlib import Path
from typing import Dict, Optional


def run_quiet(cmd: list[str]) -> Optional[str]:
    try:
        out = subprocess.check_output(cmd, stderr=subprocess.DEVNULL, text=True, timeout=3)
        return out.strip() or None
    except Exception:
        return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Capture reproducible Python/OS/Git/Seed environment snapshot.")
    parser.add_argument("--seeds", default="0,1,2,3,4", help="Comma-separated random seeds used in experiments")
    parser.add_argument("--out", help="Optional output file path (prints to stdout if omitted)")
    parser.add_argument("--format", choices=["json", "markdown"], default="json", help="Output format")
    args = parser.parse_args()

    seeds = [s.strip() for s in args.seeds.split(",") if s.strip()]
    snapshot: Dict = {
        "captured_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "python_version": sys.version.split()[0],
        "python_executable": sys.executable,
        "platform": platform.platform(),
        "machine": platform.machine(),
        "cpu_count": os.cpu_count(),
        "git_commit": run_quiet(["git", "rev-parse", "--short", "HEAD"]),
        "git_branch": run_quiet(["git", "rev-parse", "--abbrev-ref", "HEAD"]),
        "git_dirty": bool(run_quiet(["git", "status", "--porcelain"])),
        "experiment_seeds": seeds,
        "deterministic_env_vars": {
            "PYTHONHASHSEED": os.environ.get("PYTHONHASHSEED", "<unset>"),
            "CUBLAS_WORKSPACE_CONFIG": os.environ.get("CUBLAS_WORKSPACE_CONFIG", "<unset>"),
        },
    }

    if args.format == "json":
        rendered = json.dumps(snapshot, indent=2)
    else:
        lines = [
            "# Reproducibility Environment Snapshot",
            "",
            f"- **Captured (UTC)**: `{snapshot['captured_at_utc']}`",
            f"- **Python**: `{snapshot['python_version']}`",
            f"- **Platform**: `{snapshot['platform']}` (`{snapshot['machine']}`, {snapshot['cpu_count']} CPUs)",
            f"- **Git**: branch=`{snapshot['git_branch']}` commit=`{snapshot['git_commit']}` dirty=`{snapshot['git_dirty']}`",
            f"- **Experiment Seeds**: `{', '.join(seeds)}`",
            f"- **PYTHONHASHSEED**: `{snapshot['deterministic_env_vars']['PYTHONHASHSEED']}`",
        ]
        rendered = "\n".join(lines)

    if args.out:
        Path(args.out).write_text(rendered + "\n", encoding="utf-8")
        print(f"Snapshot written to {args.out}")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
