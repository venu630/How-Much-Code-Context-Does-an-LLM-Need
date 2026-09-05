#!/usr/bin/env python3
"""
STAGE 3 -- draw and freeze 8 additional pairs.

NEW script. This is the ONLY file in the experiment that calls an RNG.

THE DRAW, exactly as specified:

    rng = random.Random(42)
    new_8 = rng.sample(sorted(remaining_44_pairs), 8)

  remaining_44 = the 55-pair population MINUS the 11 already measured. The
  population is passed through sorted(), so the draw depends on the sorted
  pair-id list and nothing else. stdlib random.Random only -- not the
  module-level random (whose global state any import can perturb), not
  numpy.random, not pandas.sample, not shuffle-then-slice.

  Note that the previous experiment also used seed 42, but drew from a
  55-element population; drawing 8 from a 44-element population is a different
  call, so the two samples are unrelated by construction. The script asserts
  that the new 8 are disjoint from the previous 11 rather than relying on that
  reasoning.

REPRODUCIBILITY. The draw is repeated from three independently constructed
Random(42) instances and required to be identical, and a Random(43) draw is
required to DIFFER, so a seed-independent code path cannot pass unnoticed.

NO RESAMPLING. The script refuses to overwrite an existing frozen sample, so it
cannot silently redraw once results exist.

No dataset is constructed and no model is called.
"""
import csv
import hashlib
import json
import random
import sys
from datetime import datetime, timezone
from pathlib import Path

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
NEW = DA / "qwen_pair35_regression"

POP = NEW / "manifests/all_55_pairs.csv"
POP_META = NEW / "manifests/all_55_pairs_metadata.json"
PREV = NEW / "analysis/previous_11_actual_pair_errors.csv"
OUT8 = NEW / "manifests/new_8_pairs_seed42.csv"
OUT19 = NEW / "manifests/final_19_measured_pairs.csv"
CFG = NEW / "configs/pair_sampling_config.json"
META = NEW / "manifests/new_8_pairs_seed42_metadata.json"

SEED = 42
N_POP = 55
N_PREV = 11
N_REMAIN = 44
N_NEW = 8
N_FINAL = 19


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def draw(remaining, seed, k):
    """The single canonical draw. Nothing else in the experiment calls an RNG."""
    rng = random.Random(seed)
    return rng.sample(sorted(remaining), k)


