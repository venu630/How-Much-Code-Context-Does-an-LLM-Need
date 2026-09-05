#!/usr/bin/env python3
"""
STAGE 6 -- verify the recovered generation/evaluation pipeline. NO MODEL CALL.

NEW script. It answers one question: does the extractor + evaluator this
experiment is about to use still reproduce the known-correct baseline result?

METHOD (no generation)
  For all 56 common-solved tasks:
    load the FROZEN historical Qwen baseline response from
      common_solved_kit/baseline_generations/qwen/<task>/raw_completion.txt
    apply the CURRENT unified extractor
    splice into the ORIGINAL common_solved_kit masked.py
    run the ORIGINAL five tests through the frozen evaluate_kit.process_one
  Expected: 5/5 on every task, because the 56-task benchmark is by construction
  the subset Qwen already solves 5/5 unablated.

  The prior single-category experiment ran this on 12 stratified tasks. This
  runs all 56 -- the whole population the experiment will report on -- so the
  56/56 baseline anchor is verified rather than sampled.

  Baseline responses are READ ONLY. Nothing is regenerated. If the reproduction
  is not 56/56 the script exits non-zero and pairwise generation must not start.

It also records, from the frozen config and the live endpoint, the exact:
  served model identifier, digest, parameter size, quantization, endpoint,
  temperature, seed, top_k, top_p, num_ctx, num_predict, think/reasoning,
  timeout, retry policy, concurrency, resume rule, prompt construction,
  completion extractor, offline evaluator, output comparator.
The endpoint is touched only through read-only /api/tags and /api/show.

A generator DRY RUN is executed as well: it builds all 616 run rows, verifies
all 616 prompt digests and runs the served-model preflight, without sending a
single generation request.
"""
import argparse
import json
import subprocess
import sys
import time
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
KIT = DA / "common_solved_kit"
NEW = DA / "qwen_random_pair20"

sys.path.insert(0, str(NEW / "scripts"))
sys.dont_write_bytecode = True

import pair_kit_v1 as pk            # noqa: E402

driver = pk.load_kit_module("evaluate_kit.py", "kit_evaluate_kit")

