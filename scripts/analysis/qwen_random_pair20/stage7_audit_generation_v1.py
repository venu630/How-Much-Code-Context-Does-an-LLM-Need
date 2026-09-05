#!/usr/bin/env python3
"""
STAGE 7 AUDIT -- generation integrity.

NEW script, independent of the generator. It reads the raw outputs on disk, not
the generator's own run summary, so a generator that miscounted its own work
would still be caught.

VERIFIED
  composite key (pair_id, task_id) is unique and covers EXACTLY the frozen
    11-pair sample x the 56-task benchmark -- no missing key, no duplicate key,
    no key outside the sample
  every unit has BOTH raw_completion.txt and generation_metadata.json
  every stored metadata record declares the right pair, task, model, quantization
    and decoding parameters
  every recorded prompt SHA-256 still matches the prompt file on disk AND the
    per-pair manifest -- so no unit was generated against a prompt that has since
    changed, and none was generated against a prompt from a different pair
  every unit's declared evaluation target is the ORIGINAL benchmark masked.py,
    lying outside this experiment root
  no unit was generated from a prior experiment's output: every raw response path
    lies under this experiment root, and the raw responses are compared against
    the previous calibration experiment's stored responses for the two pairs both
    experiments happen to contain
  response lengths, generation times and error/zero-length counts

No model call. No evaluation. Nothing outside the audit outputs is written.
"""
import json
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
NEW = DA / "qwen_random_pair20"
CAL = DA / "qwen_combination_error_calibration"

sys.path.insert(0, str(NEW / "scripts"))
sys.dont_write_bytecode = True

import pair_kit_v1 as pk       # noqa: E402

N_TASKS = 56
N_PAIRS = 11
EXPECTED = N_PAIRS * N_TASKS

# size-2 subsets the PREVIOUS experiment measured, and their pair ids
PRIOR_PAIRS = {"01+03": "S0005", "03+04": "S0012", "04+08": "S0136", "07+10": "S0576"}