def main():
    problems = []

    def require(cond, msg):
        if not cond:
            problems.append(msg)
            print("  [FAIL] %s" % msg)

    # ---- guard: never redraw over an existing frozen sample ----------------
    if OUT8.exists():
        print("STOP: %s already exists (sha256 %s)." % (OUT8, sha256_file(OUT8)))
        print("A frozen sample must never be silently redrawn. Ask before changing it.")
        return 2

    # ---- verify the population is the one Stage 1 froze --------------------
    recorded = json.load(POP_META.open())["output"]["sha256"]
    actual = sha256_file(POP)
    require(recorded == actual,
            "population manifest changed since Stage 1: recorded=%s actual=%s" % (recorded, actual))

    pop = {r["pair_id"]: r for r in csv.DictReader(POP.open())}
    require(len(pop) == N_POP, "population has %d rows" % len(pop))

    prev = list(csv.DictReader(PREV.open()))
    prev_ids = {r["pair_id"] for r in prev}
    require(len(prev) == N_PREV and len(prev_ids) == N_PREV,
            "previous measured pairs: %d rows / %d unique" % (len(prev), len(prev_ids)))
    require(prev_ids <= set(pop), "previous pairs are not a subset of the population")

    remaining = set(pop) - prev_ids
    require(len(remaining) == N_REMAIN,
            "remaining population is %d, expected %d" % (len(remaining), N_REMAIN))
    if problems:
        print("STOP before drawing.")
        return 1

    # ---- the draw ----------------------------------------------------------
    new8 = draw(remaining, SEED, N_NEW)

    # ---- reproducibility / seed-sensitivity evidence ----------------------
    rep_a = draw(remaining, SEED, N_NEW)
    rep_b = draw(set(remaining), SEED, N_NEW)
    deterministic = (new8 == rep_a == rep_b)
    require(deterministic, "draw is not deterministic across fresh Random(42) instances")
    other = draw(remaining, 43, N_NEW)
    seed_sensitive = (other != new8)
    require(seed_sensitive, "Random(43) produced the same sample as Random(42)")

    # ---- sample integrity --------------------------------------------------
    require(len(new8) == N_NEW, "drew %d pairs" % len(new8))
    require(len(set(new8)) == len(new8), "sample contains a duplicate (not without replacement)")
    require(set(new8) <= remaining, "sample contains a pair outside the remaining 44")
    overlap = set(new8) & prev_ids
    require(not overlap, "sample overlaps the already-measured pairs: %s" % sorted(overlap))

    # ---- write the frozen 8-pair manifest ----------------------------------
    cols8 = ["sample_order", "population_index", "pair_id", "category_i", "category_j",
             "category_i_name", "category_j_name", "e_i", "e_j", "sum_atomic_error"]
    rows8 = []
    for order, pid in enumerate(new8, start=1):
        p = pop[pid]
        rec = {"sample_order": order}
        for c in cols8[1:]:
            rec[c] = p[c]
        rows8.append(rec)
    with OUT8.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols8)
        w.writeheader(); w.writerows(rows8)

    # ---- the combined 19 ---------------------------------------------------
    cols19 = ["measured_index", "pair_id", "category_i", "category_j", "category_i_name",
              "category_j_name", "e_i", "e_j", "sum_atomic_error", "measurement_batch",
              "already_measured", "to_execute_in_this_experiment"]
    rows19 = []
    for r in prev:
        rows19.append({
            "measured_index": 0, "pair_id": r["pair_id"],
            "category_i": r["category_i"], "category_j": r["category_j"],
            "category_i_name": r["category_i_name"], "category_j_name": r["category_j_name"],
            "e_i": r["e_i"], "e_j": r["e_j"], "sum_atomic_error": r["sum_atomic_error"],
            "measurement_batch": "previous_11_qwen_random_pair20",
            "already_measured": True, "to_execute_in_this_experiment": False})
    for r in rows8:
        rows19.append({
            "measured_index": 0, "pair_id": r["pair_id"],
            "category_i": r["category_i"], "category_j": r["category_j"],
            "category_i_name": r["category_i_name"], "category_j_name": r["category_j_name"],
            "e_i": r["e_i"], "e_j": r["e_j"], "sum_atomic_error": r["sum_atomic_error"],
            "measurement_batch": "new_8_qwen_pair35_regression",
            "already_measured": False, "to_execute_in_this_experiment": True})
    rows19.sort(key=lambda r: r["pair_id"])
    for k, r in enumerate(rows19, start=1):
        r["measured_index"] = k

    require(len(rows19) == N_FINAL, "combined manifest has %d rows" % len(rows19))
    require(len({r["pair_id"] for r in rows19}) == N_FINAL, "combined manifest has duplicates")
    with OUT19.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols19)
        w.writeheader(); w.writerows(rows19)

    # ---- sampling configuration --------------------------------------------
    cfg = {
        "target_measured_fraction": 0.35,
        "population_pairs": N_POP,
        "already_measured_pairs": N_PREV,
        "remaining_population": N_REMAIN,
        "new_pairs_drawn": N_NEW,
        "total_measured_pairs": N_FINAL,
        "measured_fraction_achieved": N_FINAL / N_POP,
        "measured_percent_achieved": 100.0 * N_FINAL / N_POP,
        "pairs_left_for_regression": N_POP - N_FINAL,
        "sampling_without_replacement": True,
        "random_seed": SEED,
        "rng": "python_random.Random",
        "sampling_method": "random.sample",
        "draw_expression": "random.Random(42).sample(sorted(remaining_44_pairs), 8)",
        "population_passed_to_sample": "sorted list of the 44 remaining pair ids",
        "sample_order_semantics": "verbatim return order of random.sample; never re-sorted",
        "rejected_alternatives": ["numpy.random", "pandas.sample",
                                  "random.shuffle followed by slicing",
                                  "module-level random.sample (shared global state)"],
        "python_version": sys.version.split()[0],
        "frozen_before_construction": True,
        "frozen_before_generation": True,
        "population_source": {"path": str(POP), "sha256": actual},
    }
    CFG.parent.mkdir(parents=True, exist_ok=True)
    CFG.write_text(json.dumps(cfg, indent=2) + "\n")

    meta = {
        "experiment": "qwen_pair35_regression",
        "stage": "STAGE 3 -- draw and freeze 8 additional pairs",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "new_8_in_draw_order": new8,
        "new_8_sorted": sorted(new8),
        "previous_11": sorted(prev_ids),
        "final_19_sorted": sorted(r["pair_id"] for r in rows19),
        "remaining_36_not_executed": sorted(set(pop) - set(new8) - prev_ids),
        "overlap_with_previous": sorted(overlap),
        "reproducibility": {
            "deterministic_across_fresh_Random42_instances": deterministic,
            "repeat_draw_a": rep_a, "repeat_draw_b": rep_b,
            "seed_43_draw_differs": seed_sensitive, "seed_43_draw": other},
        "expected_new_generations": N_NEW * 56,
        "outputs": {
            "new_8_manifest": {"path": str(OUT8), "sha256": sha256_file(OUT8)},
            "final_19_manifest": {"path": str(OUT19), "sha256": sha256_file(OUT19)},
            "sampling_config": {"path": str(CFG), "sha256": sha256_file(CFG)}},
        "beta_calculated": False,
        "problems": problems,
        "status": "PASS" if not problems else "FAIL",
    }
    META.write_text(json.dumps(meta, indent=2) + "\n")

    # ---- report -------------------------------------------------------------
    print("population              : %d" % N_POP)
    print("already measured        : %d" % N_PREV)
    print("remaining to draw from  : %d" % N_REMAIN)
    print("drawn                   : %d   seed %d   rng Python random.Random   method random.sample"
          % (N_NEW, SEED))
    print("deterministic: %s   seed-sensitive: %s   overlap with previous: %d"
          % (deterministic, seed_sensitive, len(overlap)))
    print()
    print("THE 8 NEWLY SELECTED PAIRS, IN DRAW ORDER")
    print("ord  pop  pair_id  category_i_name                   category_j_name                       e_i      e_j    x=sum")
    print("-" * 118)
    for r in rows8:
        print("%3s  %3s  %-7s  %-32s  %-32s  %7.4f  %7.4f  %8.4f"
              % (r["sample_order"], r["population_index"], r["pair_id"],
                 r["category_i_name"], r["category_j_name"],
                 float(r["e_i"]), float(r["e_j"]), float(r["sum_atomic_error"])))
    print()
    print("total measured after execution : %d / %d = %.3f%%"
          % (N_FINAL, N_POP, 100.0 * N_FINAL / N_POP))
    print("pairs left for regression      : %d" % (N_POP - N_FINAL))
    print("new Qwen generations required  : %d x 56 = %d" % (N_NEW, N_NEW * 56))
    print()
    print("sha256 new_8_pairs_seed42.csv     : %s" % meta["outputs"]["new_8_manifest"]["sha256"])
    print("sha256 final_19_measured_pairs.csv: %s" % meta["outputs"]["final_19_manifest"]["sha256"])
    print("problems: %d" % len(problems))
    print("STAGE 3: %s" % meta["status"])
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
