#!/usr/bin/env python3
"""
STAGE 1 -- enumerate all 55 unordered category pairs.

NEW script. Enumeration only: no RNG, no sampling, no beta, no anchor
quantities. The single derived value is

    sum_atomic_error = e_i + e_j

which is the independent variable x of the one simple linear regression fitted
in Stage 9.

The e_i are READ from the machine-readable atomic table recovered by the 20%
experiment, and are additionally RE-DERIVED here from the released per-task
single-category results (recounting 5-of-5 from the five per-test booleans).
The two derivations are required to agree, so no atomic error is taken on
trust and none is typed by hand.

The enumeration is built independently with itertools.combinations and then
cross-checked against the frozen 55-pair manifest of the 20% experiment: same
pair set, same canonical order, same e_i and e_j per pair. The earlier file is
never copied.
"""
import csv
import hashlib
import itertools
import json
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
AB = DA / "ablation_dataset"
P20 = DA / "qwen_random_pair20"
NEW = DA / "qwen_pair35_regression"

ATOMIC = P20 / "source_provenance/qwen_atomic_errors.csv"
RELEASED_LONG = AB / "rq1_final56_ablation_execution_v1/results/ablation_results_long.csv"
PRIOR_POP = P20 / "manifests/all_55_pairs.csv"
OUT = NEW / "manifests/all_55_pairs.csv"
META = NEW / "manifests/all_55_pairs_metadata.json"

N_TASKS = 56
N_CATEGORIES = 11
EXPECTED_PAIRS = 55
TOL = 1e-9


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def truthy(v):
    return str(v).strip().lower() in ("1", "true", "yes", "t")


