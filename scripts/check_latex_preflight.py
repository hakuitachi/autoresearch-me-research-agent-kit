#!/usr/bin/env python3
r"""check_latex_preflight.py — Static LaTeX pre-submission preflight checker.

Detects undefined \ref/\eqref, unreferenced labels, missing captions/labels in figure/table
environments, leftover TODO/FIXME/XXX markers, and accidental doubled words.

Pure Python 3 standard library. Part of Reviewer-Grade AI Research Agent Kit v1.0.1.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Set

LABEL_RE = re.compile(r"\\label\{([^}]+)\}")
REF_RE = re.compile(r"\\(?:ref|eqref|autoref|cref|Cref)\{([^}]+)\}")
ENV_RE = re.compile(r"\\begin\{(figure\*?|table\*?)\}(.*?)\\end\{\1\}", re.DOTALL)
TODO_RE = re.compile(r"\b(TODO|FIXME|XXX|TBD)\b", re.IGNORECASE)
DOUBLE_WORD_RE = re.compile(r"\b([a-zA-Z]{2,})\s+\1\b", re.IGNORECASE)


def main() -> int:
    parser = argparse.ArgumentParser(description="Run static pre-submission LaTeX preflight checks.")
    parser.add_argument("--tex", required=True, help="Path to main .tex file")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown", help="Output format")
    args = parser.parse_args()

    path = Path(args.tex)
    if not path.exists():
        print(f"Error: LaTeX file not found: {path}", file=sys.stderr)
        return 2

    raw = path.read_text(encoding="utf-8", errors="replace")
    lines = raw.splitlines()
    non_comment_lines = [re.sub(r"(?<!\\)%.*$", "", ln) for ln in lines]
    clean_text = "\n".join(non_comment_lines)

    defined_labels: Set[str] = set(LABEL_RE.findall(clean_text))
    referenced_labels: Set[str] = set()
    for m in REF_RE.finditer(clean_text):
        for item in m.group(1).split(","):
            if item.strip():
                referenced_labels.add(item.strip())

    undefined_refs = sorted(referenced_labels - defined_labels)
    unreferenced_labels = sorted(defined_labels - referenced_labels)

    draft_markers: List[Dict] = []
    doubled_words: List[Dict] = []
    for idx, line in enumerate(lines, start=1):
        for tm in TODO_RE.finditer(line):
            draft_markers.append({"line": idx, "marker": tm.group(1), "excerpt": line.strip()[:120]})
        clean_ln = non_comment_lines[idx - 1]
        for dm in DOUBLE_WORD_RE.finditer(clean_ln):
            doubled_words.append({"line": idx, "word": dm.group(1), "excerpt": clean_ln.strip()[:120]})

    float_issues: List[Dict] = []
    for idx, em in enumerate(ENV_RE.finditer(clean_text), start=1):
        env_name, body = em.group(1), em.group(2)
        has_caption = "\\caption" in body
        has_label = "\\label{" in body
        if not has_caption or not has_label:
            float_issues.append({
                "float_index": idx,
                "env": env_name,
                "missing_caption": not has_caption,
                "missing_label": not has_label,
            })

    report = {
        "tex_file": str(path),
        "defined_labels": sorted(defined_labels),
        "undefined_refs": undefined_refs,
        "unreferenced_labels": unreferenced_labels,
        "draft_markers": draft_markers,
        "doubled_words": doubled_words,
        "float_issues": float_issues,
        "total_issues": len(undefined_refs) + len(unreferenced_labels) + len(draft_markers) + len(doubled_words) + len(float_issues),
    }

    if args.format == "json":
        print(json.dumps(report, indent=2))
        return 0

    print("# LaTeX Preflight Report\n")
    print(f"- **File**: `{path}`")
    print(f"- **Total issues found**: **{report['total_issues']}**\n")
    print(f"- Undefined `\\ref`/`\\eqref`: **{len(undefined_refs)}**")
    print(f"- Unreferenced `\\label`s: **{len(unreferenced_labels)}**")
    print(f"- Leftover draft markers (TODO/FIXME/TBD): **{len(draft_markers)}**")
    print(f"- Doubled words: **{len(doubled_words)}**")
    print(f"- Figure/Table missing caption or label: **{len(float_issues)}**\n")

    if undefined_refs:
        print("## Undefined References (BLOCKER)")
        for r in undefined_refs:
            print(f"- `{r}`")
        print()
    if unreferenced_labels:
        print("## Unreferenced Labels")
        for lb in unreferenced_labels:
            print(f"- `{lb}`")
        print()
    if draft_markers:
        print("## Leftover Draft Markers")
        for d in draft_markers:
            print(f"- Line {d['line']} (`{d['marker']}`): {d['excerpt']}")
        print()
    if doubled_words:
        print("## Doubled Words")
        for d in doubled_words:
            print(f"- Line {d['line']} (`{d['word']} {d['word']}`): {d['excerpt']}")
        print()
    if float_issues:
        print("## Figure / Table Caption or Label Issues")
        for f in float_issues:
            missing = [x for x, flag in [("caption", f["missing_caption"]), ("label", f["missing_label"])] if flag]
            print(f"- Float #{f['float_index']} (`{f['env']}`): missing {', '.join(missing)}")
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
