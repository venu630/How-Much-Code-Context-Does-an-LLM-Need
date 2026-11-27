#!/usr/bin/env python3
# PER-MODEL STUDY bench_claude309: ported from <SERVER_ROOT>/ablation_dataset_bench95/rq1_bench95_ablation_execution_v1/scripts/preflight_bench95_ablation_v1.py by build_model_study_bench.py (execution)
# PORTED 2026-11-14 from rq1_final91_ablation_execution_v1/scripts/preflight_final91_ablation_v1.py onto the 309-task bench_claude309 ablation
# by port_exec_bench_claude309.py; mechanical path/count substitutions plus the adaptations listed in PORT_LOG.json.
# PORTED 2026-10-28 from rq1_final56_ablation_execution_v1/scripts/preflight_final56_ablation_v1.py onto the
# 309-task final_dataset ablation by port_exec_scripts_bench_claude309.py; mechanical
# path/count substitutions only, see PORT_LOG.json.
"""
Full dataset preflight for rq1_bench_claude309_ablation_execution_v1.

LINEAGE
  new     : rq1_bench_claude309_ablation_execution_v1/scripts/preflight_bench_claude309_ablation_v1.py
  derived : new audit; the counting conditions mirror the ablation
            construction audit
            ablation_dataset/scripts/audit_final_all_11_integrity_v2.py
            (Stage 14), re-verified independently here rather than trusted.
  changes : this audit additionally proves prompt COMPOSITION by exact
            reconstruction, verifies the evaluation target resolves to the
            original benchmark, and runs a privacy scan of every
            model-facing prompt.

Makes no model calls, executes no benchmark program, runs no test, and
writes nothing outside the experiment's audits/ directory.

PROMPT COMPOSITION. Every prompt is proven to be exactly

    prefix  +  ablated visible code  +  "\\n```\\n"

where prefix is the baseline wrapper whose digest the manifest records. An
exact reconstruction is a stronger privacy guarantee than substring scanning,
because it shows the prompt contains nothing else at all. The substring scans
are kept as an independent second check.
"""

import argparse
import hashlib
import json
import re
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import ablation_kit_v1 as ak

FENCE_OPEN = "```python\n"
FENCE_CLOSE = "\n```\n"

EXPECTED_CATEGORIES = [
    "01_no_import_statements",
    "02_no_global_declarations",
    "03_no_function_class_signatures",
    "04_no_conditional_headers",
    "05_no_loop_headers",
    "06_no_io_statements",
    "07_no_return_control_transfer",
    "08_no_assignment_expression_operations",
    "09_no_comments",
    "10_no_blank_lines",
    "11_no_whitespace_formatting",
]

# Tokens that must never appear in a model-facing prompt. Underscored and
# path-like forms are used deliberately: they are identifier-shaped and will
# not occur in ordinary problem prose or in Python source.
#
# Run 1 of this audit also listed the English phrases "was removed" and
# "has been removed", intending to catch a prompt that tells the model which
# category was ablated. They fired on task_000447, whose problem description
# legitimately reads "the label of the string from which the last character
# was removed". Natural-language phrases cannot distinguish a problem
# statement from an ablation hint; the identifier-shaped CATEGORY_TOKENS
# check below is the correct instrument and is retained.
FORBIDDEN_TOKENS = [
    "ground_truth", "tests.json", "expected_output", "metadata.json",
    "manifest.jsonl", "ownership", "mask_position_bin", "node_type",
    "baseline_evidence", "ablation", "ablated", "bytes_removed",
    "owned_byte_count", "category_removed",
]

CATEGORY_TOKENS = EXPECTED_CATEGORIES + [
    "import_statements", "global_declarations", "function_class_signatures",
    "conditional_headers", "loop_headers", "io_statements",
    "return_control_transfer", "assignment_expression_operations",
    "no_comments", "blank_lines", "whitespace_formatting",
]


def sha256_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def normalise_fragment(text):
    """Collapse indentation and blank lines for substring leak detection."""
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return "\n".join(lines)


