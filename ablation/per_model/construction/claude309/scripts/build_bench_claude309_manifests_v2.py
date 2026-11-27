#!/usr/bin/env python3
# PER-MODEL STUDY bench_claude309: ported from <SERVER_ROOT>/ablation_dataset_bench95/scripts/build_bench95_manifests_v2.py by build_model_study_bench.py (construction)
# PORTED 2026-11-14 from ablation_dataset_final91/scripts/build_final91_manifests_v2.py (sha256 7c9644a86239e3cf279e7083700678f6ea1f0d9c4635350ab0342d477b440b3c) onto the
# 309-task bench_claude309 kit by port_construction_bench_claude309.py; mechanical path/count substitutions only
# (plus the documented pre-construction-digest adaptation in audit_source_integrity_v2.py), see scripts/PORT_LOG.json.
# PORTED 2026-10-28 from ablation_dataset/scripts/build_final56_manifests_v2.py (sha256 da5972bdfea9f16b) onto the
# 309-task final_dataset kit by port_ablation_scripts_bench_claude309.py; mechanical path/count
# substitutions only, see scripts/PORT_LOG.json.
"""
Stage 10 -- build the 11 per-category manifests for the final-309 RQ1 ablation.

Consumes logs/stage9_build_records.jsonl and emits one manifest per category,
each with exactly 309 rows in the canonical source-manifest order.  Every field
of the source manifest row is carried through verbatim; any field that cannot
be preserved is reported rather than dropped silently (§20).

No model, benchmark program, test or evaluator is executed.
"""

import hashlib
import json
import os
import sys
from pathlib import Path

ROOT = Path("<SERVER_ROOT>/ablation_dataset_bench_claude309")
sys.path.insert(0, str(ROOT / "scripts"))

from bench_claude309_ownership_v2 import CATEGORIES  # noqa: E402

KIT = Path("<SERVER_ROOT>/solved_kit_bench_claude309")
SOURCE_MANIFEST = KIT / "dataset" / "manifest.jsonl"
BUILD_RECORDS = ROOT / "logs" / "stage9_build_records.jsonl"
MANIFESTS = ROOT / "manifests"
INDEX = ROOT / "manifest_index.json"

# Source-manifest fields that name a private evaluation artefact.  They must be
# carried through untouched: the evaluator splices a completion into the
# ORIGINAL masked.py, never into the ablated visible code (§16).
PRIVATE_ARTEFACT_FIELDS = [
    "masked_path", "ground_truth_path", "tests_path",
    "description_path", "metadata_path", "original_path",
    "ground_truth_sha256", "original_sha256", "reconstructed_sha256",
]

# Ablation fields added on top of the source row.
ABLATION_FIELDS = [
    "ablation_variant", "ablation_category_number", "ablation_category_removed",
    "ablation_dataset_size", "source_manifest",
    "original_prompt_path", "final_prompt_path",
    "baseline_visible_code_path", "ablated_visible_code_path",
    "baseline_full_prompt_sha256", "baseline_prompt_prefix_sha256",
    "baseline_visible_code_sha256", "baseline_prompt_suffix_sha256",
    "ablated_full_prompt_sha256", "ablated_visible_code_sha256",
    "prompt_version",
    "ownership_span_count", "owned_byte_count", "option_b_carveout_count",
    "bytes_before", "bytes_after", "bytes_removed", "bytes_changed",
    "edit_count", "declared_operation_count",
    "unexplained_changes", "mask_count",
    "task_program_executed_during_construction",
    "tests_executed_during_construction",
    "model_generation_executed_during_construction",
]

# Large diagnostic fields kept out of the manifest; they live in the build log.
EXCLUDED_FROM_MANIFEST = {"changed_byte_ranges", "unexplained_changed_byte_ranges",
                          "source_row"}


