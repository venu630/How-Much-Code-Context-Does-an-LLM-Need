#!/usr/bin/env python3
"""
Stage 6: select exactly one representative mask per source program.

Priority, exactly as specified in the brief:
  1. the candidate must preserve all 11 categories after masking
     (candidates that break them are discarded outright)
  2. improve the If / For / While distribution
  3. improve the first_third / middle_third / last_third distribution
  4. deterministic tie-breaking

Method
------
Programs are processed in a FIXED sorted order (by source_id), and within each
program candidates are pre-sorted by a content hash. A greedy balancing rule
picks the candidate whose (node_type, position_bin) cells are currently least
populated, so the pool trends toward even thirds on both axes.

  score = node_tally[node_type] + position_tally[position_bin]
  choose min score; ties broken by sha256(source_id|node_type|start_line|end_line)

The procedure is fully deterministic and depends on NO model output, NO runtime
behaviour and NO filesystem traversal order. Seed 42 is recorded for provenance
although the hash tie-break means no randomness is actually consumed.
"""
from __future__ import annotations

import hashlib
import json
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pipeline_io import VerifiedJsonlWriter, write_text_verified  # noqa: E402

DS = Path("/ourdisk/hpc/synergy/research6302/dont_archive/dataset")
MAN = DS / "intermediate_manifests"
REPORTS = DS / "reports"
FIN = DS / "data" / "final_benchmark" / "new_5M_maskcovered_dataset"

IN = MAN / "stage05_mask_candidates.jsonl"
OUT = MAN / "stage06_selected_masks.jsonl"
SEED = 42
NODES = ["If", "For", "While"]
BINS = ["first_third", "middle_third", "last_third"]


def tie_key(r) -> str:
    raw = f"{r['source_id']}|{r['node_type']}|{r['start_line']}|{r['end_line']}"
    return hashlib.sha256(raw.encode()).hexdigest()


