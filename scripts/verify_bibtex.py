#!/usr/bin/env python3
"""verify_bibtex.py — Audit BibTeX files and LaTeX citations (offline + optional online DOI/arXiv check).

Pure Python 3 standard library. Part of Reviewer-Grade AI Research Agent Kit v1.0.1.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Dict, List, Set, Tuple

ENTRY_HEADER_RE = re.compile(r"@([a-zA-Z]+)\s*\{\s*([^,\s]+)\s*,", re.MULTILINE)
FIELD_RE = re.compile(r"([a-zA-Z_][a-zA-Z0-9_-]*)\s*=\s*(?:\{((?:[^{}]|\{[^{}]*\})*)\}|\"([^\"]*)\"|(\d+))", re.DOTALL)
CITE_RE = re.compile(r"\\cite[a-zA-Z*\*]*\s*(?:\[[^\]]*\]\s*)*\{([^}]+)\}")
DOI_FORMAT_RE = re.compile(r"^10\.\d{4,9}/[-._;()/:A-Za-z0-9]+$")
ARXIV_RE = re.compile(r"(?:arXiv:)?(\d{4}\.\d{4,5}(?:v\d+)?)", re.IGNORECASE)

REQUIRED_FIELDS = {
    "article": ["author", "title", "journal", "year"],
    "inproceedings": ["author", "title", "booktitle", "year"],
    "conference": ["author", "title", "booktitle", "year"],
    "book": ["author", "title", "publisher", "year"],
    "misc": ["author", "title", "year"],
}


def strip_tex_comments(text: str) -> str:
    lines = []
    for line in text.splitlines():
        cleaned = re.sub(r"(?<!\\)%.*$", "", line)
        lines.append(cleaned)
    return "\n".join(lines)


def parse_bibtex(bib_text: str) -> Tuple[List[Dict], List[str]]:
    entries: List[Dict] = []
    duplicates: List[str] = []
    seen_keys: Set[str] = set()

    matches = list(ENTRY_HEADER_RE.finditer(bib_text))
    for idx, m in enumerate(matches):
        entry_type = m.group(1).lower()
        key = m.group(2).strip()
        if entry_type in {"comment", "preamble", "string"}:
            continue
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(bib_text)
        body = bib_text[start:end]

        if key in seen_keys:
            duplicates.append(key)
        seen_keys.add(key)

        fields: Dict[str, str] = {}
        for fm in FIELD_RE.finditer(body):
            fname = fm.group(1).lower()
            fval = (fm.group(2) or fm.group(3) or fm.group(4) or "").strip()
            fval = re.sub(r"\s+", " ", fval)
            fields[fname] = fval

        entries.append({"type": entry_type, "key": key, "fields": fields})
    return entries, duplicates


def extract_cited_keys(tex_text: str) -> Set[str]:
    clean = strip_tex_comments(tex_text)
    keys: Set[str] = set()
    for m in CITE_RE.finditer(clean):
        for raw in m.group(1).split(","):
            k = raw.strip()
            if k:
                keys.add(k)
    return keys


def check_online_doi(doi: str, timeout: float = 5.0) -> Tuple[bool, str]:
    url = f"https://api.crossref.org/works/{urllib.parse.quote(doi)}"
    req = urllib.request.Request(url, headers={"User-Agent": "ReviewerGradeResearchKit/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            if resp.status == 200:
                data = json.loads(resp.read().decode("utf-8", errors="replace"))
                titles = data.get("message", {}).get("title", [])
                return True, titles[0] if titles else "OK"
            return False, f"HTTP {resp.status}"
    except Exception as exc:
        return False, str(exc)


def check_online_arxiv(arxiv_id: str, timeout: float = 5.0) -> Tuple[bool, str]:
    url = f"https://export.arxiv.org/api/query?id_list={urllib.parse.quote(arxiv_id)}"
    req = urllib.request.Request(url, headers={"User-Agent": "ReviewerGradeResearchKit/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read().decode("utf-8", errors="replace")
            if "<entry>" in body and "<title>" in body:
                return True, "Found on arXiv"
            return False, "Not found on arXiv"
    except Exception as exc:
        return False, str(exc)


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit BibTeX entries and LaTeX citation integrity.")
    parser.add_argument("--bib", required=True, help="Path to .bib file")
    parser.add_argument("--tex", help="Optional path to .tex file for citation cross-checking")
    parser.add_argument("--online", action="store_true", help="Query Crossref/arXiv APIs to verify DOIs/arXiv IDs")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown", help="Output format")
    args = parser.parse_args()

    bib_path = Path(args.bib)
    if not bib_path.exists():
        print(f"Error: BibTeX file not found: {bib_path}", file=sys.stderr)
        return 2

    entries, duplicates = parse_bibtex(bib_path.read_text(encoding="utf-8", errors="replace"))
    bib_keys = {e["key"] for e in entries}

    cited_keys: Set[str] = set()
    missing_keys: List[str] = []
    unused_keys: List[str] = []
    if args.tex:
        tex_path = Path(args.tex)
        if not tex_path.exists():
            print(f"Error: LaTeX file not found: {tex_path}", file=sys.stderr)
            return 2
        cited_keys = extract_cited_keys(tex_path.read_text(encoding="utf-8", errors="replace"))
        missing_keys = sorted(cited_keys - bib_keys)
        unused_keys = sorted(bib_keys - cited_keys)

    incomplete: List[Dict] = []
    doi_warnings: List[Dict] = []
    online_results: List[Dict] = []

    for e in entries:
        req = REQUIRED_FIELDS.get(e["type"], ["author", "title", "year"])
        missing_f = [f for f in req if not e["fields"].get(f)]
        if missing_f:
            incomplete.append({"key": e["key"], "type": e["type"], "missing_fields": missing_f})

        doi = e["fields"].get("doi", "").strip()
        eprint = e["fields"].get("eprint", "").strip()
        journal = e["fields"].get("journal", "")

        if doi and not DOI_FORMAT_RE.match(doi):
            doi_warnings.append({"key": e["key"], "doi": doi, "issue": "Malformed DOI format"})
        elif not doi and not eprint and "arxiv" not in journal.lower():
            doi_warnings.append({"key": e["key"], "doi": "", "issue": "Missing DOI/arXiv identifier"})

        if args.online:
            if doi and DOI_FORMAT_RE.match(doi):
                ok, info = check_online_doi(doi)
                online_results.append({"key": e["key"], "id": doi, "kind": "doi", "verified": ok, "detail": info})
            else:
                am = ARXIV_RE.search(eprint or journal)
                if am:
                    ok, info = check_online_arxiv(am.group(1))
                    online_results.append({"key": e["key"], "id": am.group(1), "kind": "arxiv", "verified": ok, "detail": info})

    report = {
        "bib_file": str(bib_path),
        "tex_file": args.tex,
        "total_entries": len(entries),
        "cited_keys_count": len(cited_keys),
        "duplicate_keys": sorted(set(duplicates)),
        "missing_citation_keys": missing_keys,
        "unused_bib_keys": unused_keys,
        "incomplete_entries": incomplete,
        "doi_warnings": doi_warnings,
        "online_checked": args.online,
        "online_results": online_results,
    }

    if args.format == "json":
        print(json.dumps(report, indent=2))
        return 0

    print("# BibTeX & Citation Verification Report\n")
    print(f"- **BibTeX file**: `{bib_path}` ({report['total_entries']} entries)")
    if args.tex:
        print(f"- **LaTeX file**: `{args.tex}` ({report['cited_keys_count']} unique cited keys)")
    print(f"- **Online DOI/arXiv check**: {'ENABLED' if args.online else 'SKIPPED (offline mode — pass --online to query Crossref/arXiv)'}\n")

    print("## Summary Counts")
    print(f"- Missing citation keys (in .tex but not .bib): **{len(missing_keys)}**")
    print(f"- Duplicate keys in .bib: **{len(report['duplicate_keys'])}**")
    print(f"- Unused .bib entries: **{len(unused_keys)}**")
    print(f"- Incomplete metadata entries: **{len(incomplete)}**")
    print(f"- DOI/identifier warnings: **{len(doi_warnings)}**\n")

    if missing_keys:
        print("## Missing Citation Keys (BLOCKER)")
        for k in missing_keys:
            print(f"- `{k}`")
        print()
    if report["duplicate_keys"]:
        print("## Duplicate BibTeX Keys (BLOCKER)")
        for k in report["duplicate_keys"]:
            print(f"- `{k}`")
        print()
    if incomplete:
        print("## Incomplete Entries")
        for item in incomplete:
            print(f"- `{item['key']}` (@{item['type']}): missing `{', '.join(item['missing_fields'])}`")
        print()
    if doi_warnings:
        print("## DOI / Identifier Warnings")
        for item in doi_warnings:
            suffix = f" (`{item['doi']}`)" if item["doi"] else ""
            print(f"- `{item['key']}`: {item['issue']}{suffix}")
        print()
    if unused_keys:
        print("## Unused BibTeX Entries")
        for k in unused_keys:
            print(f"- `{k}`")
        print()
    if online_results:
        print("## Online Verification Results")
        for item in online_results:
            status = "PASS" if item["verified"] else "FAIL"
            print(f"- [{status}] `{item['key']}` ({item['kind']}: `{item['id']}`) — {item['detail']}")
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