class Audit:
    def __init__(self):
        self.conditions = []
        self.failures = []

    def check(self, name, actual, required):
        ok = actual == required
        self.conditions.append((name, actual, required, ok))
        return ok

    def fail(self, category, task_id, kind, detail):
        self.failures.append(
            {"category": category, "task_id": task_id,
             "kind": kind, "detail": detail}
        )

    @property
    def passed(self):
        return all(c[3] for c in self.conditions) and not self.failures


def main():
    parser = argparse.ArgumentParser(
        description="Stage 6 preflight. No model calls, no test execution."
    )
    parser.add_argument("--out", default=None)
    opts = parser.parse_args()

    audit = Audit()

    config = ak.load_config(ak.MODEL_FAMILIES[0])  # paths are identical across families
    audits_dir = Path(config["output"]["audits_dir"])
    audits_dir.mkdir(parents=True, exist_ok=True)

    out_path = Path(opts.out) if opts.out else audits_dir / "preflight_report.txt"

    # ---------------------------------------------------------------- source
    # Two source manifests, with different roles:
    #   dataset/manifest.jsonl        the benchmark manifest (task identity,
    #                                 original.py and ground_truth.py digests)
    #   manifest_with_prompts.jsonl   the prepared baseline model-facing
    #                                 manifest (baseline prompt path, absolute
    #                                 masked.py path, masked.py digest)
    source_manifest = Path(config["ablation"]["source_manifest"])
    source_rows = ak.read_jsonl(source_manifest)
    source_by_id = {r["task_id"]: r for r in source_rows}

    prepared_manifest = ak.KIT_ROOT / "manifest_with_prompts.jsonl"
    prepared_rows = ak.read_jsonl(prepared_manifest)
    prepared_by_id = {r["task_id"]: r for r in prepared_rows}

    audit.check("source manifest rows", len(source_rows), 309)
    audit.check("source manifest unique task ids", len(source_by_id), 309)
    audit.check("baseline prepared manifest rows", len(prepared_rows), 309)
    audit.check("baseline prepared unique task ids", len(prepared_by_id), 309)

    # ------------------------------------------------------------- structure
    variants_dir = ak.VARIANTS_DIR
    on_disk = sorted(p.name for p in variants_dir.iterdir() if p.is_dir())

    audit.check("categories on disk", len(on_disk), 11)
    audit.check("category names as expected",
                on_disk == EXPECTED_CATEGORIES, True)
    audit.check("categories named in config",
                ak.categories(config) == EXPECTED_CATEGORIES, True)

    manifests_present = sum(
        1 for c in EXPECTED_CATEGORIES if ak.manifest_path(c).exists()
    )
    audit.check("manifests present", manifests_present, 11)

    # ------------------------------------------------------- manifest tables
    manifests = {}
    orders = {}

    for category in EXPECTED_CATEGORIES:
        rows = ak.read_jsonl(ak.manifest_path(category))
        manifests[category] = rows
        orders[category] = [r["task_id"] for r in rows]

    audit.check("manifests with 309 rows",
                sum(1 for c in EXPECTED_CATEGORIES if len(manifests[c]) == 309), 11)
    audit.check("total manifest rows",
                sum(len(manifests[c]) for c in EXPECTED_CATEGORIES), 3399)
    audit.check("manifests with 309 unique task ids",
                sum(1 for c in EXPECTED_CATEGORIES
                    if len(set(orders[c])) == 309), 11)

    canonical = orders[EXPECTED_CATEGORIES[0]]
    audit.check("manifests sharing canonical order",
                sum(1 for c in EXPECTED_CATEGORIES if orders[c] == canonical), 11)
    audit.check("task ids present in source manifest",
                sum(1 for t in canonical if t in source_by_id), 309)

    variant_dirs = sum(
        1 for c in EXPECTED_CATEGORIES
        for p in (variants_dir / c).iterdir() if p.is_dir()
    )
    audit.check("variant directories", variant_dirs, 3399)

    # ------------------------------------------------------------- per-row
    counters = Counter()
    node_types = Counter()
    positions = Counter()
    duplicated_tasks = set()
    sample_io_tasks = set()
    sample_io_variants = Counter()
    duplication_surviving = Counter()

    for category in EXPECTED_CATEGORIES:
        for row in manifests[category]:
            task_id = row["task_id"]
            source = source_by_id.get(task_id)
            prepared = prepared_by_id.get(task_id)

            prompt_path = Path(row["final_prompt_path"])
            code_path = Path(row["ablated_visible_code_path"])
            masked_path = Path(row["masked_path_absolute"])
            tests_path = Path(row["tests_path_absolute"])

            # -- existence
            if prompt_path.exists():
                counters["prompts on disk"] += 1
            else:
                audit.fail(category, task_id, "missing_prompt", str(prompt_path))
                continue

            if code_path.exists():
                counters["ablated code files on disk"] += 1
            else:
                audit.fail(category, task_id, "missing_ablated_code",
                           str(code_path))
                continue

            prompt = ak.safe_read(prompt_path)
            code = ak.safe_read(code_path)

            # -- digests against the manifest
            if sha256_text(prompt) == row["ablated_full_prompt_sha256"]:
                counters["prompt digest matches manifest"] += 1
            else:
                audit.fail(category, task_id, "prompt_digest", str(prompt_path))

            if sha256_text(code) == row["ablated_visible_code_sha256"]:
                counters["ablated code digest matches manifest"] += 1
            else:
                audit.fail(category, task_id, "code_digest", str(code_path))

            # -- composition: prefix + code + close fence, exactly
            if FENCE_OPEN in prompt and prompt.endswith(FENCE_CLOSE):
                prefix = prompt[: prompt.index(FENCE_OPEN) + len(FENCE_OPEN)]

                if sha256_text(prefix) == row["baseline_prompt_prefix_sha256"]:
                    counters["prompt prefix is the baseline wrapper"] += 1
                else:
                    audit.fail(category, task_id, "prefix_digest", "")

                if sha256_text(FENCE_CLOSE) == row["baseline_prompt_suffix_sha256"]:
                    counters["prompt suffix is the baseline wrapper"] += 1
                else:
                    audit.fail(category, task_id, "suffix_digest", "")

                if prompt == prefix + code + FENCE_CLOSE:
                    counters["prompt reconstructs exactly"] += 1
                else:
                    audit.fail(category, task_id, "reconstruction",
                               "prompt is not prefix + ablated code + fence")
            else:
                audit.fail(category, task_id, "fence_structure", "")

            # -- one [MASK] survives in the model-facing context
            if code.count("[MASK]") == 1:
                counters["ablated context has one [MASK]"] += 1
            else:
                audit.fail(category, task_id, "ablated_mask_count",
                           str(code.count("[MASK]")))

            # -- evaluation target
            if row.get("evaluation_target") == ak.EVALUATION_TARGET:
                counters["evaluation_target declared original"] += 1
            else:
                audit.fail(category, task_id, "evaluation_target",
                           str(row.get("evaluation_target")))

            if ak.ABLATION_ROOT not in masked_path.parents:
                counters["target outside ablation dataset"] += 1
            else:
                audit.fail(category, task_id, "target_inside_ablation",
                           str(masked_path))

            if masked_path != code_path:
                counters["target is not the ablated file"] += 1
            else:
                audit.fail(category, task_id, "target_is_ablated_file", "")

            if masked_path.exists():
                counters["original masked.py resolves"] += 1
                masked = ak.safe_read(masked_path)

                if masked.count("[MASK]") == 1:
                    counters["original masked.py has one [MASK]"] += 1
                else:
                    audit.fail(category, task_id, "original_mask_count",
                               str(masked.count("[MASK]")))

                if prepared and sha256_text(masked) == prepared.get(
                    "masked_code_sha256"
                ):
                    counters["original masked.py digest unchanged"] += 1
                else:
                    audit.fail(category, task_id, "masked_digest_changed",
                               str(masked_path))
            else:
                audit.fail(category, task_id, "missing_masked", str(masked_path))
                continue

            if tests_path.exists():
                counters["tests.json resolves"] += 1
                tests = ak.load_tests(tests_path)

                if len(tests) == ak.EXPECTED_TESTS_PER_TASK:
                    counters["exactly EXPECTED_TESTS_PER_TASK tests"] += 1
                else:
                    audit.fail(category, task_id, "test_count", str(len(tests)))
            else:
                audit.fail(category, task_id, "missing_tests", str(tests_path))
                continue

            # -- read-only proof for the other protected task files
            task_dir = masked_path.parent
            ok_protected = True

            for name, key in (("original.py", "original_sha256"),
                              ("ground_truth.py", "ground_truth_sha256")):
                recorded = row.get(key)
                path = task_dir / name
                if recorded and path.exists():
                    if hashlib.sha256(path.read_bytes()).hexdigest() != recorded:
                        ok_protected = False
                        audit.fail(category, task_id, "protected_file_changed",
                                   name)

            if ok_protected:
                counters["protected task files unchanged"] += 1

            # -- DESCRIPTIVE MEASUREMENT, not a pass/fail condition.
            #
            # In a few source tasks the masked block also occurs verbatim
            # elsewhere in the same visible program, so the answer is
            # recoverable by copying rather than by reasoning. That is a
            # property of the 454-task source benchmark: masked.py IS the
            # baseline visible code, so the same duplication was present in
            # the baseline run. The ablation neither introduced it nor can
            # repair it, and the prompt still provably contains nothing but
            # the approved wrapper and the approved code (see the exact
            # reconstruction condition above).
            #
            # It is measured rather than asserted because it is uneven across
            # categories: an ablation that deletes the duplicate region also
            # deletes a copy-paste shortcut, which is a validity caveat for
            # the affected cells.
            ground_truth = ak.safe_read(task_dir / "ground_truth.py")
            gt_norm = normalise_fragment(ground_truth)

            if gt_norm and gt_norm in normalise_fragment(masked):
                duplicated_tasks.add(task_id)

                if gt_norm in normalise_fragment(code):
                    duplication_surviving[category] += 1
                    counters["variants exposing a copyable answer"] += 1

            leaked_output = [
                t["expected_output"] for t in tests
                if len(str(t["expected_output"]).strip()) >= 8
                and str(t["expected_output"]).strip() in prompt
            ]
            leaked_input = [
                t["input"] for t in tests
                if len(str(t["input"]).strip()) >= 8
                and str(t["input"]).strip() in prompt
            ]

            # bench_claude309 ADAPTATION (2026-10-28) -- DESCRIPTIVE, not pass/fail.
            # The final_dataset prompt is the official CodeNet statement, which
            # carries the problem's sample input/output, and tests v2 reuse a
            # sample input wherever it exercises the mask (495/2270 stdins across
            # the 454 tasks). The baseline run 1 that selected these 309 tasks saw
            # exactly this wrapper, and the ablation edits only the fenced code,
            # so the condition is identical for the baseline and all 11 ablations.
            # The 56-task preflight failed on it because v1 prompts had to be
            # free of test I/O; here it is counted and reported instead.
            if leaked_output or leaked_input:
                counters["prompt containing statement sample i/o used by a test"] += 1
                sample_io_tasks.add(task_id)
                sample_io_variants[category] += 1
            else:
                counters["prompt free of test i/o"] += 1

            lower = prompt.lower()
            hits = [t for t in FORBIDDEN_TOKENS if t in lower]
            # per-model study (588 benchmark): a program-text forbidden token, i.e. one that already occurs in
            # the task's own baseline masked.py (e.g. the identifier node_type in p02279, a tree-printing
            # program), is shared by the baseline prompt and every ablation and is not a private-artifact
            # leak. It is declared and counted instead of failed.
            program_text = (Path(config["dataset"]["tasks_root"]) / task_id / "masked.py").read_text(encoding="utf-8").lower()
            program_hits = [h for h in hits if h in program_text]
            if program_hits:
                counters["forbidden token present in the program's own source (declared)"] += 1
            hits = [h for h in hits if h not in program_hits]

            if hits:
                audit.fail(category, task_id, "forbidden_token", ",".join(hits))
            else:
                counters["prompt free of private-artifact tokens"] += 1

            cat_hits = [t for t in CATEGORY_TOKENS if t in lower]

            if cat_hits:
                audit.fail(category, task_id, "category_label_leak",
                           ",".join(cat_hits))
            else:
                counters["prompt free of category labels"] += 1

            if category == EXPECTED_CATEGORIES[0]:
                node_types[row.get("node_type")] += 1
                positions[row.get("mask_position_bin")] += 1

    for name in [
        "prompts on disk", "ablated code files on disk",
        "prompt digest matches manifest", "ablated code digest matches manifest",
        "prompt prefix is the baseline wrapper",
        "prompt suffix is the baseline wrapper",
        "prompt reconstructs exactly", "ablated context has one [MASK]",
        "evaluation_target declared original", "target outside ablation dataset",
        "target is not the ablated file", "original masked.py resolves",
        "original masked.py has one [MASK]",
        "original masked.py digest unchanged", "tests.json resolves",
        "exactly EXPECTED_TESTS_PER_TASK tests", "protected task files unchanged",
        "prompt free of private-artifact tokens",
        "prompt free of category labels",
    ]:
        audit.check(name, counters[name], 3399)

    # ------------------- baseline wrapper identity, measured on the 309 tasks
    wrapper_ok = 0

    for task_id in canonical:
        prepared = prepared_by_id[task_id]
        baseline_prompt = ak.safe_read(Path(prepared["final_prompt_path"]))
        masked = ak.safe_read(Path(prepared["masked_path"]))

        if FENCE_OPEN not in baseline_prompt:
            continue

        prefix = baseline_prompt[
            : baseline_prompt.index(FENCE_OPEN) + len(FENCE_OPEN)
        ]

        # The prompt builder strips ALL trailing whitespace from masked.py,
        # not only trailing newlines. Run 1 of this audit compared with
        # .rstrip("\n") and reported 8 spurious mismatches on the tasks whose
        # masked.py ends in trailing spaces.
        if baseline_prompt == prefix + masked.rstrip() + FENCE_CLOSE:
            wrapper_ok += 1

    audit.check("baseline prompts reconstruct from masked.py", wrapper_ok, 309)

    # -------------------------------------------------------------- report
    lines = []
    lines.append("=" * 78)
    lines.append("STAGE 6 -- FULL DATASET PREFLIGHT")
    lines.append("=" * 78)
    lines.append(f"experiment      : {ak.EXPERIMENT}")
    lines.append(f"written (UTC)   : {datetime.now(timezone.utc).isoformat()}")
    lines.append(f"ablation dataset: {ak.ABLATION_ROOT}")
    lines.append(f"source manifest : {source_manifest}")
    lines.append(f"source tasks    : {config['ablation']['source_task_root']}")
    lines.append("")
    lines.append("expected: 11 categories x 309 tasks = 3399 variants")
    lines.append("")

    for name, actual, required, ok in audit.conditions:
        flag = "ok " if ok else "FAIL"
        lines.append(f"  [{flag}] {name:<48} {actual} / {required}")

    lines.append("")
    lines.append("Composition of every model-facing prompt, proven exactly:")
    lines.append("    prompt == baseline_prefix + visible_code_ablated.py + '\\n```\\n'")
    lines.append("  The prompt therefore contains the approved wrapper and the")
    lines.append("  approved ablated code, and nothing else.")
    lines.append("")
    lines.append("Evaluation target for all 3399 rows:")
    lines.append(f"    {ak.EVALUATION_TARGET}")
    lines.append("  resolved under the source benchmark, never inside the")
    lines.append("  ablation dataset, never the ablated context file.")
    lines.append("")
    lines.append("Subset composition (from the category-01 manifest):")
    lines.append(f"  node type     : {dict(node_types)}")
    lines.append(f"  mask position : {dict(positions)}")
    lines.append("")
    lines.append("-" * 78)
    lines.append("DESCRIPTIVE MEASUREMENT -- statement sample I/O that coincides with a test")
    lines.append("-" * 78)
    lines.append("Not a pass/fail condition (bench_claude309 adaptation). The final_dataset prompt")
    lines.append("is the official CodeNet statement, which includes the problem's sample")
    lines.append("input/output; tests v2 reuse a sample input wherever it exercises the")
    lines.append("mask. The unablated baseline run 1 saw the same wrapper, and the")
    lines.append("ablation edits only the fenced code, so the condition is identical")
    lines.append("across the baseline and all 11 ablations and cannot bias a category.")
    lines.append("")
    lines.append(f"  prompts containing a test's stdin/expected output (>= 8 chars): "
                 f"{counters['prompt containing statement sample i/o used by a test']} / 3399")
    lines.append(f"  prompts free of test i/o: {counters['prompt free of test i/o']} / 3399")
    lines.append(f"  affected source tasks: {len(sample_io_tasks)} / 309")
    lines.append(f"    {sorted(sample_io_tasks)}")
    lines.append("  per category (identical by construction):")
    for category in EXPECTED_CATEGORIES:
        lines.append(f"    {category:<42} {sample_io_variants[category]} / 309")
    lines.append("")
    lines.append("-" * 78)
    lines.append("DESCRIPTIVE MEASUREMENT -- copyable answers in the source benchmark")
    lines.append("-" * 78)
    lines.append("Not a pass/fail condition. In these source tasks the masked block")
    lines.append("also occurs verbatim elsewhere in the same visible program, so the")
    lines.append("answer is recoverable by copying. masked.py is the baseline visible")
    lines.append("code, so this was equally present in the unablated baseline run; the")
    lines.append("ablation neither introduced it nor can repair it.")
    lines.append("")
    lines.append(f"  affected source tasks: {len(duplicated_tasks)} / 309")
    lines.append(f"    {sorted(duplicated_tasks)}")
    lines.append("")
    lines.append("  ablated contexts in which the copyable block SURVIVES:")

    for category in EXPECTED_CATEGORIES:
        lines.append(
            f"    {category:<42} "
            f"{duplication_surviving[category]} / {len(duplicated_tasks)}"
        )

    lines.append("")
    lines.append(
        f"  total affected variants: "
        f"{counters['variants exposing a copyable answer']} / 3399"
    )
    lines.append("")
    lines.append("  Caveat for RQ1. Where an ablation deletes the duplicate region,")
    lines.append("  part of the measured error may reflect loss of a copy-paste")
    lines.append("  shortcut rather than loss of semantic context. Cells with 0")
    lines.append("  surviving copies are the ones to read with that in mind.")
    lines.append("")
    lines.append(f"failures recorded: {len(audit.failures)}")

    for failure in audit.failures[:40]:
        lines.append(f"  {failure['category']} {failure['task_id']} "
                     f"{failure['kind']} {failure['detail']}")

    if len(audit.failures) > 40:
        lines.append(f"  ... and {len(audit.failures) - 40} more")

    lines.append("")
    lines.append("model calls: 0 | benchmark executions: 0 | tests executed: 0")
    lines.append("")
    lines.append(f"STAGE 6 PREFLIGHT: {'PASS' if audit.passed else 'FAIL'}")
    lines.append("=" * 78)

    report = "\n".join(lines) + "\n"
    out_path.write_text(report, encoding="utf-8")

    failures_path = audits_dir / "preflight_failures.jsonl"
    with failures_path.open("w", encoding="utf-8") as handle:
        for failure in audit.failures:
            handle.write(json.dumps(failure, ensure_ascii=False) + "\n")

    print(report)
    print("report:", out_path)
    print("failures:", failures_path)

    return 0 if audit.passed else 1


if __name__ == "__main__":
    sys.exit(main())
