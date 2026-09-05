#!/usr/bin/env python3
"""
STAGE 3 -- draw and freeze the random 11-pair sample.

NEW script. This is the ONLY file in the experiment that calls an RNG.

THE DRAW

    rng = random.Random(42)
    selected = rng.sample(population, 11)

  population is the 55 pair_id strings read from the FROZEN
  manifests/all_55_pairs.csv, in population_index order. The file's SHA-256 is
  verified against the value Stage 2 recorded before the draw happens, so the
  population cannot have shifted underneath the sample.

  stdlib random.Random only. Explicitly NOT numpy.random, NOT pandas.sample,
  NOT random.shuffle followed by slicing, NOT the module-level random.sample
  (whose global state could be perturbed by any other import).

  random.sample draws WITHOUT replacement and returns elements in draw order;
  that order is preserved verbatim as sample_order 1..11 and is not re-sorted.

REPRODUCIBILITY EVIDENCE
  The draw is repeated from three independently constructed Random(42) instances
  and required to be identical, and a Random(43) draw is required to DIFFER --
  so an accidentally seed-independent code path cannot pass unnoticed.

NO RESAMPLING. This script writes its outputs once and refuses to overwrite an
existing frozen sample manifest; re-running it after results exist cannot
silently redraw.
"""
import csv
import hashlib
import json
import random
import sys
from datetime import datetime, timezone
from pathlib import Path

NEW = Path("/ourdisk/hpc/synergy/research6302/dont_archive/qwen_random_pair20")
POP = NEW / "manifests/all_55_pairs.csv"
POP_META = NEW / "manifests/all_55_pairs_metadata.json"
OUT = NEW / "manifests/random_11_pairs_seed42.csv"
OUT_META = NEW / "manifests/random_11_pairs_seed42_metadata.json"
CFG = NEW / "configs/pair_sampling_config.json"

PAIR_SAMPLE_SEED = 42
N_SAMPLE = 11
N_POPULATION = 55


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def draw(population, seed, k):
    """The single canonical draw. Nothing else in the experiment calls an RNG."""
    rng = random.Random(seed)
    return rng.sample(population, k)