BASELINE_RAW = KIT / "baseline_generations/qwen"
OUT_DIR = NEW / "audits/stage6_baseline_reproduction"
N_TASKS = 56


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true", help="re-run cached evaluations")
    args_cli = ap.parse_args()

    problems = []

    def require(cond, msg):
        if not cond:
            problems.append(msg)
            print("  [FAIL] %s" % msg)

    config = pk.load_config()

    # ---- 1. recovered configuration ---------------------------------------
    gp = config["generation_parameters"]
    recovered = {
        "model_identifier": config["model"]["model_identifier"],
        "model_label": config["model"]["model_label"],
        "quantization": config["model"]["quantization"],
        "api_provider": config["model"]["api_provider"],
        "api_endpoint": config["model"]["api_endpoint"],
        "client_library": config["model"]["client_library"],
        "temperature": gp["temperature"]["sent"],
        "seed": gp["seed"]["sent"],
        "top_k": gp["top_k"]["sent"],
        "top_p": gp["top_p"]["sent"],
        "num_ctx": gp["num_ctx"]["sent"],
        "num_predict": gp["num_predict"]["sent"],
        "stream": gp["stream"]["sent"],
        "keep_alive": gp["keep_alive"]["sent"],
        "think": gp["think"]["sent"],
        "think_supported": gp["think"]["supported"],
        "reasoning": gp["reasoning"]["sent"],
        "reasoning_supported": gp["reasoning"]["supported"],
        "api_timeout_seconds": config["api_timeout_seconds"],
        "retry_policy": config["retry_policy"],
        "concurrency": config["concurrency"],
        "execution_mode": config["execution_mode"],
        "resume_behavior": config["resume_behavior"],
        "prompt_version": config["prompt"]["prompt_version"],
        "prompt_source": config["prompt"]["prompt_source"],
        "prompt_rebuilt": config["prompt"]["prompt_rebuilt"],
        "category_label_exposed_to_model": config["prompt"]["category_label_exposed_to_model"],
        "extractor_identity": config["completion_extraction"]["extractor_identity"],
        "extractor_source": config["completion_extraction"]["extractor_source"],
        "extractor_variant_selection": config["completion_extraction"]["variant_selection"],
        "evaluator_source": config["evaluation"]["evaluator_source"],
        "mask_replacement": config["evaluation"]["mask_replacement"],
        "syntax_check": config["evaluation"]["syntax_check"],
        "execution": config["evaluation"]["execution"],
        "run_timeout_seconds": config["evaluation"]["run_timeout_seconds"],
        "tests_per_task": config["evaluation"]["tests_per_task"],
        "stdout_comparison": config["evaluation"]["stdout_comparison"],
        "task_pass_criterion": config["evaluation"]["task_pass_criterion"],
        "evaluation_target": config["evaluation_target_rule"]["executed_program"],
    }
    require(recovered["model_identifier"] == "qwen3-coder-next:q8_0", "model identifier")
    require(recovered["quantization"] == "Q8_0", "quantization")
    require(recovered["temperature"] == 0, "temperature")
    require(recovered["seed"] == 42, "seed")
    require(recovered["top_k"] == 1, "top_k")
    require(recovered["top_p"] == 1, "top_p")
    require(recovered["num_ctx"] == 32768, "num_ctx")
    require(recovered["num_predict"] == 1024, "num_predict")
    require(recovered["tests_per_task"] == 5, "tests per task")
    require(recovered["run_timeout_seconds"] == 8, "run timeout")
    require("masked.py" in recovered["evaluation_target"], "evaluation target")

    print("RECOVERED QWEN CONFIGURATION")
    for k in ("model_identifier", "quantization", "api_endpoint", "temperature", "seed",
              "top_k", "top_p", "num_ctx", "num_predict", "stream", "keep_alive",
              "think", "reasoning", "api_timeout_seconds", "retry_policy", "concurrency",
              "run_timeout_seconds", "tests_per_task", "task_pass_criterion"):
        print("  %-24s %s" % (k, recovered[k]))
    print("  %-24s %s" % ("extractor", recovered["extractor_identity"]))
    print("  %-24s %s" % ("evaluation target", recovered["evaluation_target"]))
    print()

    # ---- 2. live served-model check (read-only) ---------------------------
    host = recovered["api_endpoint"].split("/api/")[0]
    served = {}
    try:
        with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:
            tags = json.load(r)
        m = next((x for x in tags.get("models", [])
                  if x["name"] == recovered["model_identifier"]), None)
        require(m is not None, "served model %s not found" % recovered["model_identifier"])
        if m:
            det = m.get("details") or {}
            served = {"name": m["name"], "digest": m.get("digest"),
                      "parameter_size": det.get("parameter_size"),
                      "quantization_level": det.get("quantization_level")}
            require(det.get("quantization_level") == "Q8_0", "served quantization is not Q8_0")
            recorded_digest = (config["model"].get("ollama_observed") or {}).get("digest")
            require(recorded_digest == m.get("digest"),
                    "served digest changed since the config was written")
    except Exception as exc:
        require(False, "endpoint probe failed: %r" % exc)
    print("SERVED MODEL  %s  digest %s  %s  %s"
          % (served.get("name"), (served.get("digest") or "")[:16],
             served.get("parameter_size"), served.get("quantization_level")))
    print()

    # ---- 3. no-generation reproduction of the frozen baseline -------------
    man = [json.loads(l) for l in (KIT / "dataset/manifest.jsonl").read_text().splitlines() if l.strip()]
    extractor, extractor_path = driver.load_extractor()
    print("BASELINE REPRODUCTION (no model call)")
    print("  raw responses : %s" % BASELINE_RAW)
    print("  extractor     : %s" % extractor_path)
    print("  target        : ORIGINAL common_solved_kit masked.py + original 5 tests")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    eargs = argparse.Namespace(force=args_cli.force, run_timeout=recovered["run_timeout_seconds"])

    before = {}
    for r in man:
        p = BASELINE_RAW / r["task_id"] / "raw_completion.txt"
        before[r["task_id"]] = pk.sha256_file(p) if p.exists() else None

    full, results, variants = 0, [], Counter()
    t0 = time.perf_counter()
    for r in man:
        tid = r["task_id"]
        troot = KIT / "dataset/tasks" / tid
        row = {
            "task_id": tid,
            "problem_id": r["problem_id"],
            "node_type": r["node_type"],
            "mask_position_bin": r["mask_position_bin"],
            "final_prompt_path": str(KIT / "prompts" / tid / "prompt.txt"),
            "masked_path": str(troot / "masked.py"),
            "tests_path": str(troot / "tests.json"),
        }
        res = driver.process_one(extractor, row, eargs, BASELINE_RAW, OUT_DIR)
        ok = bool(res.get("full_pass"))
        full += ok
        variants[res.get("best_variant")] += 1
        results.append({"task_id": tid, "passed_tests": res.get("passed_tests"),
                        "total_tests": res.get("total_tests"), "full_pass": ok,
                        "best_variant": res.get("best_variant"),
                        "failure_reason": res.get("failure_reason") or ""})
        if not ok:
            print("  [FAIL] %s reproduced %s/%s (%s)"
                  % (tid, res.get("passed_tests"), res.get("total_tests"),
                     res.get("failure_reason")))
    secs = time.perf_counter() - t0

    require(full == N_TASKS, "baseline reproduction is %d/%d, expected %d/%d"
            % (full, N_TASKS, N_TASKS, N_TASKS))
    print("  reproduced 5/5 : %d / %d   (%.1fs)" % (full, N_TASKS, secs))
    print("  winning extraction candidates:")
    for k, v in variants.most_common():
        print("     %-52s %d" % (k, v))

    # frozen responses must be untouched by this check
    after = {}
    for r in man:
        p = BASELINE_RAW / r["task_id"] / "raw_completion.txt"
        after[r["task_id"]] = pk.sha256_file(p) if p.exists() else None
    require(before == after, "frozen baseline raw responses were modified")
    print("  frozen baseline responses unchanged: %s" % (before == after))
    print("  responses regenerated: 0   model calls: 0")
    print()

    # ---- 4. generator dry run (no request) --------------------------------
    print("GENERATOR DRY RUN (builds all run rows, verifies all prompt digests, no request)")
    proc = subprocess.run(
        [sys.executable, str(NEW / "scripts/generate_qwen_pair_v1.py"),
         "--pairs", "all", "--all", "--dry-run"],
        capture_output=True, text=True)
    for line in proc.stdout.strip().splitlines():
        print("  %s" % line)
    if proc.returncode != 0:
        print(proc.stderr.strip()[:2000])
    require(proc.returncode == 0, "generator dry run failed")
    require("units: 616" in proc.stdout, "generator dry run did not plan 616 units")
    require("dry run: no request sent" in proc.stdout, "generator dry run sent a request")

    # ---- 5. off-sample refusal --------------------------------------------
    print()
    print("OFF-SAMPLE REFUSAL CHECK")
    refused = False
    try:
        pk.require_sampled("03+04")     # a real pair, but NOT in the frozen sample
    except RuntimeError:
        refused = True
    require(refused, "an off-sample pair was not refused")
    print("  request for off-sample pair 03+04 refused: %s" % refused)

    out = {
        "experiment": "qwen_random_pair20",
        "stage": "STAGE 6 -- generation/evaluation pipeline verification",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "model_calls_made": 0,
        "baseline_responses_regenerated": 0,
        "recovered_configuration": recovered,
        "served_model": served,
        "baseline_reproduction": {
            "source": str(BASELINE_RAW),
            "extractor": str(extractor_path),
            "evaluation_target": "ORIGINAL common_solved_kit masked.py",
            "tasks_evaluated": N_TASKS,
            "reproduced_full_pass": full,
            "expected_full_pass": N_TASKS,
            "seconds": round(secs, 2),
            "winning_variant_distribution": dict(variants),
            "frozen_responses_unchanged": before == after,
            "per_task": results,
        },
        "generator_dry_run": {
            "units_planned": 616,
            "returncode": proc.returncode,
            "requests_sent": 0,
        },
        "off_sample_pair_refused": refused,
        "problems": problems,
        "result": "PASS" if not problems else "FAIL",
    }
    (NEW / "audits/stage6_pipeline_verification_v1.json").write_text(json.dumps(out, indent=2) + "\n")

    print()
    print("problems: %d" % len(problems))
    print("STAGE 6: %s" % out["result"])
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
