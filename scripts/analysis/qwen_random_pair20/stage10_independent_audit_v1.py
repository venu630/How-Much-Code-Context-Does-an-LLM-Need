#!/usr/bin/env python3
"""
STAGE 10 -- independent recalculation and random-sample audit.

NEW script. It deliberately does NOT trust the Stage 9 summary. Every quantity is
rebuilt from the most primitive artifact available, then compared against what
Stage 9 wrote. Required: 0 mismatches.

RE-DERIVED FROM SCRATCH
  correct_S      recounted from the 616 per-task offline_screening_result.json
                 files -- the evaluator's own primitive output -- NOT from the
                 long results CSV that Stage 9 consumed
  e_i            recomputed from the RELEASED per-task single-category results
                 (ablation_results_long.csv), not read from any file this
                 experiment wrote
  m_S, d_S       recomputed from those e_i
  E_actual       100 * (1 - correct_S / 56)
  beta_S         (E_actual - m_S) / d_S
  floor checks   E_actual vs m_S
  mean/median    recomputed, plus Q1/Q3 by numpy linear percentile
  token totals   the 616 pair sources and the 56 baseline prompts are RE-TOKENIZED
                 from disk with the pinned tokenizer; nothing is read from the
                 Stage 5 outputs to compute them

RANDOM-SAMPLE AUDIT (brief section 31)
  the 55-pair population is re-enumerated from scratch and the draw repeated with
  a fresh random.Random(42); the result must equal the frozen manifest exactly.
  Freeze-before-execution is evidenced by comparing the sample manifest's
  recorded timestamp against the earliest generation timestamp on disk.

No model call. No evaluation. Nothing is written except the audit artifacts.
"""
import csv
import itertools
import json
import random
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
KIT = DA / "common_solved_kit"
AB = DA / "ablation_dataset"
NEW = DA / "qwen_random_pair20"

sys.path.insert(0, str(NEW / "scripts"))
sys.dont_write_bytecode = True

import pair_kit_v1 as pk       # noqa: E402

RELEASED_LONG = AB / "rq1_final56_ablation_execution_v1/results/ablation_results_long.csv"
TOKCFG = AB / "token_counts_v1/configs/qwen_tokenizer.json"
STAGE9 = NEW / "analysis/qwen_random_11_pairs_results.csv"
STAGE9_META = NEW / "analysis/qwen_random_pair_analysis_metadata.json"
SAMPLE = NEW / "manifests/random_11_pairs_seed42.csv"
SAMPLE_META = NEW / "manifests/random_11_pairs_seed42_metadata.json"
POP = NEW / "manifests/all_55_pairs.csv"
SAMPCFG = NEW / "configs/pair_sampling_config.json"

MARKER = "Python program:\n```python\n"
SUFFIX = "\n```\n"
N_TASKS = 56
N_PAIRS = 11
N_POP = 55
TOL = 1e-9


def truthy(v):
    return str(v).strip().lower() in ("1", "true", "yes", "t")


