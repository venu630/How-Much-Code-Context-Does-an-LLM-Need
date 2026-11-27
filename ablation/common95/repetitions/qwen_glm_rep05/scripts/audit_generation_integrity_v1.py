#!/usr/bin/env python3
# LOCAL-MODEL REPETITION STUDY local_rep05: ported from <SERVER_ROOT>/ablation_dataset_bench95/rq1_bench95_ablation_execution_v1/scripts/audit_generation_integrity_v1.py by build_local_rep_roots.py (2026-11-17); mechanical substitutions only, see PORT_LOG.json. Same prompts, settings, server launch, extractor, evaluator and pass criterion as run 1.
# PORTED 2026-11-14 from rq1_final91_ablation_execution_v1/scripts/audit_generation_integrity_v1.py onto the 95-task bench95 ablation
# by port_exec_bench95.py; mechanical path/count substitutions plus the adaptations listed in PORT_LOG.json.
# PORTED 2026-10-28 from rq1_final56_ablation_execution_v1/scripts/audit_generation_integrity_v1.py onto the
# 95-task final_dataset ablation by port_exec_scripts_bench95.py; mechanical
# path/count substitutions only, see PORT_LOG.json.
"""
Stage 16 -- generation integrity audit for rq1_bench95_ablation_execution_local_rep05.

LINEAGE
  new     : rq1_bench95_ablation_execution_local_rep05/scripts/audit_generation_integrity_v1.py
  derived : new audit, independent of the generation drivers.
  changes : n/a

This audit deliberately does NOT trust the run logs, the per-run summaries in
generation_runs.jsonl, or the per-category index.jsonl files. It walks the
stored artifacts on disk, rebuilds the expected 2,090 unit keys from the
ablation manifests, and re-derives every count from scratch. A discrepancy
between a log and the artifacts is therefore detectable rather than hidden.

Makes no model calls and executes nothing. Writes only under the experiment's
audits/ and results/ directories.
"""

import argparse
import csv
import hashlib
import json
import statistics
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import ablation_kit_v1 as ak

TRUNCATION_MARKERS = {"length", "max_tokens"}


def sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(
        description="Independent generation integrity audit. No model calls."
    )
    parser.add_argument("--out", default=None)
    opts = parser.parse_args()

    base_config = ak.load_config("qwen")
    audits_dir = Path(base_config["output"]["audits_dir"])
    results_dir = Path(base_config["output"]["results_dir"])
    audits_dir.mkdir(parents=True, exist_ok=True)
    results_dir.mkdir(parents=True, exist_ok=True)

    out_path = Path(opts.out) if opts.out else (
        audits_dir / "generation_integrity_report.txt"
    )

    categories = ak.categories(base_config)

    # Expected unit keys, rebuilt from the manifests rather than from any log.
    expected = {}

    for category in categories:
        for row in ak.build_run_rows(category, verify=False, verify_tests=False):
            expected[(category, row["task_id"])] = row

    conditions = []
    failures = []
    stats_rows = []

    def check(name, actual, required):
        conditions.append((name, actual, required, actual == required))

    check("expected units per model", len(expected), 1045)

    for family in ak.MODEL_FAMILIES:
        config = ak.load_config(family)
        generation_root = Path(config["output"]["generation_dir"])

        sent = {
            key: value["sent"]
            for key, value in config["generation_parameters"].items()
            if value["sent"] is not None
        }

        seen = Counter()
        found = {}
        per_category = defaultdict(list)

        # Walk artifacts on disk, not the index files.
        for meta_path in sorted(generation_root.glob("*/*/generation_metadata.json")):
            try:
                meta = json.loads(meta_path.read_text())
            except Exception as exc:
                failures.append({
                    "model": family, "kind": "unreadable_metadata",
                    "detail": f"{meta_path}: {type(exc).__name__}",
                })
                continue

            key = (meta.get("ablation_variant"), meta.get("task_id"))
            seen[key] += 1
            found[key] = (meta, meta_path)

        counts = {
            "metadata_files": len(seen),
            "duplicate_keys": sum(1 for k, n in seen.items() if n > 1),
            "unknown_keys": sum(1 for k in seen if k not in expected),
            "missing_keys": sum(1 for k in expected if k not in seen),
        }

        raw_present = 0
        raw_nonempty = 0
        digest_ok = 0
        identity_ok = 0
        target_ok = 0
        params_ok = 0
        status_ok = 0
        length_ok = 0

        for key, row in expected.items():
            category, task_id = key

            if key not in found:
                failures.append({
                    "model": family, "kind": "missing_unit",
                    "detail": f"{category}/{task_id}",
                })
                continue

            meta, meta_path = found[key]
            task_dir = meta_path.parent
            raw_path = task_dir / "raw_completion.txt"

            if raw_path.exists():
                raw_present += 1
                raw_text = ak.safe_read(raw_path)

                if raw_text:
                    raw_nonempty += 1
                else:
                    failures.append({
                        "model": family, "kind": "empty_response",
                        "detail": f"{category}/{task_id}",
                    })

                if meta.get("response_len") == len(raw_text):
                    length_ok += 1
                else:
                    failures.append({
                        "model": family, "kind": "response_len_mismatch",
                        "detail": f"{category}/{task_id}",
                    })
            else:
                failures.append({
                    "model": family, "kind": "missing_raw_completion",
                    "detail": f"{category}/{task_id}",
                })

            # The prompt actually sent must still match the manifest digest.
            prompt_path = Path(meta.get("prompt_path", ""))

            if (meta.get("prompt_sha256") == row["prompt_sha256"]
                    and prompt_path.exists()
                    and sha256_file(prompt_path) == row["prompt_sha256"]):
                digest_ok += 1
            else:
                failures.append({
                    "model": family, "kind": "prompt_digest",
                    "detail": f"{category}/{task_id}",
                })

            if meta.get("model_identifier") == config["model_identifier"]:
                identity_ok += 1
            else:
                failures.append({
                    "model": family, "kind": "model_identity",
                    "detail": f"{category}/{task_id}:{meta.get('model_identifier')}",
                })

            target = Path(meta.get("evaluation_target_path", ""))

            if (meta.get("evaluation_target") == ak.EVALUATION_TARGET
                    and target == Path(row["masked_path"])
                    and target.exists()
                    and target.name == "masked.py"
                    and ak.ABLATION_ROOT not in target.parents):
                target_ok += 1
            else:
                failures.append({
                    "model": family, "kind": "evaluation_target",
                    "detail": f"{category}/{task_id}",
                })

            recorded = meta.get("request_parameters", {})

            if all(recorded.get(k) == v for k, v in sent.items()
                   if k in recorded):
                params_ok += 1
            else:
                failures.append({
                    "model": family, "kind": "request_parameters",
                    "detail": f"{category}/{task_id}",
                })

            if meta.get("status") in {"generated", "skipped_existing"}:
                status_ok += 1
            else:
                failures.append({
                    "model": family, "kind": "status",
                    "detail": f"{category}/{task_id}:{meta.get('status')}",
                })

            per_category[category].append(meta)

        check(f"{family}: metadata files", counts["metadata_files"], 1045)
        check(f"{family}: raw responses present", raw_present, 1045)
        check(f"{family}: raw responses non-empty", raw_nonempty, 1045)
        check(f"{family}: response_len matches file", length_ok, 1045)
        check(f"{family}: prompt digests verified", digest_ok, 1045)
        check(f"{family}: model identity correct", identity_ok, 1045)
        check(f"{family}: evaluation target original", target_ok, 1045)
        check(f"{family}: request parameters match config", params_ok, 1045)
        check(f"{family}: generation status valid", status_ok, 1045)
        check(f"{family}: duplicate composite keys", counts["duplicate_keys"], 0)
        check(f"{family}: missing composite keys", counts["missing_keys"], 0)
        check(f"{family}: unknown composite keys", counts["unknown_keys"], 0)
        check(f"{family}: categories with 95 units",
              sum(1 for c in categories if len(per_category[c]) == 95), 11)

        for category in categories:
            metas = per_category[category]
            times = [m["generation_seconds"] for m in metas
                     if isinstance(m.get("generation_seconds"), (int, float))]
            reasons = Counter(
                m.get("done_reason") or m.get("stop_reason")
                or m.get("finish_reason") for m in metas
            )
            truncated = sum(n for r, n in reasons.items()
                            if r in TRUNCATION_MARKERS)

            stats_rows.append({
                "model_family": family,
                "model_name": ak.MODEL_TITLES[family],
                "model_identifier": config["model_identifier"],
                "ablation_variant": category,
                "requests": len(metas),
                "successful": sum(1 for m in metas
                                  if m.get("status") in
                                  {"generated", "skipped_existing"}),
                "errors": sum(1 for m in metas if m.get("status") == "error"),
                "truncated_at_output_cap": truncated,
                "zero_length_responses": sum(1 for m in metas
                                             if m.get("response_len") == 0),
                "total_generation_seconds": round(sum(times), 2),
                "mean_generation_seconds": round(statistics.mean(times), 3)
                if times else 0,
                "median_generation_seconds": round(statistics.median(times), 3)
                if times else 0,
                "max_generation_seconds": round(max(times), 3) if times else 0,
                "mean_response_chars": round(statistics.mean(
                    [m.get("response_len") or 0 for m in metas]), 1),
            })

    total_units = sum(r["requests"] for r in stats_rows)
    total_errors = sum(r["errors"] for r in stats_rows)
    total_truncated = sum(r["truncated_at_output_cap"] for r in stats_rows)

    check("total generation records", total_units, 2090)
    check("total generation errors", total_errors, 0)
    check("audit failures", len(failures), 0)

    stats_path = results_dir / "generation_statistics.csv"

    with stats_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(stats_rows[0]))
        writer.writeheader()
        writer.writerows(stats_rows)

    passed = all(c[3] for c in conditions)

    lines = []
    lines.append("=" * 78)
    lines.append("STAGE 16 -- GENERATION INTEGRITY AUDIT")
    lines.append("=" * 78)
    lines.append(f"experiment    : {ak.EXPERIMENT}")
    lines.append(f"written (UTC) : {datetime.now(timezone.utc).isoformat()}")
    lines.append("")
    lines.append("Counts are re-derived from the stored artifacts. The run logs,")
    lines.append("generation_runs.jsonl and the per-category index.jsonl files are")
    lines.append("deliberately not consulted.")
    lines.append("")
    lines.append("expected: 4 models x 11 categories x 95 tasks = 2,090 units")
    lines.append("")

    for name, actual, required, ok in conditions:
        lines.append(f"  [{'ok ' if ok else 'FAIL'}] {name:<44} {actual} / {required}")

    lines.append("")
    lines.append("-" * 78)
    lines.append("PER-MODEL GENERATION STATISTICS")
    lines.append("-" * 78)
    lines.append(f"  {'model':<24} {'units':>6} {'errors':>7} {'total s':>10} "
                 f"{'mean s':>8} {'median s':>9} {'max s':>8} {'trunc':>6}")

    for family in ak.MODEL_FAMILIES:
        rows = [r for r in stats_rows if r["model_family"] == family]
        times_total = sum(r["total_generation_seconds"] for r in rows)
        units = sum(r["requests"] for r in rows)
        lines.append(
            f"  {ak.MODEL_TITLES[family]:<24} {units:>6} "
            f"{sum(r['errors'] for r in rows):>7} {times_total:>10.1f} "
            f"{times_total / units:>8.2f} "
            f"{statistics.median([r['median_generation_seconds'] for r in rows]):>9.2f} "
            f"{max(r['max_generation_seconds'] for r in rows):>8.2f} "
            f"{sum(r['truncated_at_output_cap'] for r in rows):>6}"
        )

    lines.append("")
    lines.append("-" * 78)
    lines.append("TRUNCATION AT THE 2048-TOKEN OUTPUT CAP, BY CATEGORY")
    lines.append("-" * 78)
    lines.append("The cap is the baseline's own parameter and was not changed.")
    lines.append("")
    lines.append("  " + f"{'category':<42} "
                 + " ".join(f"{fam:>7}" for fam in ak.MODEL_FAMILIES)
                 + f" {'all':>6}")

    for category in categories:
        cells = []
        for family in ak.MODEL_FAMILIES:
            row = next(r for r in stats_rows
                       if r["model_family"] == family
                       and r["ablation_variant"] == category)
            cells.append(row["truncated_at_output_cap"])
        lines.append("  " + f"{category:<42} "
                     + " ".join(f"{c:>7}" for c in cells)
                     + f" {sum(cells):>6}")

    lines.append("  " + f"{'TOTAL':<42} "
                 + " ".join(f"{'':>7}" for _ in ak.MODEL_FAMILIES)
                 + f" {total_truncated:>6}")
    lines.append("")
    lines.append(f"failures recorded: {len(failures)}")

    for failure in failures[:40]:
        lines.append(f"  {failure['model']} {failure['kind']} {failure['detail']}")

    if len(failures) > 40:
        lines.append(f"  ... and {len(failures) - 40} more")

    lines.append("")
    lines.append(f"generation statistics: {stats_path}")
    lines.append("")
    lines.append("model calls: 0 | benchmark executions: 0 | tests executed: 0")
    lines.append("")
    lines.append(f"STAGE 16 GENERATION INTEGRITY: {'PASS' if passed else 'FAIL'}")
    lines.append("=" * 78)

    report = "\n".join(lines) + "\n"
    out_path.write_text(report, encoding="utf-8")

    failures_path = audits_dir / "generation_integrity_failures.jsonl"

    with failures_path.open("w", encoding="utf-8") as handle:
        for failure in failures:
            handle.write(json.dumps(failure, ensure_ascii=False) + "\n")

    print(report)
    print("report:", out_path)

    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