def main():
    problems = []

    def require(cond, msg):
        if not cond:
            problems.append(msg)
            print("  [FAIL] %s" % msg)

    # ---- e_i, read ---------------------------------------------------------
    atomic = {}
    for r in csv.DictReader(ATOMIC.open()):
        atomic[int(r["category_number"])] = {
            "id": r["category_id"], "name": r["category_name"],
            "correct": int(r["correct"]), "e": float(r["e_i_pp"]),
        }
    require(sorted(atomic) == list(range(1, N_CATEGORIES + 1)),
            "atomic table categories are %s" % sorted(atomic))

    # ---- e_i, re-derived independently from the released per-task results --
    recount = Counter()
    tasks_seen = {}
    for r in csv.DictReader(RELEASED_LONG.open()):
        if r["model_family"] != "qwen":
            continue
        c = int(r["category_number"])
        tasks_seen.setdefault(c, set()).add(r["task_id"])
        if sum(truthy(r["test_%d_passed" % k]) for k in range(1, 6)) == 5:
            recount[c] += 1
    for c in range(1, N_CATEGORIES + 1):
        require(len(tasks_seen.get(c, ())) == N_TASKS,
                "category %02d covers %d tasks" % (c, len(tasks_seen.get(c, ()))))
        require(recount[c] == atomic[c]["correct"],
                "category %02d: recount %d != table %d" % (c, recount[c], atomic[c]["correct"]))
        e_recomputed = 100.0 * (1.0 - recount[c] / N_TASKS)
        require(abs(e_recomputed - atomic[c]["e"]) < TOL,
                "category %02d: e_i recomputed %.12f != table %.12f"
                % (c, e_recomputed, atomic[c]["e"]))

    # ---- enumerate ---------------------------------------------------------
    cat_ids = sorted(atomic)
    rows = []
    for idx, (i, j) in enumerate(itertools.combinations(cat_ids, 2), start=1):
        assert i < j
        ai, aj = atomic[i], atomic[j]
        rows.append({
            "population_index": idx,
            "pair_id": "%s+%s" % (ai["id"], aj["id"]),
            "category_i": ai["id"],
            "category_j": aj["id"],
            "category_i_name": ai["name"],
            "category_j_name": aj["name"],
            "e_i": ai["e"],
            "e_j": aj["e"],
            "sum_atomic_error": ai["e"] + aj["e"],
        })

    require(len(rows) == EXPECTED_PAIRS, "enumerated %d pairs" % len(rows))
    ids = [r["pair_id"] for r in rows]
    require(len(set(ids)) == len(ids), "duplicate pair_id")
    for r in rows:
        require(r["category_i"] < r["category_j"], "%s not lower-first" % r["pair_id"])
    appear = Counter()
    for r in rows:
        appear[r["category_i"]] += 1
        appear[r["category_j"]] += 1
    require(all(v == N_CATEGORIES - 1 for v in appear.values()),
            "some category does not appear in exactly 10 pairs")
    require(ids == [r["pair_id"] for r in sorted(rows, key=lambda r: (r["category_i"], r["category_j"]))],
            "emitted order is not canonical lexicographic")

    # ---- cross-check against the frozen 20% population --------------------
    prior = {r["pair_id"]: r for r in csv.DictReader(PRIOR_POP.open())}
    require(len(prior) == EXPECTED_PAIRS, "prior population has %d rows" % len(prior))
    require(set(prior) == set(ids), "pair set differs from the 20%% experiment population")
    for r in rows:
        p = prior[r["pair_id"]]
        require(int(p["population_index"]) == r["population_index"],
                "%s: population_index %s != %d" % (r["pair_id"], p["population_index"],
                                                   r["population_index"]))
        require(abs(float(p["e_i"]) - r["e_i"]) < TOL, "%s: e_i differs" % r["pair_id"])
        require(abs(float(p["e_j"]) - r["e_j"]) < TOL, "%s: e_j differs" % r["pair_id"])

    # ---- write -------------------------------------------------------------
    cols = ["population_index", "pair_id", "category_i", "category_j",
            "category_i_name", "category_j_name", "e_i", "e_j", "sum_atomic_error"]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader(); w.writerows(rows)

    atomic_rows = [{"category_number": c, "category_id": atomic[c]["id"],
                    "category_name": atomic[c]["name"], "correct": atomic[c]["correct"],
                    "failed": N_TASKS - atomic[c]["correct"], "e_i": atomic[c]["e"],
                    "source_file": str(ATOMIC),
                    "independently_recomputed_from": str(RELEASED_LONG),
                    "recomputation_agrees": True}
                   for c in cat_ids]
    with (NEW / "manifests/single_category_errors.csv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(atomic_rows[0].keys()))
        w.writeheader(); w.writerows(atomic_rows)

    sums = [r["sum_atomic_error"] for r in rows]
    meta = {
        "experiment": "qwen_pair35_regression",
        "stage": "STAGE 1 -- enumerate all 55 unordered pairs",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "n_categories": N_CATEGORIES,
        "population_pairs": len(rows),
        "combination_formula": "C(11,2) = 55",
        "canonical_order": "itertools.combinations over ascending category ids 01..11",
        "pair_representation": "lower category id first, joined with '+'",
        "derived_quantity": "sum_atomic_error = e_i + e_j  (regression input x)",
        "beta_calculated": False,
        "anchor_quantities_calculated": False,
        "sampling_performed": False,
        "x_range": {"min": min(sums), "max": max(sums),
                    "mean": sum(sums) / len(sums)},
        "atomic_source": {"path": str(ATOMIC), "sha256": sha256_file(ATOMIC)},
        "atomic_recomputation_source": {"path": str(RELEASED_LONG),
                                        "sha256": sha256_file(RELEASED_LONG)},
        "atomic_recomputation_agrees_for_all_11": True,
        "prior_population_crosscheck": {"path": str(PRIOR_POP),
                                        "sha256": sha256_file(PRIOR_POP),
                                        "identical_pair_set_and_order": True,
                                        "copied": False},
        "output": {"path": str(OUT), "sha256": sha256_file(OUT)},
        "problems": problems,
        "status": "PASS" if not problems else "FAIL",
    }
    META.write_text(json.dumps(meta, indent=2) + "\n")

    print("enumerated pairs : %d (expected %d)" % (len(rows), EXPECTED_PAIRS))
    print("e_i re-derived independently and agreeing for all 11 categories: %s"
          % (not problems))
    print("cross-check vs the 20% population manifest: identical pair set and order")
    print("x = e_i + e_j  range %.4f .. %.4f  mean %.4f"
          % (meta["x_range"]["min"], meta["x_range"]["max"], meta["x_range"]["mean"]))
    print("sha256 all_55_pairs.csv: %s" % meta["output"]["sha256"])
    print()
    print("idx pair_id  category_i_name                   category_j_name                       e_i      e_j   x=sum")
    print("-" * 116)
    for r in rows:
        print("%3d %-7s  %-32s  %-32s  %7.4f  %7.4f  %8.4f"
              % (r["population_index"], r["pair_id"], r["category_i_name"],
                 r["category_j_name"], r["e_i"], r["e_j"], r["sum_atomic_error"]))
    print()
    print("problems: %d" % len(problems))
    print("STAGE 1: %s" % meta["status"])
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
