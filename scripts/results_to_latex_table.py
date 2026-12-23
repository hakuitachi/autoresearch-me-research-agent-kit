#!/usr/bin/env python3
"""results_to_latex_table.py — Convert multi-seed experiment CSV into a publication-grade
booktabs LaTeX table (mean ± std, bold best, underline runner-up).

Pure Python 3 standard library. Part of Reviewer-Grade AI Research Agent Kit v1.0.1.
"""
from __future__ import annotations

import argparse
import csv
import statistics
import sys
from collections import defaultdict
from pathlib import Path
from typing import Dict, List, Tuple


def format_cell(mean: float, std: float, decimals: int, rank: int) -> str:
    core = f"{mean:.{decimals}f} \\pm {std:.{decimals}f}"
    if rank == 1:
        return "$\\mathbf{" + core + "}$"
    if rank == 2:
        return "$\\underline{" + core + "}$"
    return "$" + core + "$"


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate a booktabs LaTeX table from multi-seed CSV results.")
    parser.add_argument("--csv", required=True, help="Path to CSV with columns: dataset, method, seed, <metric>")
    parser.add_argument("--metric", required=True, help="Numeric metric column name to aggregate")
    parser.add_argument("--dataset-col", default="dataset", help="Dataset column name (default: dataset)")
    parser.add_argument("--method-col", default="method", help="Method column name (default: method)")
    parser.add_argument("--lower-is-better", action="store_true", help="Rank lower metric values as better (e.g., RMSE/MAE)")
    parser.add_argument("--decimals", type=int, default=2, help="Decimal places (default: 2)")
    parser.add_argument("--caption", default="Experimental comparison (mean $\\pm$ std across seeds). Best in \\textbf{bold}, second-best \\underline{underlined}.", help="LaTeX caption")
    parser.add_argument("--label", default="tab:main-results", help="LaTeX label")
    args = parser.parse_args()

    csv_path = Path(args.csv)
    if not csv_path.exists():
        print(f"Error: CSV file not found: {csv_path}", file=sys.stderr)
        return 2

    grouped: Dict[Tuple[str, str], List[float]] = defaultdict(list)
    datasets: List[str] = []
    methods: List[str] = []

    with csv_path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames or args.metric not in reader.fieldnames:
            print(f"Error: metric column '{args.metric}' not found in {reader.fieldnames}", file=sys.stderr)
            return 2
        for row in reader:
            ds = row[args.dataset_col].strip()
            mt = row[args.method_col].strip()
            val = float(row[args.metric])
            if ds not in datasets:
                datasets.append(ds)
            if mt not in methods:
                methods.append(mt)
            grouped[(ds, mt)].append(val)

    stats: Dict[Tuple[str, str], Tuple[float, float]] = {}
    ranks: Dict[Tuple[str, str], int] = {}
    for ds in datasets:
        ds_means = []
        for mt in methods:
            vals = grouped.get((ds, mt), [])
            if not vals:
                continue
            mu = statistics.mean(vals)
            sd = statistics.stdev(vals) if len(vals) > 1 else 0.0
            stats[(ds, mt)] = (mu, sd)
            ds_means.append((mt, mu))
        ds_means.sort(key=lambda x: x[1], reverse=not args.lower_is_better)
        for idx, (mt, _) in enumerate(ds_means, start=1):
            ranks[(ds, mt)] = idx

    direction = "$\\downarrow$" if args.lower_is_better else "$\\uparrow$"
    col_spec = "l" + "c" * len(datasets)
    header_cols = " & ".join(f"{ds} ({direction})" for ds in datasets)

    lines = [
        "\\begin{table}[t]",
        "\\centering",
        f"\\caption{{{args.caption}}}",
        f"\\label{{{args.label}}}",
        f"\\begin{{tabular}}{{{col_spec}}}",
        "\\toprule",
        f"Method & {header_cols} \\\\",
        "\\midrule",
    ]
    for mt in methods:
        cells = []
        for ds in datasets:
            if (ds, mt) in stats:
                mu, sd = stats[(ds, mt)]
                cells.append(format_cell(mu, sd, args.decimals, ranks[(ds, mt)]))
            else:
                cells.append("--")
        lines.append(f"{mt} & {' & '.join(cells)} \\\\")
    lines.extend([
        "\\bottomrule",
        "\\end{tabular}",
        "\\end{table}",
    ])
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
