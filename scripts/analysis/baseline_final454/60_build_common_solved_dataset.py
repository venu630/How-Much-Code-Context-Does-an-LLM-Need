#!/usr/bin/env python3
"""
Build the common-solved benchmark: the tasks solved 5/5 by ALL FOUR baseline
models under the unified extractor.

The source benchmark is read-only. Every task directory is copied byte for
byte and the copy is verified by SHA-256 against the source. Original task
identifiers are preserved so any task remains traceable to the 454-task run.
"""
import hashlib, json, shutil, sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, "scripts/baseline_final454")
import common_final454 as cf

MODELS = [
    ("qwen", "Qwen3-Coder-Next Q8_0", "qwen3-coder-next:q8_0",
     "experiments/qwen_final454/offline_outputs/qwen3_coder_next_q8/qwen_offline_screening_results.jsonl"),
    ("claude", "Claude Sonnet 4.6", "claude-sonnet-4-6",
     "experiments/claude46_final454/offline_outputs/claude46/claude_offline_screening_results.jsonl"),
    ("gpt", "GPT-5.4-mini", "gpt-5.4-mini",
     "experiments/gpt54mini_final454/offline_outputs/gpt54mini/gpt_offline_screening_results.jsonl"),
    ("glm", "GLM-4.5-Air Q5_K_M", "MichelRosselli/GLM-4.5-Air:Q5_K_M",
     "experiments/glm45air_final454/offline_outputs/glm45air_q5km/glm_offline_screening_results.jsonl"),
]

TASK_FILES = ["masked.py", "description.json", "tests.json",
              "ground_truth.py", "original.py", "metadata.json"]

DEST = cf.PROJECT_ROOT / "data/final_benchmark/common_solved_all4"


def sha256_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    results, solved = {}, {}
    for key, title, ident, path in MODELS:
        rows = {r["task_id"]: r for r in (json.loads(l) for l in open(path))}
        results[key] = rows
        solved[key] = {t for t, r in rows.items() if r["full_pass"]}
        print("%-24s solved %d" % (title, len(solved[key])))

    keys = [k for k, _, _, _ in MODELS]
    selected = sorted(set.intersection(*[solved[k] for k in keys]))
    print("\nsolved by all four: %d" % len(selected))

    bench = {r["task_id"]: r for r in cf.read_jsonl(cf.BENCHMARK_MANIFEST)}

    if DEST.exists():
        raise SystemExit("destination already exists, refusing to overwrite: %s" % DEST)

    (DEST / "tasks").mkdir(parents=True)

    manifest_rows, verified, copied_files = [], 0, 0

    for task_id in selected:
        src_row = bench[task_id]
        src_dir = cf.BENCHMARK_ROOT / "tasks" / task_id
        dst_dir = DEST / "tasks" / task_id
        dst_dir.mkdir()

        for name in TASK_FILES:
            s, d = src_dir / name, dst_dir / name
            if not s.exists():
                raise RuntimeError("%s: missing source file %s" % (task_id, name))
            shutil.copy2(s, d)
            if sha256_file(s) != sha256_file(d):
                raise RuntimeError("%s: copy digest mismatch for %s" % (task_id, name))
            verified += 1
            copied_files += 1

        row = dict(src_row)
        for field in ["original_path", "masked_path", "ground_truth_path",
                      "metadata_path", "tests_path", "description_path"]:
            row[field] = "tasks/%s/%s" % (task_id, Path(src_row[field]).name)

        row["source_benchmark"] = str(cf.BENCHMARK_ROOT)
        row["source_task_id"] = task_id
        row["selection_rule"] = "5/5 on all four baseline models"
        row["baseline_evidence"] = {
            key: {
                "model_identifier": ident,
                "passed_tests": results[key][task_id]["passed_tests"],
                "total_tests": results[key][task_id]["total_tests"],
                "full_pass": results[key][task_id]["full_pass"],
                "best_variant": results[key][task_id]["best_variant"],
                "raw_completion_path": results[key][task_id]["raw_completion_path"],
            }
            for key, _, ident, _ in MODELS
        }
        manifest_rows.append(row)

    cf.write_jsonl(DEST / "manifest.jsonl", manifest_rows)

    node = Counter(r["node_type"] for r in manifest_rows)
    pos = Counter(r["mask_position_bin"] for r in manifest_rows)
    cover = Counter(r["mask_covering_test_count"] for r in manifest_rows)

    provenance = {
        "dataset": "common_solved_all4",
        "derived_from": str(cf.BENCHMARK_ROOT),
        "source_task_count": 454,
        "task_count": len(selected),
        "selection_rule": "a task is included only if all four baseline models "
                          "passed all five tests (5/5)",
        "extraction_procedure": "unified extractor, "
                                "scripts/baseline_final454/58a_extract_unified_final454.py",
        "evaluation": {
            "tests_per_task": 5,
            "run_timeout_seconds": 8,
            "pass_criterion": "5 of 5",
            "stdout_comparison": "normalised; non-zero exit fails the test",
        },
        "models": [
            {"family": k, "title": t, "model_identifier": i,
             "solved_in_source_benchmark": len(solved[k])}
            for k, t, i, _ in MODELS
        ],
        "task_ids_preserved_from_source": True,
        "files_per_task": TASK_FILES,
        "copy_verification": "every copied file digest-checked against the source",
        "node_type_distribution": dict(sorted(node.items())),
        "mask_position_distribution": dict(sorted(pos.items())),
        "mask_covering_test_count_distribution": dict(sorted(cover.items())),
        "known_bias": "the intersection inherits every model's weaknesses as an "
                      "exclusion filter, so it over-represents easier constructs "
                      "and earlier mask positions relative to the source benchmark",
    }
    (DEST / "provenance.json").write_text(
        json.dumps(provenance, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print("\nbuilt: %s" % DEST)
    print("tasks: %d   files copied and digest-verified: %d" % (len(selected), verified))
    print("node distribution:     %s" % dict(sorted(node.items())))
    print("position distribution: %s" % dict(sorted(pos.items())))


if __name__ == "__main__":
    main()
