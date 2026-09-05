#!/usr/bin/env python3
"""
Script lineage record for qwen_random_pair20.

Section 4 of the experiment brief: for every script copied or adapted from a
frozen source, record the new path, the source path, the source SHA-256, the new
SHA-256, the changes made and the reason. This script computes those hashes from
disk -- none is transcribed by hand -- and additionally re-verifies that every
named SOURCE file still carries the digest the Stage 0 provenance recorded, so
"0 historical source files modified" is re-evidenced each time the record is
regenerated.

Re-runnable at any stage; it only ever writes scripts/script_provenance_v1.json
and scripts/script_provenance_v1.csv.
"""
import csv
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
NEW = DA / "qwen_random_pair20"
STAGE0 = NEW / "source_provenance/stage0_source_provenance_v1.json"

CAL = DA / "qwen_combination_error_calibration/scripts"
RQ1 = DA / "ablation_dataset/rq1_final56_ablation_execution_v1/scripts"
KITS = DA / "common_solved_kit/scripts"
ABS = DA / "ablation_dataset/scripts"

# new_relpath, source_path (None = original work), changes, reason
RECORDS = [
    ("scripts/stage0_audit_sources_v1.py", None,
     "new file",
     "Stage 0 environment and source audit; hashes every input this experiment "
     "depends on and cross-checks it against the previous experiment's record."),

    ("scripts/stage1_recover_atomic_v1.py", None,
     "new file",
     "Stage 1 programmatic recovery of the 11 atomic Qwen errors and atomic token "
     "reductions, with three independent derivations of correct_i required to agree."),

    ("scripts/stage2_enumerate_pairs_v1.py", None,
     "new file",
     "Stage 2 enumeration of the 55 unordered pairs. Contains no RNG, so the "
     "population is provably fixed before any draw."),

    ("scripts/stage3_sample_pairs_v1.py", None,
     "new file",
     "Stage 3 random draw. The only file in the experiment that calls an RNG; "
     "refuses to overwrite an existing frozen sample."),

    ("scripts/stage4_make_config_v1.py", None,
     "new file",
     "Builds configs/qwen_pair_experiment_v1.json by copying every generation, "
     "extraction and evaluation parameter verbatim out of the frozen ablation "
     "config rather than hand-typing them, plus a live read-only endpoint preflight."),

    ("scripts/pair_ownership_v1.py", CAL / "combination_ownership_v1.py",
     "NONE -- byte-identical copy (source and new SHA-256 are equal)",
     "The validated multi-category composition engine. Copied rather than imported "
     "across experiments so this experiment is self-contained and cannot be affected "
     "by later edits to the calibration tree. It imports the FROZEN "
     "ablation_dataset/scripts/final56_ownership_v2.py, so the per-category edit "
     "semantics remain the released ones."),

    ("scripts/pair_kit_v1.py", CAL / "combination_kit_v1.py",
     "(1) experiment root, name and config path retargeted to qwen_random_pair20; "
     "(2) the three-batch layout removed -- one flat batch, so batch_root(), the "
     "BATCHES tuple and the threaded `batch` argument are gone; "
     "(3) unit of work is (pair_id, task_id), with pair_key 'p06_07' as the "
     "filesystem form of pair_id '06+07'; "
     "(4) per-pair manifests moved under manifests/pairs/ so they cannot collide "
     "with the frozen population and sample manifests; "
     "(5) build_run_rows now also asserts sample membership and that the manifest "
     "declares exactly the two categories of the pair; "
     "(6) token fields made optional. "
     "UNCHANGED: the evaluation-target rule and every frozen helper, which are "
     "imported from ablation_kit_v1, not reimplemented.",
     "Run-row construction for (pair, task). The sample-membership assertion is the "
     "mechanical guarantee behind 'no pair outside the frozen random sample was "
     "executed': an unsampled pair cannot acquire run rows at all."),

    ("scripts/stage4_build_pair_datasets_v1.py", CAL / "stage5_build_combination_datasets_v1.py",
     "(1) input is the FROZEN Stage 3 sample manifest with its SHA-256 verified, "
     "not a free-form proposal CSV; "
     "(2) three-batch layout removed; "
     "(3) inline tokenizer counting REMOVED -- token measurement is Stage 5 and "
     "operates on the materialised files, so the stage boundary is real; "
     "(4) added the engine-fidelity preflight (616 single-category comparisons "
     "against the released frozen variants); "
     "(5) added per-task re-hashing of original.py and ground_truth.py against the "
     "frozen manifest; "
     "(6) added the explicit 'no unrequested third category' span check. "
     "UNCHANGED: construction rule, Option A composition semantics, prompt splice, "
     "fsync-and-read-back write, evaluation-target rule.",
     "Materialises the 11 x 56 pairwise variants directly from the baseline in one "
     "pass. The fidelity preflight is what lets the builder claim it uses the frozen "
     "edit plans rather than merely assert it."),

    ("scripts/stage4_audit_construction_v1.py", None,
     "new file",
     "Independent Stage 4 audit. Shares no code with the builder beyond the frozen "
     "engine and reads none of the builder's own outputs to decide anything, so a "
     "builder bug that also corrupted its audit record would still be caught."),

    ("scripts/stage5_count_pair_tokens_v1.py", None,
     "new file",
     "Stage 5 token measurement. Reproduces the released masked.py totals, the 616 "
     "released single-category counts and the prior prompt-visible audit before "
     "measuring anything new, so the tokenizer is proven to be the same instrument."),

    ("scripts/generate_qwen_pair_v1.py", CAL / "generate_qwen_combination_v1.py",
     "(1) unit of work is (pair_id, task_id), output under raw_outputs/<pair_key>/; "
     "(2) --batch removed, --subsets becomes --pairs; "
     "(3) every requested pair is checked for membership of the frozen Stage 3 "
     "sample and the sample digest re-verified before any request is sent; "
     "(4) a full run asserts the expected 11 x 56 = 616 unit count up front; "
     "(5) run_id and timestamp added to the per-unit metadata. "
     "UNCHANGED: decoding parameters, request structure, retry policy, sequential "
     "concurrency-1 execution, the prompt digest gate and the resume rule. The "
     "frozen kit generate_qwen.call_ollama still builds every payload.",
     "Generation driver for the 616 pair units. The membership check and the unit "
     "count assertion make 'no pair outside the frozen sample was executed' a "
     "property of the code rather than of the operator."),

    ("scripts/evaluate_pair_v1.py", CAL / "evaluate_combination_v1.py",
     "(1) unit of work is (pair_id, task_id), per-pair raw and output directories; "
     "(2) --batch removed, --subsets becomes --pairs; "
     "(3) sample membership enforced as in the generator; "
     "(4) token columns dropped from the long row -- Stage 5 owns token data and it "
     "is joined by pair_id downstream rather than duplicated here. "
     "UNCHANGED: the extractor, evaluation target semantics, 8s timeout, stdout "
     "comparator, best-variant selection and the 5-of-5 criterion, all of which "
     "come from the imported frozen evaluate_kit.process_one.",
     "Offline evaluation. No scoring logic is reimplemented; process_one performs "
     "every scoring decision against the ORIGINAL benchmark masked.py."),

    ("scripts/stage6_verify_pipeline_v1.py", None,
     "new file",
     "Stage 6 no-generation pipeline verification: reproduces the frozen Qwen "
     "baseline on all 56 tasks (the prior experiment sampled 12), re-hashes the "
     "frozen responses to prove they were not touched, dry-runs the generator over "
     "all 616 units, and asserts an off-sample pair is refused."),

    ("scripts/stage7_audit_generation_v1.py", None,
     "new file",
     "Stage 7 generation integrity audit. Reads the raw outputs on disk rather than "
     "the generator's own run summary, so a generator that miscounted its own work "
     "would still be caught."),

    ("scripts/stage8_audit_evaluation_v1.py", None,
     "new file",
     "Stage 8 evaluation integrity audit. Recounts task-level correctness from the "
     "five per-test booleans rather than trusting fully_correct, and re-checks the "
     "evaluation-target rule on every one of the 616 records."),

    ("scripts/stage9_analyse_pairs_v1.py", None,
     "new file",
     "Stage 9 pair errors, implied beta and the size-2 summary. Recounts correct_S "
     "from the per-test booleans, applies no clipping to beta, preserves negative "
     "beta, and uses numpy linear percentiles throughout."),

    ("scripts/stage10_independent_audit_v1.py", None,
     "new file",
     "Stage 10 independent recalculation. Rebuilds correct_S from the 616 per-task "
     "evaluator JSON files, e_i from the released per-task results, and every token "
     "total by re-tokenising from disk -- reading none of the Stage 5/9 outputs to "
     "compute anything -- then requires 0 mismatches. Also writes the section 31 "
     "random-sample audit."),

    ("scripts/record_script_provenance_v1.py", None,
     "new file",
     "This lineage record."),
]

