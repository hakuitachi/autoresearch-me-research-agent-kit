#!/usr/bin/env python3
"""run_eval_checks.py — Automated verification runner for all 8 eval cases.

Pure Python 3 standard library. Part of Reviewer-Grade AI Research Agent Kit v1.0.1.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

KIT_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = KIT_ROOT / "scripts"
SAMPLE = KIT_ROOT / "sample-project"


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, check=False)


def main() -> int:
    results = []

    def check(name: str, ok: bool, detail: str = "") -> None:
        status = "PASS" if ok else "FAIL"
        results.append((name, ok, detail))
        print(f"[{status}] {name}" + (f" — {detail}" if detail else ""))

    # Eval 01: BibTeX verification
    p1 = run([sys.executable, str(SCRIPTS / "verify_bibtex.py"),
              "--bib", str(SAMPLE / "references.bib"),
              "--tex", str(SAMPLE / "manuscript.tex"), "--format", "json"])
    if p1.returncode == 0:
        d1 = json.loads(p1.stdout)
        ok1 = (
            "missingkey2026" in d1["missing_citation_keys"]
            and "smith2023bearing" in d1["duplicate_keys"]
            and "unused2022baseline" in d1["unused_bib_keys"]
            and any(x["key"] == "lee2024transfer" and "year" in x["missing_fields"] for x in d1["incomplete_entries"])
        )
        check("Eval 01: verify_bibtex.py", ok1, f"missing={len(d1['missing_citation_keys'])}, dup={len(d1['duplicate_keys'])}, unused={len(d1['unused_bib_keys'])}")
    else:
        check("Eval 01: verify_bibtex.py", False, p1.stderr.strip())

    # Eval 02: Claim-to-Evidence scan
    p2 = run([sys.executable, str(SCRIPTS / "check_claim_evidence.py"),
              "--file", str(SAMPLE / "manuscript.tex"), "--format", "json"])
    if p2.returncode == 0:
        d2 = json.loads(p2.stdout)
        ok2 = d2["total_claim_flags"] >= 6 and d2["unanchored_claim_flags"] >= 5
        check("Eval 02: check_claim_evidence.py", ok2, f"flags={d2['total_claim_flags']}, unanchored={d2['unanchored_claim_flags']}")
    else:
        check("Eval 02: check_claim_evidence.py", False, p2.stderr.strip())

    # Eval 03: LaTeX preflight
    p3 = run([sys.executable, str(SCRIPTS / "check_latex_preflight.py"),
              "--tex", str(SAMPLE / "manuscript.tex"), "--format", "json"])
    if p3.returncode == 0:
        d3 = json.loads(p3.stdout)
        ok3 = (
            "fig:arch-missing" in d3["undefined_refs"]
            and "fig:orphan-plot" in d3["unreferenced_labels"]
            and len(d3["draft_markers"]) >= 1
            and any(w["word"].lower() == "the" for w in d3["doubled_words"])
            and len(d3["float_issues"]) >= 1
        )
        check("Eval 03: check_latex_preflight.py", ok3, f"total_issues={d3['total_issues']}")
    else:
        check("Eval 03: check_latex_preflight.py", False, p3.stderr.strip())

    # Eval 04: Results to LaTeX table
    p4 = run([sys.executable, str(SCRIPTS / "results_to_latex_table.py"),
              "--csv", str(SAMPLE / "results.csv"), "--metric", "accuracy"])
    if p4.returncode == 0:
        out4 = p4.stdout
        ok4 = (
            "\\toprule" in out4
            and "\\bottomrule" in out4
            and "LiteDiagNet (Ours) & $\\mathbf{" in out4
            and "PatchTST-Fault & $\\underline{" in out4
        )
        check("Eval 04: results_to_latex_table.py", ok4, "booktabs + bold best + underline runner-up")
    else:
        check("Eval 04: results_to_latex_table.py", False, p4.stderr.strip())

    # Eval 05: Reproducibility audit
    p5 = run([sys.executable, str(SCRIPTS / "reproducibility_audit.py"),
              "--repo", str(SAMPLE), "--format", "json"])
    if p5.returncode == 0:
        d5 = json.loads(p5.stdout)
        ok5 = (
            len(d5["leakage_warnings"]) >= 1
            and len(d5["hardcoded_paths"]) >= 1
            and not d5["checks"]["seed_control_detected"]
            and d5["score"] < 50
        )
        check("Eval 05: reproducibility_audit.py", ok5, f"score={d5['score']}/100, leakage={len(d5['leakage_warnings'])}, paths={len(d5['hardcoded_paths'])}")
    else:
        check("Eval 05: reproducibility_audit.py", False, p5.stderr.strip())

    # Eval 06: Seed & environment snapshot
    p6 = run([sys.executable, str(SCRIPTS / "seed_env_snapshot.py"),
              "--seeds", "0,1,2", "--format", "json"])
    if p6.returncode == 0:
        d6 = json.loads(p6.stdout)
        ok6 = bool(d6.get("python_version")) and d6.get("experiment_seeds") == ["0", "1", "2"]
        check("Eval 06: seed_env_snapshot.py", ok6, f"python={d6.get('python_version')}")
    else:
        check("Eval 06: seed_env_snapshot.py", False, p6.stderr.strip())

    # Eval 07: All 14 SKILL.md structural integrity
    skill_files = sorted((KIT_ROOT / "skills").glob("*/SKILL.md"))
    bad_skills = []
    for sf in skill_files:
        txt = sf.read_text(encoding="utf-8")
        needed = ["---", "name:", "description:", "## Execution Protocol", "## Output Template", "## Anti-Hallucination & Quality Gates"]
        if not all(n in txt for n in needed):
            bad_skills.append(sf.parent.name)
    ok7 = len(skill_files) == 14 and not bad_skills
    check("Eval 07: 14 SKILL.md integrity", ok7, f"found={len(skill_files)}, invalid={len(bad_skills)}")

    # Eval 08: Multi-tool adapters + install.sh --dry-run
    dry_target = Path("/tmp/eval-dry-run-check-kit")
    if dry_target.exists():
        import shutil
        shutil.rmtree(dry_target)
    p8 = run(["bash", str(KIT_ROOT / "install.sh"), "--target", str(dry_target), "--tool", "all", "--dry-run"])
    mdc_files = list((KIT_ROOT / ".cursor" / "rules").glob("*.mdc"))
    rubric_files = list((KIT_ROOT / "rubrics").glob("*.md"))
    ok8 = (
        p8.returncode == 0
        and "[DRY-RUN]" in p8.stdout
        and not dry_target.exists()
        and (KIT_ROOT / "AGENTS.md").exists()
        and (KIT_ROOT / "CLAUDE.md").exists()
        and len(mdc_files) >= 4
        and len(rubric_files) == 4
    )
    check("Eval 08: adapters & install.sh --dry-run", ok8, f"mdc={len(mdc_files)}, rubrics={len(rubric_files)}")

    passed = sum(1 for _, ok, _ in results if ok)
    print(f"\nSummary: {passed}/{len(results)} eval checks passed.")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
