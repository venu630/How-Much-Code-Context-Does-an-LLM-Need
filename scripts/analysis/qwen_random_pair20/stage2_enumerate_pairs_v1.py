#!/usr/bin/env python3
"""
STAGE 2 -- enumerate all 55 unordered category pairs.

NEW script. Enumeration ONLY. This file contains no RNG, no sampling call and
no dataset construction; sampling is Stage 3 and lives in a separate script so
that the population manifest is provably fixed before any random draw.

POPULATION ORDER (canonical, and load-bearing for reproducibility)

    itertools.combinations over the category IDs in ascending numeric order
    01,02,...,11 yields exactly the lexicographic sequence

        (01,02) (01,03) ... (01,11) (02,03) ... (09,11) (10,11)

    Stage 3's random.Random(42).sample() indexes into THIS list, so the order is
    part of the experiment definition, not an incidental detail. population_index
    is 1-based over that sequence.

CANONICAL PAIR REPRESENTATION
    the lower category ID always comes first: "01+03", never "03+01".

DERIVED QUANTITIES for S = {i,j}
    m_S = min(e_i, e_j)
    d_S = e_i + e_j - m_S
    For |S| = 2 this reduces to d_S = max(e_i, e_j); the script asserts the
    identity rather than assuming it, and asserts d_S > 0 so that Stage 9's
    beta_S = (E_actual - m_S) / d_S is well defined for every pair in the
    population.

e_i values are READ from the Stage 1 provenance table. Nothing is hard-coded.
"""
import csv
import hashlib
import itertools
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

NEW = Path("/ourdisk/hpc/synergy/research6302/dont_archive/qwen_random_pair20")
ATOMIC = NEW / "source_provenance/qwen_atomic_errors.csv"
OUT = NEW / "manifests/all_55_pairs.csv"
META = NEW / "manifests/all_55_pairs_metadata.json"