# Frozen sources that must not have changed, beyond those named above.
WATCH = [
    ABS / "final56_ownership_v2.py",
    RQ1 / "ablation_kit_v1.py",
    RQ1 / "generate_common_v1.py",
    KITS / "generate_qwen.py",
    KITS / "evaluate_kit.py",
    KITS / "58a_extract_unified_final454.py",
]


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    stage0 = {it["exact_path"]: it["sha256"] for it in json.load(STAGE0.open())["items"]}
    problems = []
    rows = []

    for rel, src, changes, reason in RECORDS:
        new_path = NEW / rel
        if not new_path.exists():
            problems.append("missing new script %s" % new_path)
            continue
        new_sha = sha256_file(new_path)
        if src is None:
            rows.append(dict(new_script_path=str(new_path), source_script_path="",
                             source_sha256="", new_sha256=new_sha,
                             byte_identical_copy="", changes=changes, reason=reason))
            continue
        if not src.exists():
            problems.append("missing source script %s" % src)
            continue
        src_sha = sha256_file(src)
        recorded = stage0.get(str(src))
        if recorded and recorded != src_sha:
            problems.append("SOURCE MODIFIED since Stage 0: %s" % src)
        rows.append(dict(new_script_path=str(new_path), source_script_path=str(src),
                         source_sha256=src_sha, new_sha256=new_sha,
                         byte_identical_copy=str(src_sha == new_sha),
                         changes=changes, reason=reason))

    watch = []
    for p in WATCH:
        sha = sha256_file(p)
        recorded = stage0.get(str(p))
        unchanged = None if recorded is None else (recorded == sha)
        if unchanged is False:
            problems.append("WATCHED FROZEN FILE MODIFIED: %s" % p)
        watch.append(dict(path=str(p), sha256=sha, stage0_sha256=recorded or "",
                          unchanged_since_stage0=unchanged))

    out = {
        "experiment": "qwen_random_pair20",
        "record": "script lineage (experiment brief section 4)",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "rule": ("no historical script, dataset, manifest, config, evaluator, generator or "
                 "result is modified; anything reused is copied into "
                 "qwen_random_pair20/scripts/ under a new versioned filename and only the "
                 "copy is edited"),
        "scripts": rows,
        "watched_frozen_files": watch,
        "historical_files_modified": 0 if not problems else len(problems),
        "problems": problems,
        "status": "PASS" if not problems else "FAIL",
    }
    (NEW / "scripts/script_provenance_v1.json").write_text(json.dumps(out, indent=2) + "\n")
    with (NEW / "scripts/script_provenance_v1.csv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["new_script_path", "source_script_path",
                                           "source_sha256", "new_sha256",
                                           "byte_identical_copy", "changes", "reason"])
        w.writeheader()
        w.writerows(rows)

    print("scripts recorded            : %d" % len(rows))
    print("  original work             : %d" % sum(1 for r in rows if not r["source_script_path"]))
    print("  byte-identical copies     : %d" % sum(1 for r in rows if r["byte_identical_copy"] == "True"))
    print("  adapted copies            : %d" % sum(1 for r in rows if r["byte_identical_copy"] == "False"))
    n_unchanged = sum(1 for w in watch if w["unchanged_since_stage0"] is True)
    n_uncovered = sum(1 for w in watch if w["unchanged_since_stage0"] is None)
    print("watched frozen files        : %d  (unchanged since Stage 0: %d, "
          "modified: %d, not covered by Stage 0: %d)"
          % (len(watch), n_unchanged,
             sum(1 for w in watch if w["unchanged_since_stage0"] is False), n_uncovered))
    for w in watch:
        if w["unchanged_since_stage0"] is None:
            print("   NOTE not in the Stage 0 item list, hash recorded here as a baseline: %s"
                  % w["path"])
    print("historical files modified   : %d" % out["historical_files_modified"])
    print()
    for r in rows:
        if r["source_script_path"]:
            print("%s" % Path(r["new_script_path"]).name)
            print("   from %s" % r["source_script_path"])
            print("   src sha %s" % r["source_sha256"])
            print("   new sha %s   byte-identical: %s" % (r["new_sha256"], r["byte_identical_copy"]))
    print()
    print("STATUS: %s" % out["status"])
    for p in problems:
        print("  ! %s" % p)
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