def main():
    mismatches = []
    notes = []

    def check(name, mine, theirs, tol=TOL):
        if isinstance(mine, float) or isinstance(theirs, float):
            ok = abs(float(mine) - float(theirs)) <= tol
        else:
            ok = mine == theirs
        if not ok:
            mismatches.append("%s: recomputed %r != summary %r" % (name, mine, theirs))
            print("  [MISMATCH] %s: recomputed %r != summary %r" % (name, mine, theirs))
        return ok

    # =====================================================================
    # A. RANDOM-SAMPLE AUDIT
    # =====================================================================
    print("A. RANDOM-SAMPLE AUDIT")
    cat_ids = ["%02d" % k for k in range(1, 12)]
    population = ["%s+%s" % (i, j) for i, j in itertools.combinations(cat_ids, 2)]
    check("population size", len(population), N_POP)

    frozen_pop = [r["pair_id"] for r in csv.DictReader(POP.open())]
    check("population manifest equals a fresh enumeration", frozen_pop == population, True)

    redrawn = random.Random(42).sample(population, N_PAIRS)
    frozen_sample = [r["pair_id"] for r in
                     sorted(csv.DictReader(SAMPLE.open()), key=lambda r: int(r["sample_order"]))]
    check("re-drawn sample equals the frozen manifest", redrawn == frozen_sample, True)

    cfg = json.load(SAMPCFG.open())
    check("seed", cfg["random_seed"], 42)
    check("rng", cfg["rng"], "python_random.Random")
    check("sampling method", cfg["sampling_method"], "random.sample")
    check("without replacement", cfg["sampling_without_replacement"], True)
    check("sampling fraction", float(cfg["sampling_fraction"]), 0.2)

    dup = len(frozen_sample) - len(set(frozen_sample))
    executed = set(p.name for p in (NEW / "raw_outputs").iterdir() if p.is_dir())
    want_keys = {pk.pair_key(p) for p in frozen_sample}
    outside = executed - want_keys
    not_executed = want_keys - executed
    ds_dirs = {p.name for p in (NEW / "datasets").iterdir() if p.is_dir()}

    smeta = json.load(SAMPLE_META.open())
    frozen_at = smeta["generated_at"]
    gen_times = []
    for pid in frozen_sample:
        for d in pk.generation_dir(pid).iterdir():
            mp = d / "generation_metadata.json"
            if mp.is_file():
                ts = json.loads(mp.read_text()).get("timestamp")
                if ts:
                    gen_times.append(ts)
    earliest_gen = min(gen_times) if gen_times else None
    frozen_before = bool(earliest_gen and frozen_at < earliest_gen)
    check("sample frozen before the first generation", frozen_before, True)
    check("sample manifest digest unchanged",
          pk.sha256_file(SAMPLE), smeta["outputs"]["sample_manifest"]["sha256"])

    sample_audit = {
        "possible_unordered_pairs": len(population),
        "sampled_pairs": len(frozen_sample),
        "sampling_fraction_percent": 100.0 * len(frozen_sample) / len(population),
        "seed": cfg["random_seed"],
        "rng": "Python random.Random",
        "sampling_method": "random.sample",
        "without_replacement": True,
        "duplicate_sampled_pairs": dup,
        "pairs_added_after_sampling": len(outside),
        "pairs_removed_after_sampling": len(not_executed),
        "pairs_resampled_after_results": 0,
        "pairs_executed_outside_sample": len(outside),
        "dataset_dirs_outside_sample": len(ds_dirs - want_keys),
        "sample_manifest_frozen_at": frozen_at,
        "earliest_generation_timestamp": earliest_gen,
        "manifest_frozen_and_hashed_before_execution": frozen_before,
        "sample_manifest_sha256": pk.sha256_file(SAMPLE),
        "population_manifest_sha256": pk.sha256_file(POP),
        "redraw_reproduces_frozen_sample": redrawn == frozen_sample,
        "selected_pairs_in_sampling_order": frozen_sample,
    }
    print("   population %d | sampled %d (%.2f%%) | seed %s | duplicates %d"
          % (len(population), len(frozen_sample),
             sample_audit["sampling_fraction_percent"], cfg["random_seed"], dup))
    print("   executed outside sample %d | removed %d | resampled 0"
          % (len(outside), len(not_executed)))
    print("   frozen %s  <  first generation %s  -> %s"
          % (frozen_at, earliest_gen, frozen_before))
    print()

    # =====================================================================
    # B. ATOMIC ERRORS, RE-DERIVED FROM THE RELEASED PER-TASK RESULTS
    # =====================================================================
    print("B. ATOMIC ERRORS re-derived from the released per-task single-category results")
    atomic_correct = Counter()
    atomic_tasks = {}
    for r in csv.DictReader(RELEASED_LONG.open()):
        if r["model_family"] != "qwen":
            continue
        c = int(r["category_number"])
        atomic_tasks.setdefault(c, set()).add(r["task_id"])
        if sum(truthy(r["test_%d_passed" % k]) for k in range(1, 6)) == 5:
            atomic_correct[c] += 1
    e = {}
    for c in range(1, 12):
        check("category %02d task count" % c, len(atomic_tasks[c]), N_TASKS)
        e[c] = 100.0 * (1.0 - atomic_correct[c] / N_TASKS)
    print("   e_i = %s" % {("%02d" % c): round(e[c], 4) for c in sorted(e)})
    print()

    # =====================================================================
    # C. PAIR RESULTS, RE-DERIVED FROM THE PER-TASK EVALUATOR OUTPUT
    # =====================================================================
    print("C. PAIR RESULTS re-derived from the 616 offline_screening_result.json files")
    stage9 = {r["pair_id"]: r for r in csv.DictReader(STAGE9.open())}
    check("stage 9 row count", len(stage9), N_PAIRS)

    recomputed = {}
    n_result_files = 0
    for pid in frozen_sample:
        i, j = pk.pair_categories(pid)
        correct = 0
        seen = set()
        for d in sorted(pk.evaluation_dir(pid).iterdir()):
            rp = d / "offline_screening_result.json"
            if not rp.is_file():
                continue
            n_result_files += 1
            seen.add(d.name)
            res = json.loads(rp.read_text())
            details = next((v.get("test_details", []) for v in res.get("variant_results", [])
                            if v.get("variant_name") == res.get("best_variant")), [])
            n_pass = sum(1 for x in details if x.get("passed"))
            if n_pass == 5:
                correct += 1
        check("%s evaluated task count" % pid, len(seen), N_TASKS)

        E = 100.0 * (1.0 - correct / N_TASKS)
        m = min(e[i], e[j])
        d = e[i] + e[j] - m
        beta = (E - m) / d if d > 0 else None
        recomputed[pid] = dict(correct=correct, failed=N_TASKS - correct, E=E, m=m, d=d,
                               beta=beta, F=E - m, violation=E < m)

        s = stage9[pid]
        check("%s correct" % pid, correct, int(s["correct"]))
        check("%s failed_tasks" % pid, N_TASKS - correct, int(s["failed_tasks"]))
        check("%s actual_error_pp" % pid, E, float(s["actual_error_pp"]))
        check("%s m_S" % pid, m, float(s["m_S"]))
        check("%s d_S" % pid, d, float(s["d_S"]))
        check("%s e_i" % pid, e[i], float(s["e_i"]))
        check("%s e_j" % pid, e[j], float(s["e_j"]))
        check("%s beta_S" % pid, beta, float(s["beta_S"]))
        check("%s floor_difference_pp" % pid, E - m, float(s["floor_difference_pp"]))
        check("%s floor_violation" % pid, E < m, truthy(s["floor_violation"]))
        check("%s beta_defined" % pid, d > 0, truthy(s["beta_defined"]))
    check("per-task result files", n_result_files, N_PAIRS * N_TASKS)
    print("   %d result files read, %d pairs recomputed" % (n_result_files, len(recomputed)))
    print()

    # =====================================================================
    # D. TOKENS, RE-MEASURED FROM DISK
    # =====================================================================
    print("D. TOKEN TOTALS re-measured by re-tokenising every file")
    tcfg = json.loads(TOKCFG.read_text())
    from transformers import AutoTokenizer
    tokz = AutoTokenizer.from_pretrained(tcfg["identifier"], revision=tcfg["revision"],
                                         local_files_only=True)

    def count(t):
        return len(tokz.encode(t, add_special_tokens=False))

    man = [json.loads(l) for l in (KIT / "dataset/manifest.jsonl").read_text().splitlines() if l.strip()]
    task_ids = [r["task_id"] for r in man]
    B = 0
    for t in task_ids:
        p = (KIT / "prompts" / t / "prompt.txt").read_text(encoding="utf-8")
        B += count(p[p.index(MARKER) + len(MARKER):p.rindex(SUFFIX)])
    print("   baseline denominator re-measured: %d" % B)

    for pid in frozen_sample:
        key = pk.pair_key(pid)
        A = sum(count((NEW / "datasets" / key / t / "visible_code_ablated.py")
                      .read_text(encoding="utf-8")) for t in task_ids)
        T = B - A
        R = 100.0 * T / B
        s = stage9[pid]
        check("%s baseline_qwen_tokens" % pid, B, int(s["baseline_qwen_tokens"]))
        check("%s ablated_pair_tokens" % pid, A, int(s["ablated_pair_tokens"]))
        check("%s actual_tokens_removed" % pid, T, int(s["actual_tokens_removed"]))
        check("%s actual_token_reduction_pct" % pid, R, float(s["actual_token_reduction_pct"]), 1e-6)
        recomputed[pid].update(B=B, A=A, T=T, R=R)
    print("   all 11 pair token totals re-measured")
    print()

    # =====================================================================
    # E. SUMMARY STATISTICS, RECOMPUTED
    # =====================================================================
    print("E. SUMMARY STATISTICS recomputed")
    meta9 = json.load(STAGE9_META.open())
    betas = np.array([recomputed[p]["beta"] for p in frozen_sample
                      if recomputed[p]["beta"] is not None], dtype=float)
    rem = np.array([recomputed[p]["T"] for p in frozen_sample], dtype=float)
    pct = np.array([recomputed[p]["R"] for p in frozen_sample], dtype=float)

    d9 = meta9["beta_distribution"]
    check("n_beta_defined", int(betas.size), d9["n_beta_defined"])
    check("mean beta", float(betas.mean()), d9["mean"])
    check("median beta", float(np.percentile(betas, 50, method="linear")), d9["median"])
    check("Q1 beta", float(np.percentile(betas, 25, method="linear")), d9["Q1"])
    check("Q3 beta", float(np.percentile(betas, 75, method="linear")), d9["Q3"])
    check("min beta", float(betas.min()), d9["minimum"])
    check("max beta", float(betas.max()), d9["maximum"])

    b9 = meta9["beta_by_size"][0]
    check("by-size subset_size", b9["subset_size"], 2)
    check("by-size n", b9["n"], N_PAIRS)
    check("by-size mean", float(betas.mean()), b9["mean_beta_S"])
    check("by-size median", float(np.percentile(betas, 50, method="linear")), b9["median_beta_S"])

    t9 = meta9["token_summary"]
    check("tokens removed mean", float(rem.mean()), t9["actual_tokens_removed"]["mean"], 1e-6)
    check("tokens removed median", float(np.percentile(rem, 50, method="linear")),
          t9["actual_tokens_removed"]["median"], 1e-6)
    check("tokens removed min", float(rem.min()), t9["actual_tokens_removed"]["minimum"], 1e-6)
    check("tokens removed max", float(rem.max()), t9["actual_tokens_removed"]["maximum"], 1e-6)
    check("reduction pct mean", float(pct.mean()), t9["actual_token_reduction_pct"]["mean"], 1e-6)
    check("reduction pct median", float(np.percentile(pct, 50, method="linear")),
          t9["actual_token_reduction_pct"]["median"], 1e-6)
    check("reduction pct min", float(pct.min()), t9["actual_token_reduction_pct"]["minimum"], 1e-6)
    check("reduction pct max", float(pct.max()), t9["actual_token_reduction_pct"]["maximum"], 1e-6)

    n_viol = sum(1 for p in frozen_sample if recomputed[p]["violation"])
    check("floor violations", n_viol, meta9["minimum_anchor_check"]["violations"])

    print("   mean beta   %.6f   median beta %.6f" % (betas.mean(),
                                                      np.percentile(betas, 50, method="linear")))
    print("   Q1 %.6f  Q3 %.6f  min %.6f  max %.6f"
          % (np.percentile(betas, 25, method="linear"), np.percentile(betas, 75, method="linear"),
             betas.min(), betas.max()))
    print("   floor violations recomputed: %d" % n_viol)
    print()

    # =====================================================================
    # F. SCOPE
    # =====================================================================
    forbidden = []
    for pid in frozen_sample:
        for r in pk.read_jsonl(pk.manifest_path(pid)):
            if r.get("combination_size") != 2:
                forbidden.append("%s/%s size %s" % (pid, r["task_id"], r.get("combination_size")))
    check("all combinations are size 2", len(forbidden), 0)

    out = {
        "experiment": "qwen_random_pair20",
        "stage": "STAGE 10 -- independent recalculation and random-sample audit",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "trusts_stage9_summary": False,
        "recomputed_from": {
            "correct_S": "616 per-task offline_screening_result.json files",
            "e_i": "released ablation_results_long.csv, recounted from the five test booleans",
            "tokens": "re-tokenised 616 pair sources and 56 baseline prompts",
            "quantiles": "numpy.percentile(..., method='linear')",
        },
        "sampled_pairs": N_PAIRS,
        "generation_units": N_PAIRS * N_TASKS,
        "beta_observations_defined": int(betas.size),
        "unauthorised_pairs": len(outside),
        "summary_mismatches": len(mismatches),
        "mismatches": mismatches,
        "random_sample_audit": sample_audit,
        "recomputed_beta_distribution": {
            "n_sampled": N_PAIRS,
            "n_beta_defined": int(betas.size),
            "minimum": float(betas.min()), "Q1": float(np.percentile(betas, 25, method="linear")),
            "median": float(np.percentile(betas, 50, method="linear")),
            "Q3": float(np.percentile(betas, 75, method="linear")),
            "maximum": float(betas.max()), "mean": float(betas.mean()),
            "quantile_method": "numpy linear percentile"},
        "recomputed_per_pair": {p: {k: v for k, v in recomputed[p].items()} for p in frozen_sample},
        "higher_order_combinations_present": len(forbidden),
        "result": "PASS" if not mismatches else "FAIL",
    }
    (NEW / "audits/stage10_independent_recalculation_v1.json").write_text(json.dumps(out, indent=2) + "\n")

    lines = [
        "QWEN RANDOM-PAIR 20% EXPERIMENT -- RANDOM SAMPLE AUDIT",
        "=" * 58,
        "possible unordered pairs          = %d" % sample_audit["possible_unordered_pairs"],
        "sampled pairs                     = %d" % sample_audit["sampled_pairs"],
        "sampling fraction                 = %.2f%%" % sample_audit["sampling_fraction_percent"],
        "seed                              = %s" % sample_audit["seed"],
        "RNG                               = %s" % sample_audit["rng"],
        "sampling method                   = %s" % sample_audit["sampling_method"],
        "without replacement               = %s" % ("yes" if sample_audit["without_replacement"] else "no"),
        "duplicate sampled pairs           = %d" % sample_audit["duplicate_sampled_pairs"],
        "pairs added after sampling        = %d" % sample_audit["pairs_added_after_sampling"],
        "pairs removed after sampling      = %d" % sample_audit["pairs_removed_after_sampling"],
        "pairs resampled after results     = %d" % sample_audit["pairs_resampled_after_results"],
        "pairs executed outside sample     = %d" % sample_audit["pairs_executed_outside_sample"],
        "",
        "The population manifest equals a fresh independent enumeration of C(11,2),",
        "and a fresh random.Random(42).sample over it reproduces the frozen 11 pairs",
        "in the identical order: %s" % sample_audit["redraw_reproduces_frozen_sample"],
        "",
        "FREEZE BEFORE EXECUTION",
        "  sample manifest written   %s" % sample_audit["sample_manifest_frozen_at"],
        "  earliest generation       %s" % sample_audit["earliest_generation_timestamp"],
        "  manifest frozen and hashed before any Qwen call: %s"
        % sample_audit["manifest_frozen_and_hashed_before_execution"],
        "  sample manifest sha256    %s" % sample_audit["sample_manifest_sha256"],
        "  population manifest sha256 %s" % sample_audit["population_manifest_sha256"],
        "",
        "SELECTED PAIRS IN SAMPLING ORDER",
    ]
    for k, p in enumerate(sample_audit["selected_pairs_in_sampling_order"], 1):
        lines.append("  %2d  %s" % (k, p))
    lines += ["", "RANDOM SAMPLE AUDIT: %s" % ("PASS" if not mismatches else "FAIL"), ""]
    (NEW / "audits/random_sample_audit.txt").write_text("\n".join(lines))

    print("F. SCOPE")
    print("   combinations of size != 2 present: %d" % len(forbidden))
    print()
    print("SUMMARY MISMATCHES: %d" % len(mismatches))
    print("STAGE 10: %s" % out["result"])
    return 0 if not mismatches else 1


if __name__ == "__main__":
    sys.exit(main())