def main():
    start = time.time()

    by_prog = defaultdict(list)
    total_candidates = 0
    preserving = 0
    all_node = Counter()
    all_pos = Counter()

    with IN.open(encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            total_candidates += 1
            if not r["all11_visible_after_mask"]:
                continue
            preserving += 1
            all_node[r["node_type"]] += 1
            all_pos[r["mask_position_bin"]] += 1
            by_prog[r["source_id"]].append(r)

    programs_with_any = len({r for r in by_prog})
    node_tally = Counter()
    pos_tally = Counter()
    selected = []
    multi = Counter()

    # deterministic program order
    for sid in sorted(by_prog.keys()):
        cands = sorted(by_prog[sid], key=tie_key)
        multi[min(len(cands), 10)] += 1
        best = None
        best_score = None
        for c in cands:
            score = node_tally[c["node_type"]] + pos_tally[c["mask_position_bin"]]
            if best_score is None or score < best_score:
                best, best_score = c, score
        node_tally[best["node_type"]] += 1
        pos_tally[best["mask_position_bin"]] += 1
        selected.append(best)

    with VerifiedJsonlWriter(OUT, "stage06_selected_masks") as out:
        for r in selected:
            out.write({**r, "selection_method": "greedy_balance_then_sha256_tiebreak",
                       "selection_seed": SEED})
        checks = out.checks

    n = len(selected)
    rep = {
        "stage": 6,
        "programs_containing_candidates": len(by_prog),
        "total_candidates_enumerated": total_candidates,
        "candidates_preserving_all11": preserving,
        "candidates_discarded_not_preserving": total_candidates - preserving,
        "selected_masks": n,
        "selection_method": "greedy balance on (node_type, position_bin); "
                            "programs in sorted source_id order; ties broken by "
                            "sha256(source_id|node_type|start_line|end_line)",
        "random_seed": SEED,
        "randomness_consumed": False,
        "node_distribution_selected": {k: node_tally[k] for k in NODES},
        "position_distribution_selected": {k: pos_tally[k] for k in BINS},
        "node_distribution_candidate_pool": {k: all_node[k] for k in NODES},
        "position_distribution_candidate_pool": {k: all_pos[k] for k in BINS},
        "unique_problems": len({r["problem_id"] for r in selected}),
        "candidates_per_program_capped10": {str(k): v for k, v in sorted(multi.items())},
        "mask_line_count_histogram": {str(k): v for k, v in sorted(
            Counter(r["mask_line_count"] for r in selected).items())},
        "elapsed_seconds": round(time.time() - start, 1),
        "integrity_checks": checks,
    }
    write_text_verified(REPORTS / "stage06_mask_selection_report.json",
                        json.dumps(rep, indent=2) + "\n")

    L = []
    L.append("=" * 79); L.append("STAGE 6 - ONE MASK PER SOURCE PROGRAM"); L.append("=" * 79); L.append("")
    L.append("-" * 79); L.append("COUNTS"); L.append("-" * 79)
    L.append(f"  programs containing candidates            : {len(by_prog):>8,}")
    L.append(f"  total candidates enumerated (Stage 5)     : {total_candidates:>8,}")
    L.append(f"  candidates preserving all 11 categories   : {preserving:>8,}")
    L.append(f"  candidates discarded (break categories)   : {total_candidates-preserving:>8,}")
    L.append(f"  SELECTED MASKS (one per program)          : {n:>8,}")
    L.append(f"  unique problems represented               : {rep['unique_problems']:>8,}")
    L.append("")
    L.append("-" * 79); L.append("SELECTION METHOD"); L.append("-" * 79)
    L.append("  1. candidate must preserve all 11 categories after masking")
    L.append("  2. improve If / For / While distribution")
    L.append("  3. improve first / middle / last position distribution")
    L.append("  4. deterministic tie-breaking")
    L.append("")
    L.append("  Implemented as a greedy balancing pass:")
    L.append("    score = node_tally[node_type] + position_tally[position_bin]")
    L.append("    lowest score wins; ties broken by")
    L.append("    sha256(source_id|node_type|start_line|end_line)")
    L.append("")
    L.append(f"  random seed        : {SEED}")
    L.append(f"  randomness consumed: {rep['randomness_consumed']} (hash tie-break is total)")
    L.append("  program order      : sorted by source_id (not filesystem order)")
    L.append("  model performance  : NOT consulted at any point")
    L.append("")
    L.append("-" * 79); L.append("NODE TYPE DISTRIBUTION"); L.append("-" * 79)
    L.append(f"  {'':<8}{'CANDIDATE POOL':>24}{'SELECTED':>24}")
    for k in NODES:
        a = all_node[k]; b = node_tally[k]
        L.append(f"  {k:<8}{a:>12,} {100*a/preserving:>6.2f} %{b:>14,} {100*b/n:>6.2f} %")
    L.append(f"  {'Total':<8}{preserving:>12,} {100.0:>6.2f} %{n:>14,} {100.0:>6.2f} %")
    L.append("")
    L.append("-" * 79); L.append("MASK POSITION DISTRIBUTION"); L.append("-" * 79)
    L.append(f"  {'':<14}{'CANDIDATE POOL':>24}{'SELECTED':>24}")
    for k in BINS:
        a = all_pos[k]; b = pos_tally[k]
        L.append(f"  {k:<14}{a:>12,} {100*a/preserving:>6.2f} %{b:>14,} {100*b/n:>6.2f} %")
    L.append(f"  {'Total':<14}{preserving:>12,} {100.0:>6.2f} %{n:>14,} {100.0:>6.2f} %")
    L.append("")
    L.append("  Balancing is limited by supply: a program offering only last_third")
    L.append("  candidates can contribute only a last_third mask. No task is")
    L.append("  duplicated and no correctness requirement is relaxed to force balance.")
    L.append("")
    L.append("-" * 79); L.append("MASK LINE COUNT OF SELECTED MASKS"); L.append("-" * 79)
    for k, v in rep["mask_line_count_histogram"].items():
        L.append(f"    {k:>3} lines : {v:>6,}  ({100*v/n:5.2f} %)")
    L.append("")
    L.append("-" * 79); L.append("OUTPUT INTEGRITY"); L.append("-" * 79)
    for c in checks:
        L.append(f"  {c['label']:<42} rows={c['rows_written']:>7,} "
                 f"bad={c['unparseable_lines']} nul={c['nul_bytes']} ok={c['integrity_ok']}")
    L.append(f"  elapsed: {rep['elapsed_seconds']} s")
    L.append("=" * 79)
    txt = "\n".join(L) + "\n"
    write_text_verified(REPORTS / "mask_selection_report.txt", txt)
    write_text_verified(FIN / "reports" / "mask_selection_report.txt", txt)

    print("\n[done]")
    print(json.dumps({k: v for k, v in rep.items() if k != "integrity_checks"}, indent=2))


if __name__ == "__main__":
    main()