def write_verified(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    data = text.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    if path.read_bytes() != data:
        raise IOError(f"verified write failed for {path}")
    return hashlib.sha256(data).hexdigest()


def write_jsonl_verified(path, rows):
    return write_verified(path, "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))


def main():
    source_rows = [json.loads(l) for l in SOURCE_MANIFEST.read_text().splitlines() if l.strip()]
    canonical_order = [row["task_id"] for row in source_rows]
    source_by_id = {row["task_id"]: row for row in source_rows}
    source_fields = set()
    for row in source_rows:
        source_fields |= set(row)

    records = [json.loads(l) for l in BUILD_RECORDS.read_text().splitlines() if l.strip()]
    by_variant = {}
    for record in records:
        by_variant.setdefault(record["ablation_variant"], {})[record["task_id"]] = record

    problems = []
    dropped_fields = set()
    index = {
        "dataset": "bench_claude309_ablation_dataset_v1",
        "source_manifest": str(SOURCE_MANIFEST),
        "task_count": len(canonical_order),
        "category_count": len(CATEGORIES),
        "expected_variants": len(canonical_order) * len(CATEGORIES),
        "canonical_task_order": canonical_order,
        "ownership_specification": "Option B, approved 2026-08-12",
        "manifests": {},
        "execution_policy": {
            "models_executed": False,
            "task_programs_executed": False,
            "tests_executed": False,
            "evaluators_executed": False,
        },
    }

    print(f"{'variant':<40}{'rows':>6}{'uniq':>6}{'order':>7}  sha256")
    for number, name, variant in CATEGORIES:
        built = by_variant.get(variant, {})
        rows = []
        for task_id in canonical_order:
            record = built.get(task_id)
            if record is None:
                problems.append({"variant": variant, "task_id": task_id,
                                 "problem": "missing build record"})
                continue

            source = source_by_id[task_id]
            row = dict(source)                      # every source field, verbatim
            for key, value in record.items():
                if key in EXCLUDED_FROM_MANIFEST:
                    continue
                if key in source and source[key] != value:
                    problems.append({"variant": variant, "task_id": task_id,
                                     "problem": f"field collision on {key!r}"})
                row[key] = value

            # resolved absolute paths for the private evaluation artefacts
            row["source_task_root"] = str(KIT / "dataset" / "tasks" / task_id)
            for field in PRIVATE_ARTEFACT_FIELDS:
                if field in source and isinstance(source[field], str) \
                        and source[field].startswith("tasks/"):
                    row[f"{field}_absolute"] = str(KIT / "dataset" / source[field])

            row["evaluation_target"] = "original benchmark masked.py"
            row["ablated_code_is_model_facing_context_only"] = True

            missing = source_fields - set(row)
            if missing:
                dropped_fields |= missing
                problems.append({"variant": variant, "task_id": task_id,
                                 "problem": f"source fields lost: {sorted(missing)}"})
            rows.append(row)

        path = MANIFESTS / f"{variant}_manifest_bench_claude309.jsonl"
        digest = write_jsonl_verified(path, rows)

        ids = [r["task_id"] for r in rows]
        order_ok = ids == canonical_order
        if len(rows) != 309 or len(set(ids)) != 309 or not order_ok:
            problems.append({"variant": variant,
                             "problem": f"rows={len(rows)} unique={len(set(ids))} "
                                        f"order_ok={order_ok}"})

        index["manifests"][variant] = {
            "path": str(path),
            "category_number": number,
            "category_removed": name,
            "rows": len(rows),
            "sha256": digest,
            "dataset_root": str(ROOT / "datasets" / variant),
        }
        print(f"{variant:<40}{len(rows):>6}{len(set(ids)):>6}"
              f"{str(order_ok):>7}  {digest[:16]}")

    # cross-manifest agreement
    id_lists = {}
    for variant, meta in index["manifests"].items():
        path = Path(meta["path"])
        id_lists[variant] = [json.loads(l)["task_id"]
                             for l in path.read_text().splitlines() if l.strip()]
    same_ids = len({tuple(v) for v in id_lists.values()}) == 1
    if not same_ids:
        problems.append({"problem": "manifests do not share the same task order"})

    index["all_manifests_share_canonical_order"] = same_ids
    index["source_fields_preserved"] = sorted(source_fields)
    index["source_fields_lost"] = sorted(dropped_fields)
    index_digest = write_verified(INDEX, json.dumps(index, indent=2) + "\n")

    print()
    print(f"manifests written          : {len(index['manifests'])}")
    print(f"rows per manifest          : 309")
    print(f"total manifest rows        : {sum(m['rows'] for m in index['manifests'].values())}")
    print(f"all share canonical order  : {same_ids}")
    print(f"source fields per row      : {len(source_fields)} preserved, "
          f"{len(dropped_fields)} lost")
    print(f"manifest_index.json        : {index_digest[:16]}")
    print(f"problems                   : {len(problems)}")
    for item in problems[:20]:
        print(f"  {item}")
    print("models executed: False | task programs executed: False | "
          "tests executed: False | evaluators executed: False")
    print("RESULT:", "PASS" if not problems else "FAIL")
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