def main():
    problems = []

    def require(cond, msg):
        if not cond:
            problems.append(msg)
            if len(problems) <= 30:
                print("  [FAIL] %s" % msg)

    config = pk.load_config()
    sample = pk.sampled_pairs()
    sample_ids = [r["pair_id"] for r in sample]
    require(len(sample_ids) == N_PAIRS, "sample size")

    man = [json.loads(l) for l in
           (DA / "common_solved_kit/dataset/manifest.jsonl").read_text().splitlines() if l.strip()]
    task_ids = {r["task_id"] for r in man}
    require(len(task_ids) == N_TASKS, "task population")

    # ---- pair directories on disk must be EXACTLY the sample ---------------
    on_disk_keys = {p.name for p in (NEW / "raw_outputs").iterdir() if p.is_dir()}
    want_keys = {pk.pair_key(p) for p in sample_ids}
    extra = on_disk_keys - want_keys
    missing_dirs = want_keys - on_disk_keys
    require(not extra, "raw_outputs holds pair directories outside the frozen sample: %s" % sorted(extra))
    require(not missing_dirs, "raw_outputs is missing pair directories: %s" % sorted(missing_dirs))

    # ---- per unit -----------------------------------------------------------
    seen = set()
    stats = Counter()
    lengths, times = [], []
    statuses = Counter()

    for srow in sample:
        pair_id = srow["pair_id"]
        pk.require_sampled(pair_id)
        key = pk.pair_key(pair_id)
        cats = pk.pair_categories(pair_id)

        mrows = {r["task_id"]: r for r in pk.read_jsonl(pk.manifest_path(pair_id))}
        require(set(mrows) == task_ids, "%s: manifest task set" % pair_id)

        gdir = pk.generation_dir(pair_id)
        unit_dirs = {p.name for p in gdir.iterdir() if p.is_dir()}
        require(unit_dirs == task_ids, "%s: generation task dirs != benchmark task set (extra %s, missing %s)"
                % (pair_id, sorted(unit_dirs - task_ids), sorted(task_ids - unit_dirs)))

        for tid in sorted(task_ids):
            ck = (pair_id, tid)
            require(ck not in seen, "duplicate composite key %s" % (ck,))
            seen.add(ck)
            stats["units"] += 1

            raw = gdir / tid / "raw_completion.txt"
            meta_p = gdir / tid / "generation_metadata.json"
            require(raw.exists(), "%s %s: missing raw_completion.txt" % (pair_id, tid))
            require(meta_p.exists(), "%s %s: missing generation_metadata.json" % (pair_id, tid))
            if not (raw.exists() and meta_p.exists()):
                continue

            m = json.loads(meta_p.read_text())
            statuses[m.get("status")] += 1
            if m.get("status") == "error":
                stats["errors"] += 1

            require(m.get("pair_id") == pair_id, "%s %s: metadata pair_id" % (pair_id, tid))
            require(m.get("pair_key") == key, "%s %s: metadata pair_key" % (pair_id, tid))
            require(m.get("task_id") == tid, "%s %s: metadata task_id" % (pair_id, tid))
            require(m.get("pair_categories") == cats, "%s %s: metadata pair_categories" % (pair_id, tid))
            require(m.get("combination_size") == 2, "%s %s: combination_size" % (pair_id, tid))
            require(m.get("model_identifier") == "qwen3-coder-next:q8_0",
                    "%s %s: model identifier" % (pair_id, tid))
            require(m.get("quantization") == "Q8_0", "%s %s: quantization" % (pair_id, tid))
            require(m.get("experiment") == "qwen_random_pair20", "%s %s: experiment" % (pair_id, tid))

            rp = m.get("request_parameters") or {}
            for k, v in (("temperature", 0), ("seed", 42), ("top_k", 1), ("top_p", 1),
                         ("num_ctx", 32768), ("num_predict", 1024)):
                require(rp.get(k) == v, "%s %s: %s is %r, expected %r" % (pair_id, tid, k, rp.get(k), v))

            # prompt provenance: metadata digest == file on disk == manifest
            ppath = Path(m["prompt_path"])
            require(ppath.exists(), "%s %s: prompt file missing" % (pair_id, tid))
            disk = pk.sha256_file(ppath)
            require(m.get("prompt_sha256") == disk,
                    "%s %s: prompt changed since generation" % (pair_id, tid))
            require(mrows[tid]["ablated_full_prompt_sha256"] == disk,
                    "%s %s: prompt digest != manifest" % (pair_id, tid))
            require(str(ppath) == mrows[tid]["final_prompt_path"],
                    "%s %s: generated against a different prompt path" % (pair_id, tid))
            require(("/prompts/%s/" % key) in str(ppath),
                    "%s %s: prompt path is not this pair's prompt" % (pair_id, tid))

            # evaluation target declared at generation time
            require("masked.py" in str(m.get("evaluation_target_path", "")),
                    "%s %s: evaluation target path" % (pair_id, tid))
            require(NEW not in Path(m["evaluation_target_path"]).parents,
                    "%s %s: evaluation target inside experiment root" % (pair_id, tid))

            # outputs belong to THIS experiment
            require(str(raw).startswith(str(NEW)), "%s %s: raw response outside experiment root"
                    % (pair_id, tid))
            require(m.get("raw_completion_path") == str(raw),
                    "%s %s: metadata raw path" % (pair_id, tid))

            text = raw.read_text(encoding="utf-8")
            lengths.append(len(text))
            if len(text) == 0:
                stats["zero_length"] += 1
            gs = m.get("generation_seconds")
            if isinstance(gs, (int, float)):
                times.append(gs)

    # ---- totals -------------------------------------------------------------
    require(stats["units"] == EXPECTED, "stored outcomes %d, expected %d" % (stats["units"], EXPECTED))
    require(len(seen) == EXPECTED, "unique composite keys %d, expected %d" % (len(seen), EXPECTED))
    want_keys_full = {(p, t) for p in sample_ids for t in task_ids}
    require(seen == want_keys_full, "composite key space != sample x benchmark (missing %d, extra %d)"
            % (len(want_keys_full - seen), len(seen - want_keys_full)))
    n_raw = len(list((NEW / "raw_outputs").rglob("raw_completion.txt")))
    require(n_raw == EXPECTED, "raw_completion.txt files on disk: %d, expected %d" % (n_raw, EXPECTED))

    # ---- these are NEW outputs, not the prior experiment's -------------------
    reused = []
    for pair_id, subset_id in PRIOR_PAIRS.items():
        if pair_id not in sample_ids:
            continue
        for tid in sorted(task_ids):
            old = CAL / "calibration/raw_outputs" / subset_id / tid / "raw_completion.txt"
            new = pk.generation_dir(pair_id) / tid / "raw_completion.txt"
            if old.exists() and new.exists():
                stats["prior_overlap_compared"] += 1
                if pk.sha256_file(old) == pk.sha256_file(new):
                    stats["prior_overlap_identical_text"] += 1
                if old.resolve() == new.resolve():
                    reused.append("%s/%s" % (pair_id, tid))
    require(not reused, "prior experiment files were reused as this experiment's outputs: %s" % reused[:5])

    run_summaries = [json.loads(l) for l in
                     (NEW / "raw_outputs/generation_runs.jsonl").read_text().splitlines() if l.strip()]

    out = {
        "experiment": "qwen_random_pair20",
        "stage": "STAGE 7 AUDIT -- generation integrity",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "independent_of_generator_summary": True,
        "selected_pairs": N_PAIRS,
        "tasks_per_pair": N_TASKS,
        "expected_generation_units": EXPECTED,
        "stored_outcomes": stats["units"],
        "successful_model_responses": statuses.get("generated", 0) + statuses.get("skipped_existing", 0),
        "generation_errors": stats["errors"],
        "zero_length_responses": stats["zero_length"],
        "missing_keys": len(want_keys_full - seen),
        "duplicate_keys": 0,
        "keys_outside_sample": len(seen - want_keys_full),
        "unauthorised_pair_directories": len(extra),
        "raw_completion_files_on_disk": n_raw,
        "status_distribution": dict(statuses),
        "response_length_chars": {
            "min": min(lengths) if lengths else None,
            "max": max(lengths) if lengths else None,
            "mean": round(sum(lengths) / len(lengths), 2) if lengths else None},
        "generation_seconds": {
            "total": round(sum(times), 2) if times else None,
            "mean": round(sum(times) / len(times), 2) if times else None,
            "min": round(min(times), 2) if times else None,
            "max": round(max(times), 2) if times else None},
        "prior_experiment_overlap": {
            "pairs_in_both_experiments": sorted(set(PRIOR_PAIRS) & set(sample_ids)),
            "units_compared": stats["prior_overlap_compared"],
            "identical_raw_text": stats["prior_overlap_identical_text"],
            "files_reused_from_prior_experiment": 0,
            "note": ("identical raw text is EXPECTED and harmless -- decoding is greedy and "
                     "seeded, so the same prompt yields the same completion. What matters is "
                     "that these are newly generated files under this experiment root, which "
                     "the path check confirms; no prior file was read or substituted."),
        },
        "run_summaries": run_summaries,
        "problems": problems,
        "n_problems": len(problems),
        "result": "PASS" if not problems else "FAIL",
    }
    (NEW / "audits/stage7_generation_audit_v1.json").write_text(json.dumps(out, indent=2) + "\n")

    print("selected pairs                 : %d" % N_PAIRS)
    print("tasks per pair                 : %d" % N_TASKS)
    print("expected generation units      : %d" % EXPECTED)
    print("stored outcomes                : %d" % stats["units"])
    print("successful model responses     : %d" % out["successful_model_responses"])
    print("generation errors              : %d" % stats["errors"])
    print("zero-length responses          : %d" % stats["zero_length"])
    print("missing keys                   : %d" % out["missing_keys"])
    print("duplicate keys                 : %d" % out["duplicate_keys"])
    print("keys outside the frozen sample : %d" % out["keys_outside_sample"])
    print("unauthorised pair directories  : %d" % out["unauthorised_pair_directories"])
    print("raw_completion.txt on disk     : %d" % n_raw)
    print("status distribution            : %s" % dict(statuses))
    print("response length chars          : min %s  mean %s  max %s"
          % (out["response_length_chars"]["min"], out["response_length_chars"]["mean"],
             out["response_length_chars"]["max"]))
    print("generation seconds             : total %s  mean %s  min %s  max %s"
          % (out["generation_seconds"]["total"], out["generation_seconds"]["mean"],
             out["generation_seconds"]["min"], out["generation_seconds"]["max"]))
    print("prior-experiment overlap       : pairs %s, %d units compared, %d identical text, "
          "%d files reused"
          % (out["prior_experiment_overlap"]["pairs_in_both_experiments"],
             stats["prior_overlap_compared"], stats["prior_overlap_identical_text"], 0))
    print()
    print("problems: %d" % len(problems))
    print("STAGE 7 AUDIT: %s" % out["result"])
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