def main():
    problems = []

    # ---- guard: never redraw over an existing frozen sample ----------------
    if OUT.exists():
        print("STOP: %s already exists (sha256 %s)." % (OUT, sha256_file(OUT)))
        print("A frozen sample must never be silently redrawn. Remove nothing; ask first.")
        return 2

    # ---- verify the population is the one Stage 2 froze --------------------
    pop_meta = json.load(POP_META.open())
    recorded = pop_meta["output"]["sha256"]
    actual = sha256_file(POP)
    if recorded != actual:
        problems.append("population manifest changed since Stage 2: recorded=%s actual=%s"
                        % (recorded, actual))
    if pop_meta.get("status") != "PASS":
        problems.append("Stage 2 manifest status is %r, not PASS" % pop_meta.get("status"))

    rows = list(csv.DictReader(POP.open()))
    if len(rows) != N_POPULATION:
        problems.append("population has %d rows, expected %d" % (len(rows), N_POPULATION))
    if [int(r["population_index"]) for r in rows] != list(range(1, N_POPULATION + 1)):
        problems.append("population_index is not 1..55 in file order")
    by_id = {r["pair_id"]: r for r in rows}
    if len(by_id) != len(rows):
        problems.append("duplicate pair_id in population")
    if problems:
        print("STOP before drawing:")
        for p in problems:
            print("  ! %s" % p)
        return 1

    population = [r["pair_id"] for r in rows]  # canonical order, index 0 == population_index 1

    # ---- the draw ---------------------------------------------------------
    selected = draw(population, PAIR_SAMPLE_SEED, N_SAMPLE)

    # ---- reproducibility / seed-sensitivity evidence ----------------------
    repeat_a = draw(population, PAIR_SAMPLE_SEED, N_SAMPLE)
    repeat_b = draw(list(population), PAIR_SAMPLE_SEED, N_SAMPLE)
    deterministic = (selected == repeat_a == repeat_b)
    if not deterministic:
        problems.append("draw is not deterministic across fresh Random(42) instances")
    other_seed = draw(population, 43, N_SAMPLE)
    seed_sensitive = (other_seed != selected)
    if not seed_sensitive:
        problems.append("Random(43) produced the same sample as Random(42) -- draw may ignore the seed")

    # ---- sample integrity -------------------------------------------------
    if len(selected) != N_SAMPLE:
        problems.append("drew %d pairs, expected %d" % (len(selected), N_SAMPLE))
    if len(set(selected)) != len(selected):
        problems.append("sample contains a duplicate pair (sampling was not without replacement)")
    outside = [p for p in selected if p not in by_id]
    if outside:
        problems.append("sampled pairs not present in the population: %s" % outside)

    # ---- write the frozen sample manifest ---------------------------------
    cols = ["sample_order", "population_index", "pair_id", "category_i", "category_j",
            "category_i_name", "category_j_name", "e_i", "e_j", "m_S", "d_S",
            "t_i_corrected", "t_j_corrected", "T_pred_additive_tokens"]
    out_rows = []
    for order, pid in enumerate(selected, start=1):
        src = by_id[pid]
        rec = {"sample_order": order}
        for c in cols[1:]:
            rec[c] = src[c]
        out_rows.append(rec)

    with OUT.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(out_rows)
    out_digest = sha256_file(OUT)

    # ---- sampling configuration -------------------------------------------
    cfg = {
        "population_pairs": N_POPULATION,
        "sample_pairs": N_SAMPLE,
        "sampling_fraction": N_SAMPLE / N_POPULATION,
        "sampling_without_replacement": True,
        "random_seed": PAIR_SAMPLE_SEED,
        "rng": "python_random.Random",
        "sampling_method": "random.sample",
        "PAIR_SAMPLE_SEED": PAIR_SAMPLE_SEED,
        "RNG_IMPLEMENTATION": "Python random.Random",
        "SAMPLING_METHOD": "random.sample",
        "SAMPLING_WITHOUT_REPLACEMENT": True,
        "python_version": sys.version.split()[0],
        "rejected_alternatives": [
            "numpy.random", "pandas.sample",
            "random.shuffle followed by slicing",
            "module-level random.sample (shared global state)",
        ],
        "population_source": {"path": str(POP), "sha256": actual},
        "population_order": "population_index 1..55, canonical lexicographic from Stage 2",
        "draw_expression": "random.Random(42).sample([pair_id for the 55 rows in population_index order], 11)",
        "sample_order_semantics": "verbatim return order of random.sample; never re-sorted",
        "frozen_before_construction": True,
        "frozen_before_generation": True,
    }
    CFG.parent.mkdir(parents=True, exist_ok=True)
    CFG.write_text(json.dumps(cfg, indent=2) + "\n")
    cfg_digest = sha256_file(CFG)

    meta = {
        "experiment": "qwen_random_pair20",
        "stage": "STAGE 3 -- sample and freeze the random 11 pairs",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "selected_pairs_in_sampling_order": selected,
        "selected_pairs_sorted": sorted(selected),
        "selected_population_indices": [int(by_id[p]["population_index"]) for p in selected],
        "reproducibility": {
            "deterministic_across_fresh_Random42_instances": deterministic,
            "repeat_draw_a": repeat_a,
            "repeat_draw_b": repeat_b,
            "seed_43_draw_differs": seed_sensitive,
            "seed_43_draw": other_seed,
        },
        "expected_generation_units": N_SAMPLE * 56,
        "outputs": {
            "sample_manifest": {"path": str(OUT), "sha256": out_digest},
            "sampling_config": {"path": str(CFG), "sha256": cfg_digest},
            "population_manifest": {"path": str(POP), "sha256": actual},
        },
        "problems": problems,
        "status": "PASS" if not problems else "FAIL",
    }
    OUT_META.write_text(json.dumps(meta, indent=2) + "\n")

    # ---- report ------------------------------------------------------------
    print("population   : %d pairs (sha256 %s)" % (N_POPULATION, actual))
    print("seed         : %d   rng: Python random.Random   method: random.sample" % PAIR_SAMPLE_SEED)
    print("sample       : %d / %d = %.2f%%" % (N_SAMPLE, N_POPULATION, 100.0 * N_SAMPLE / N_POPULATION))
    print("deterministic: %s    seed-sensitive: %s" % (deterministic, seed_sensitive))
    print()
    print("SELECTED 11 PAIRS IN SAMPLING ORDER")
    print("ord  pop_idx  pair_id  category_i_name                   category_j_name                     e_i      e_j      m_S      d_S")
    print("-" * 130)
    for r in out_rows:
        print("%3s  %7s  %-7s  %-32s  %-32s  %7.4f  %7.4f  %7.4f  %7.4f"
              % (r["sample_order"], r["population_index"], r["pair_id"],
                 r["category_i_name"], r["category_j_name"],
                 float(r["e_i"]), float(r["e_j"]), float(r["m_S"]), float(r["d_S"])))
    print()
    print("expected generation units: %d x 56 = %d" % (N_SAMPLE, N_SAMPLE * 56))
    print()
    print("SHA-256 all_55_pairs.csv           : %s" % actual)
    print("SHA-256 random_11_pairs_seed42.csv : %s" % out_digest)
    print("SHA-256 pair_sampling_config.json  : %s" % cfg_digest)
    print()
    print("problems: %d" % len(problems))
    for p in problems:
        print("  ! %s" % p)
    print("wrote %s" % OUT)
    print("wrote %s" % CFG)
    print("wrote %s" % OUT_META)
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