N_CATEGORIES = 11
EXPECTED_PAIRS = 55  # C(11,2)


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    problems = []

    # ---- load atomic errors ----------------------------------------------
    atomic = {}
    for r in csv.DictReader(ATOMIC.open()):
        atomic[int(r["category_number"])] = {
            "id": r["category_id"],
            "name": r["category_name"],
            "e": float(r["e_i_pp"]),
            "t_corrected": int(r["t_i_corrected"]),
        }
    if sorted(atomic) != list(range(1, N_CATEGORIES + 1)):
        problems.append("atomic table categories are %s, expected 1..11" % sorted(atomic))

    cat_ids = sorted(atomic)  # ascending numeric order -> canonical sequence

    # ---- enumerate --------------------------------------------------------
    rows = []
    for idx, (i, j) in enumerate(itertools.combinations(cat_ids, 2), start=1):
        assert i < j, "combinations must emit the lower ID first"
        ai, aj = atomic[i], atomic[j]
        e_i, e_j = ai["e"], aj["e"]
        m_S = min(e_i, e_j)
        d_S = e_i + e_j - m_S

        if abs(d_S - max(e_i, e_j)) > 1e-12:
            problems.append("pair %s+%s: d_S=%r != max(e_i,e_j)=%r"
                            % (ai["id"], aj["id"], d_S, max(e_i, e_j)))
        if d_S <= 0:
            problems.append("pair %s+%s has d_S=%r, beta would be undefined"
                            % (ai["id"], aj["id"], d_S))

        rows.append({
            "population_index": idx,
            "pair_id": "%s+%s" % (ai["id"], aj["id"]),
            "category_i": ai["id"],
            "category_j": aj["id"],
            "category_i_name": ai["name"],
            "category_j_name": aj["name"],
            "e_i": e_i,
            "e_j": e_j,
            "m_S": m_S,
            "d_S": d_S,
            # diagnostic only (Section 18); not part of the required column set
            "t_i_corrected": ai["t_corrected"],
            "t_j_corrected": aj["t_corrected"],
            "T_pred_additive_tokens": ai["t_corrected"] + aj["t_corrected"],
        })

    # ---- structural checks -------------------------------------------------
    if len(rows) != EXPECTED_PAIRS:
        problems.append("enumerated %d pairs, expected %d" % (len(rows), EXPECTED_PAIRS))
    ids = [r["pair_id"] for r in rows]
    if len(set(ids)) != len(ids):
        problems.append("duplicate pair_id present")
    # no self-pairs, lower-first everywhere
    for r in rows:
        if r["category_i"] >= r["category_j"]:
            problems.append("pair %s is not lower-ID-first" % r["pair_id"])
    # every unordered pair of distinct categories is present exactly once
    want = {frozenset((atomic[i]["id"], atomic[j]["id"]))
            for i, j in itertools.combinations(cat_ids, 2)}
    got = [frozenset((r["category_i"], r["category_j"])) for r in rows]
    if len(got) != len(want) or set(got) != want:
        problems.append("enumerated set is not exactly the C(11,2) unordered pair set")
    # each category appears in exactly 10 pairs
    from collections import Counter
    appear = Counter()
    for r in rows:
        appear[r["category_i"]] += 1
        appear[r["category_j"]] += 1
    bad = {k: v for k, v in appear.items() if v != N_CATEGORIES - 1}
    if bad:
        problems.append("categories not appearing in exactly 10 pairs: %s" % bad)
    # the emitted order must equal the sorted-by-(i,j) order
    if ids != [r["pair_id"] for r in sorted(rows, key=lambda r: (r["category_i"], r["category_j"]))]:
        problems.append("emitted order is not canonical lexicographic")

    # ---- write -------------------------------------------------------------
    OUT.parent.mkdir(parents=True, exist_ok=True)
    cols = ["population_index", "pair_id", "category_i", "category_j",
            "category_i_name", "category_j_name", "e_i", "e_j", "m_S", "d_S",
            "t_i_corrected", "t_j_corrected", "T_pred_additive_tokens"]
    with OUT.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)

    digest = sha256_file(OUT)
    meta = {
        "experiment": "qwen_random_pair20",
        "stage": "STAGE 2 -- enumerate all 55 unordered pairs",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "n_categories": N_CATEGORIES,
        "population_pairs": len(rows),
        "expected_population_pairs": EXPECTED_PAIRS,
        "combination_formula": "C(11,2) = 55",
        "canonical_order": "itertools.combinations over ascending category IDs 01..11",
        "canonical_pair_representation": "lower category ID first, joined with '+'",
        "population_index_base": 1,
        "sampling_performed_in_this_stage": False,
        "m_S_formula": "min(e_i, e_j)",
        "d_S_formula": "e_i + e_j - m_S  (== max(e_i, e_j) for |S| = 2, asserted)",
        "all_d_S_positive": all(r["d_S"] > 0 for r in rows),
        "min_d_S": min(r["d_S"] for r in rows),
        "max_d_S": max(r["d_S"] for r in rows),
        "min_m_S": min(r["m_S"] for r in rows),
        "max_m_S": max(r["m_S"] for r in rows),
        "atomic_source": {"path": str(ATOMIC), "sha256": sha256_file(ATOMIC)},
        "output": {"path": str(OUT), "sha256": digest},
        "problems": problems,
        "status": "PASS" if not problems else "FAIL",
    }
    META.write_text(json.dumps(meta, indent=2) + "\n")

    # ---- report ------------------------------------------------------------
    print("enumerated pairs: %d (expected %d)" % (len(rows), EXPECTED_PAIRS))
    print("all d_S > 0     : %s   (min d_S = %.4f)" % (meta["all_d_S_positive"], meta["min_d_S"]))
    print("m_S range       : %.4f .. %.4f pp" % (meta["min_m_S"], meta["max_m_S"]))
    print("d_S range       : %.4f .. %.4f pp" % (meta["min_d_S"], meta["max_d_S"]))
    print("SHA-256 all_55_pairs.csv : %s" % digest)
    print()
    print("idx  pair_id  category_i_name                   category_j_name                     e_i      e_j      m_S      d_S")
    print("-" * 122)
    for r in rows:
        print("%3d  %-7s  %-32s  %-32s  %7.4f  %7.4f  %7.4f  %7.4f"
              % (r["population_index"], r["pair_id"], r["category_i_name"],
                 r["category_j_name"], r["e_i"], r["e_j"], r["m_S"], r["d_S"]))
    print()
    print("problems: %d" % len(problems))
    for p in problems:
        print("  ! %s" % p)
    print("wrote %s" % OUT)
    print("wrote %s" % META)
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
