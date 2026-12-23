#!/usr/bin/env python3
"""check_claim_evidence.py — Scan LaTeX/Markdown manuscripts for strong claim phrases
and cross-check against nearby table/figure/equation/citation evidence.

Pure Python 3 standard library. Part of Reviewer-Grade AI Research Agent Kit v1.0.1.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Dict, List

CLAIM_PATTERNS = [
    ("statistical_significance", re.compile(r"\bsignificant(?:ly)?\b", re.IGNORECASE),
     "Requires named statistical test (p-value / CI / multi-seed test) or rewrite to 'consistently'."),
    ("sota_claim", re.compile(r"\b(?:state[- ]of[- ]the[- ]art|SOTA|outperforms?\s+all|best[- ]in[- ]class)\b", re.IGNORECASE),
     "Scope strictly to evaluated benchmarks and compared baselines."),
    ("priority_novelty", re.compile(r"\b(?:first\s+(?:ever|to|work|study|method)|no\s+prior\s+work|unprecedented)\b", re.IGNORECASE),
     "Narrow scope or qualify with 'to the best of our knowledge'."),
    ("formal_proof", re.compile(r"\b(?:proves?|proven|guarantees?|guaranteed)\b", re.IGNORECASE),
     "Reserve for formal theorems with explicit proofs; otherwise use 'demonstrates' or 'indicates'."),
    ("universal_scope", re.compile(r"\b(?:always|never\s+fails|universal(?:ly)?|eliminates?\s+all)\b", re.IGNORECASE),
     "Qualify operating regime and discuss failure modes/limitations."),
]

EVIDENCE_RE = re.compile(r"\\(?:ref|eqref|autoref|cref|cite[a-zA-Z]*)\{([^}]+)\}|Table\s+\d+|Fig(?:ure|\.)\s*\d+|p\s*[<≤]\s*0\.\d+", re.IGNORECASE)
LABEL_RE = re.compile(r"\\label\{([^}]+)\}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan manuscript for strong claims and check evidence anchors.")
    parser.add_argument("--file", required=True, help="Path to .tex or .md manuscript")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown", help="Output format")
    args = parser.parse_args()

    path = Path(args.file)
    if not path.exists():
        print(f"Error: file not found: {path}", file=sys.stderr)
        return 2

    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    labels = sorted(set(LABEL_RE.findall("\n".join(lines))))
    findings: List[Dict] = []

    for lineno, raw_line in enumerate(lines, start=1):
        stripped = re.sub(r"(?<!\\)%.*$", "", raw_line).strip()
        if not stripped:
            continue
        for category, pattern, guidance in CLAIM_PATTERNS:
            for m in pattern.finditer(stripped):
                window = " ".join(lines[max(0, lineno - 2):min(len(lines), lineno + 1)])
                ev = [e.group(0) for e in EVIDENCE_RE.finditer(window)]
                findings.append({
                    "line": lineno,
                    "category": category,
                    "matched_phrase": m.group(0),
                    "evidence_nearby": ev,
                    "has_evidence_anchor": bool(ev),
                    "excerpt": stripped[:180],
                    "guidance": guidance,
                })

    unanchored = [f for f in findings if not f["has_evidence_anchor"]]
    report = {
        "file": str(path),
        "available_labels": labels,
        "total_claim_flags": len(findings),
        "unanchored_claim_flags": len(unanchored),
        "findings": findings,
    }

    if args.format == "json":
        print(json.dumps(report, indent=2))
        return 0

    print("# Claim-to-Evidence Automated Scan\n")
    print(f"- **File**: `{path}`")
    print(f"- **Defined labels in manuscript**: {len(labels)} ({', '.join(labels) if labels else 'none'})")
    print(f"- **Strong claim phrases flagged**: **{len(findings)}** (unanchored: **{len(unanchored)}**)\n")

    if not findings:
        print("No high-risk claim phrases detected.")
        return 0

    print("| Line | Category | Phrase | Nearby Evidence | Status | Guidance |")
    print("|---:|---|---|---|---|---|")
    for f in findings:
        ev_str = ", ".join(f["evidence_nearby"]) if f["evidence_nearby"] else "NONE"
        status = "VERIFY" if f["has_evidence_anchor"] else "UNANCHORED"
        print(f"| {f['line']} | `{f['category']}` | `{f['matched_phrase']}` | {ev_str} | **{status}** | {f['guidance']} |")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
