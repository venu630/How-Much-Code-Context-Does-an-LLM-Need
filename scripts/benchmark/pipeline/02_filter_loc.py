#!/usr/bin/env python3
"""
Stage 2: LOC filtering.

Keep AST-valid programs whose PHYSICAL source length satisfies
    100 <= physical_LOC <= 700
where physical LOC = total source lines, including code, comments and blank
lines. This is the `raw_loc` field computed in Stage 1 as len(code.splitlines()).

Input : intermediate_manifests/stage01_ast_valid.jsonl
Output: intermediate_manifests/stage02_loc_filtered.jsonl
No source program is read or modified in this stage; it operates on the manifest.
"""
from __future__ import annotations

import json
import sys
import time
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pipeline_io import VerifiedJsonlWriter, write_text_verified  # noqa: E402

DS = Path("/ourdisk/hpc/synergy/research6302/dont_archive/dataset")
MAN = DS / "intermediate_manifests"
REPORTS = DS / "reports"
FIN = DS / "data" / "final_benchmark" / "new_5M_maskcovered_dataset"

LOC_MIN = 100
LOC_MAX = 500

IN_PATH = MAN / "stage01_ast_valid.jsonl"
OUT_PATH = MAN / "stage02_loc_filtered.jsonl"


def main() -> None:
    start = time.time()
    total_in = 0
    kept = 0
    below = 0
    above = 0
    band = Counter()
    problems_in = set()
    problems_kept = set()
    kept_locs = []
    provenance = Counter()

    with VerifiedJsonlWriter(OUT_PATH, "stage02_loc_filtered") as out:
        with IN_PATH.open("r", encoding="utf-8") as f:
            for line in f:
                row = json.loads(line)
                total_in += 1
                if row["problem_id"]:
                    problems_in.add(row["problem_id"])
                loc = row["raw_loc"]
                if loc < LOC_MIN:
                    below += 1
                elif loc > LOC_MAX:
                    above += 1
                else:
                    kept += 1
                    kept_locs.append(loc)
                    provenance[row.get("provenance", "?")] += 1
                    if row["problem_id"]:
                        problems_kept.add(row["problem_id"])
                    b = ("100-149" if loc < 150 else "150-199" if loc < 200 else
                         "200-299" if loc < 300 else "300-399" if loc < 400 else
                         "400-499" if loc < 500 else "500")
                    band[b] += 1
                    out.write(row)
                if total_in % 500_000 == 0:
                    print(f"[progress] read {total_in:,} kept {kept:,}", flush=True)
        checks = out.checks

    kept_locs.sort()

    def pct(n, d):
        return round(100.0 * n / d, 4) if d else None

    report = {
        "stage": 2,
        "filter": f"{LOC_MIN} <= physical_LOC <= {LOC_MAX}",
        "loc_definition": "physical source lines incl. code, comments, blank lines "
                          "(raw_loc = len(code.splitlines()))",
        "count_before_loc_filter": total_in,
        "count_after_loc_filter": kept,
        "count_below_min": below,
        "count_above_max": above,
        "percent_retained": pct(kept, total_in),
        "removed_total": total_in - kept,
        "loc_band_distribution_of_kept": dict(band),
        "kept_loc_min": kept_locs[0] if kept_locs else None,
        "kept_loc_max": kept_locs[-1] if kept_locs else None,
        "kept_loc_median": kept_locs[len(kept_locs)//2] if kept_locs else None,
        "kept_loc_mean": round(sum(kept_locs)/len(kept_locs), 2) if kept_locs else None,
        "unique_problem_ids_before": len(problems_in),
        "unique_problem_ids_after": len(problems_kept),
        "kept_by_provenance": dict(provenance),
        "elapsed_seconds": round(time.time() - start, 1),
        "integrity_checks": checks,
        "input": str(IN_PATH),
        "output": str(OUT_PATH),
    }
    write_text_verified(REPORTS / "stage02_loc_filter_report.json",
                        json.dumps(report, indent=2) + "\n")

    L = []
    L.append("=" * 79)
    L.append("STAGE 2 - LOC FILTER REPORT")
    L.append("=" * 79)
    L.append("")
    L.append(f"Rule : {report['filter']}  (inclusive)")
    L.append(f"LOC  : {report['loc_definition']}")
    L.append("")
    L.append("-" * 79)
    L.append("COUNTS")
    L.append("-" * 79)
    L.append(f"  count BEFORE LOC filtering (AST-valid) : {total_in:>10,}")
    L.append(f"  count AFTER  LOC filtering             : {kept:>10,}")
    L.append(f"  removed                                : {total_in-kept:>10,}")
    L.append(f"  percentage retained                    : {report['percent_retained']:>10} %")
    L.append("")
    L.append(f"  count BELOW {LOC_MIN} lines                  : {below:>10,}  "
             f"({pct(below,total_in)} %)")
    L.append(f"  count ABOVE {LOC_MAX} lines                  : {above:>10,}  "
             f"({pct(above,total_in)} %)")
    L.append("")
    L.append("-" * 79)
    L.append("LOC DISTRIBUTION OF RETAINED PROGRAMS")
    L.append("-" * 79)
    for k in ["100-149", "150-199", "200-299", "300-399", "400-499", "500"]:
        v = band.get(k, 0)
        L.append(f"    {k:10s} {v:>8,}  ({pct(v,kept) if kept else 0:6} %)")
    L.append("")
    L.append(f"    min {report['kept_loc_min']}   median {report['kept_loc_median']}   "
             f"mean {report['kept_loc_mean']}   max {report['kept_loc_max']}")
    L.append("")
    L.append("-" * 79)
    L.append("PROBLEM COVERAGE")
    L.append("-" * 79)
    L.append(f"  unique problem IDs before : {len(problems_in):>8,}")
    L.append(f"  unique problem IDs after  : {len(problems_kept):>8,}")
    L.append("")
    L.append("  This is the hard ceiling on final benchmark size, because Stage 3")
    L.append("  admits at most one source program per problem.")
    L.append("")
    L.append("-" * 79)
    L.append("PROVENANCE OF RETAINED ROWS")
    L.append("-" * 79)
    for k, v in sorted(provenance.items()):
        L.append(f"  {k:20s} {v:>8,}")
    L.append("")
    L.append("-" * 79)
    L.append("OUTPUT INTEGRITY")
    L.append("-" * 79)
    for c in checks:
        L.append(f"  {c['label']:32s} rows={c['rows_written']:,} "
                 f"unparseable={c['unparseable_lines']} nul={c['nul_bytes']} "
                 f"ok={c['integrity_ok']}")
    L.append(f"  sha256 : {checks[-1]['sha256']}")
    L.append("")
    L.append("No source program was read or modified in this stage.")
    L.append("=" * 79)
    txt = "\n".join(L) + "\n"
    write_text_verified(REPORTS / "loc_filter_report.txt", txt)
    write_text_verified(FIN / "reports" / "loc_filter_report.txt", txt)

    print("\n[done]")
    print(json.dumps({k: v for k, v in report.items()
                      if k not in ("integrity_checks",)}, indent=2))


if __name__ == "__main__":
    main()
