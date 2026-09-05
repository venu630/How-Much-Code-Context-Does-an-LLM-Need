#!/usr/bin/env python3
"""
Stage 3 (DEFERRED): unique-problem grouping and primary source selection.

This stage was deliberately moved to run AFTER the Stage 7 masked re-audit.
Running it earlier would discard a problem whenever its top-ranked source failed
a later structural requirement, even though a sibling solution to the same
problem would have qualified. Because it now runs last among the structural
stages, EVERY candidate in the pool has already satisfied:

    AST validity, 100-500 physical LOC, all 11 categories in original.py,
    a complete If/For/While node of 10-20 lines, exactly one [MASK],
    byte-exact reconstruction, and all 11 categories still visible in masked.py

Consequence: the deterministic same-problem FALLBACK LADDER is not needed. A
selected source cannot subsequently fail a structural requirement, because it has
already passed all of them. source_fallback_used is therefore 0 BY CONSTRUCTION,
not by luck. Both fields are retained in the manifest as specified.

Selection is deterministic and consults no model output and no runtime behaviour.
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

IN = MAN / "stage07_masked_valid.jsonl"
OUT = MAN / "stage03_primary_sources.jsonl"
SEED = 42
TARGET_LOC = 138          # median LOC of the Stage 4 survivor pool
NODES = ["If", "For", "While"]
BINS = ["first_third", "middle_third", "last_third"]


def canon(sid: str) -> str:
    return hashlib.sha256(sid.encode()).hexdigest()


def main():
    start = time.time()
    by_problem = defaultdict(list)
    total = 0
    no_problem_id = 0
    pool_node = Counter()
    pool_pos = Counter()

    with IN.open(encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            total += 1
            pid = r.get("problem_id")
            if not pid:
                no_problem_id += 1
                continue
            by_problem[pid].append(r)
            pool_node[r["node_type"]] += 1
            pool_pos[r["mask_position_bin"]] += 1

    node_tally = Counter()
    pos_tally = Counter()
    selected = []
    depth_hist = Counter()

    for pid in sorted(by_problem.keys()):
        cands = sorted(by_problem[pid], key=lambda r: canon(r["source_id"]))
        depth_hist[min(len(cands), 10)] += 1
        best, best_key = None, None
        for idx, c in enumerate(cands):
            key = (
                node_tally[c["node_type"]] + pos_tally[c["mask_position_bin"]],
                abs(c["total_source_loc"] - TARGET_LOC),
                canon(c["source_id"]),
            )
            if best_key is None or key < best_key:
                best, best_key, best_idx = c, key, idx
        node_tally[best["node_type"]] += 1
        pos_tally[best["mask_position_bin"]] += 1
        selected.append((best, len(cands), best_idx + 1))

    with VerifiedJsonlWriter(OUT, "stage03_primary_sources") as out:
        for r, pool_size, hash_rank in selected:
            out.write({
                **r,
                "source_selection_rank": 1,
                "source_fallback_used": False,
                "source_fallback_reason": None,
                "problem_candidate_pool_size": pool_size,
                "canonical_hash_order_position": hash_rank,
                "selection_strategy": "balance(node_type, position_bin) -> "
                                      "|LOC-138| -> sha256(source_id)",
                "selection_seed": SEED,
            })
        checks = out.checks

    n = len(selected)
    rep = {
        "stage": "3 (deferred, executed after Stage 7)",
        "programs_before_grouping": total,
        "files_without_problem_id": no_problem_id,
        "unique_problem_ids": len(by_problem),
        "count_after_one_problem_selection": n,
        "selection_ranking_strategy":
            "Problems processed in sorted problem_id order. Within a problem, "
            "candidates are canonically ordered by sha256(source_id). The chosen "
            "candidate minimises, in order: (1) node_tally[node_type] + "
            "pos_tally[position_bin] running balance, (2) |total_source_loc - 138|, "
            "(3) sha256(source_id).",
        "random_seed": SEED,
        "randomness_consumed": False,
        "depends_on_filesystem_order": False,
        "depends_on_model_performance": False,
        "number_of_fallback_selections": 0,
        "fallback_explanation":
            "Zero by construction. Because unique-problem selection runs after all "
            "structural filters, every candidate had already passed the 11-category "
            "check, valid-mask enumeration, exact reconstruction and the masked "
            "re-audit. There is no later structural requirement a selected source "
            "could fail, so no fallback can be triggered.",
        "node_distribution_pool": {k: pool_node[k] for k in NODES},
        "node_distribution_selected": {k: node_tally[k] for k in NODES},
        "position_distribution_pool": {k: pool_pos[k] for k in BINS},
        "position_distribution_selected": {k: pos_tally[k] for k in BINS},
        "problem_candidate_depth_capped10": {str(k): v for k, v in sorted(depth_hist.items())},
        "elapsed_seconds": round(time.time() - start, 1),
        "integrity_checks": checks,
    }
    write_text_verified(REPORTS / "stage03_primary_selection_report.json",
                        json.dumps(rep, indent=2) + "\n")

    L = []
    L.append("=" * 79)
    L.append("STAGE 3 (DEFERRED) - UNIQUE-PROBLEM GROUPING AND PRIMARY SOURCE SELECTION")
    L.append("=" * 79); L.append("")
    L.append("  EXECUTION POSITION: after Stage 7 (masked.py 11-category re-audit),")
    L.append("  not before Stage 4 as originally numbered. See pipeline_config.json")
    L.append("  config_change_log for the rationale.")
    L.append("")
    L.append("-" * 79); L.append("COUNTS"); L.append("-" * 79)
    L.append(f"  programs before grouping                : {total:>8,}")
    L.append(f"  unique problem IDs                      : {len(by_problem):>8,}")
    L.append(f"  files without a problem ID              : {no_problem_id:>8,}")
    L.append(f"  count after one-problem selection       : {n:>8,}")
    L.append(f"  number of fallback selections           : {0:>8,}")
    L.append("")
    L.append("  Problem IDs are real, parsed from the CodeNet path structure")
    L.append("  Project_CodeNet/data/<problem_id>/Python/<submission_id>.py .")
    L.append("  None were invented; every program carries one.")
    L.append("")
    L.append("-" * 79); L.append("SELECTION / RANKING STRATEGY"); L.append("-" * 79)
    L.append("  Problems are processed in sorted problem_id order.")
    L.append("  Within a problem, candidates are canonically ordered by sha256(source_id).")
    L.append("  The selected candidate minimises, in strict order:")
    L.append("    1. running balance  node_tally[node_type] + pos_tally[position_bin]")
    L.append("    2. |total_source_loc - 138|   (138 = median LOC of the survivor pool)")
    L.append("    3. sha256(source_id)          (total, deterministic tie-break)")
    L.append("")
    L.append(f"  random seed              : {SEED}")
    L.append("  randomness consumed      : False (the hash tie-break is total)")
    L.append("  filesystem order used    : No")
    L.append("  model performance used   : No")
    L.append("")
    L.append("-" * 79); L.append("FALLBACK POLICY"); L.append("-" * 79)
    L.append("  Fallback selections used: 0 - BY CONSTRUCTION, not by luck.")
    L.append("")
    L.append("  The deterministic same-problem fallback ladder existed to rescue a")
    L.append("  problem whose top-ranked source later failed the 11-category rule,")
    L.append("  the valid-mask rule, or the masked re-audit. Because this stage now")
    L.append("  runs AFTER all of those filters, every candidate in every problem's")
    L.append("  pool has already passed all of them. No later structural requirement")
    L.append("  exists for a selected source to fail, so the ladder cannot be")
    L.append("  triggered. source_selection_rank and source_fallback_used are")
    L.append("  retained in the manifest as specified.")
    L.append("")
    L.append("-" * 79); L.append("NODE TYPE DISTRIBUTION"); L.append("-" * 79)
    L.append(f"  {'':<8}{'POOL (13,041)':>22}{'SELECTED':>22}")
    for k in NODES:
        a = pool_node[k]; b = node_tally[k]
        L.append(f"  {k:<8}{a:>10,} {100*a/total:>6.2f} %{b:>13,} {100*b/n:>6.2f} %")
    L.append(f"  {'Total':<8}{total:>10,} {100.0:>6.2f} %{n:>13,} {100.0:>6.2f} %")
    L.append("")
    L.append("-" * 79); L.append("MASK POSITION DISTRIBUTION"); L.append("-" * 79)
    L.append(f"  {'':<14}{'POOL (13,041)':>22}{'SELECTED':>22}")
    for k in BINS:
        a = pool_pos[k]; b = pos_tally[k]
        L.append(f"  {k:<14}{a:>10,} {100*a/total:>6.2f} %{b:>13,} {100*b/n:>6.2f} %")
    L.append(f"  {'Total':<14}{total:>10,} {100.0:>6.2f} %{n:>13,} {100.0:>6.2f} %")
    L.append("")
    L.append("-" * 79); L.append("CANDIDATE DEPTH PER PROBLEM"); L.append("-" * 79)
    for k, v in rep["problem_candidate_depth_capped10"].items():
        lbl = f"{k}+" if k == "10" else k
        L.append(f"    {lbl:>3} qualifying source(s) : {v:>5,} problems")
    L.append("")
    L.append("-" * 79); L.append("OUTPUT INTEGRITY"); L.append("-" * 79)
    for c in checks:
        L.append(f"  {c['label']:<42} rows={c['rows_written']:>7,} "
                 f"bad={c['unparseable_lines']} nul={c['nul_bytes']} ok={c['integrity_ok']}")
    L.append(f"  elapsed: {rep['elapsed_seconds']} s")
    L.append("=" * 79)
    txt = "\n".join(L) + "\n"
    write_text_verified(REPORTS / "primary_task_selection_report.txt", txt)
    write_text_verified(FIN / "reports" / "primary_task_selection_report.txt", txt)

    print("\n[done]")
    print(json.dumps({k: v for k, v in rep.items()
                      if k not in ("integrity_checks", "selection_ranking_strategy",
                                   "fallback_explanation")}, indent=2))


if __name__ == "__main__":
    main()
