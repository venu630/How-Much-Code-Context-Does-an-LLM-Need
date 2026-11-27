#!/usr/bin/env python3
# PER-MODEL STUDY bench_claude309: ported from <SERVER_ROOT>/ablation_dataset_bench95/scripts/audit_bench95_variants_v2.py by build_model_study_bench.py (construction)
# PORTED 2026-11-14 from ablation_dataset_final91/scripts/audit_final91_variants_v2.py (sha256 e019d7b2f29cb826d7550a6f66401145835b262a9f30cde802c5c78a3112094f) onto the
# 309-task bench_claude309 kit by port_construction_bench_claude309.py; mechanical path/count substitutions only
# (plus the documented pre-construction-digest adaptation in audit_source_integrity_v2.py), see scripts/PORT_LOG.json.
# PORTED 2026-10-28 from ablation_dataset/scripts/audit_final56_variants_v2.py (sha256 604fedc60249ccf8) onto the
# 309-task final_dataset kit by port_ablation_scripts_bench_claude309.py; mechanical path/count
# substitutions only, see scripts/PORT_LOG.json.
"""
Stage 11 -- category-specific, prompt-integrity and mutation audits over all
3399 task-category variants.

Everything is re-read from disk.  Nothing trusts the builder's own counters:
ownership is recomputed from the baseline visible source and the variant is
replayed deterministically, then compared byte-for-byte with the written file.

Checks per variant
    identity      correct task, problem and source-manifest row
    prompt        exists, exactly one [MASK], prefix and suffix byte-identical
                  to the baseline, only the visible region differs
    independence  file == replay(baseline, edits of THIS category alone)
    isolation     no other category's owned characters were destroyed
    mutation      every changed byte attributable; unexplained changes = 0
    evaluation    private evaluation references unchanged

No model, benchmark program, test or evaluator is executed.
"""

import hashlib
import json
import os
import sys
from collections import Counter
from pathlib import Path

ROOT = Path("<SERVER_ROOT>/ablation_dataset_bench_claude309")
sys.path.insert(0, str(ROOT / "scripts"))

from bench_claude309_ownership_v2 import (  # noqa: E402
    CATEGORIES, compute_ownership, transform, normalise, subtract, intersect,
)
from build_bench_claude309_ablation_datasets_v2 import (  # noqa: E402
    classify_edits, record_footprints, split_prompt, MARKER, SUFFIX,
)

KIT = Path("<SERVER_ROOT>/solved_kit_bench_claude309")
SOURCE_MANIFEST = KIT / "dataset" / "manifest.jsonl"
DATASETS = ROOT / "datasets"
MANIFESTS = ROOT / "manifests"

OUT = {
    "task": ROOT / "audits" / "task_integrity",
    "prompt": ROOT / "audits" / "prompt_integrity",
    "mutation": ROOT / "audits" / "mutation_checks",
}

PRIVATE_FIELDS = ["masked_path", "ground_truth_path", "tests_path", "description_path",
                  "metadata_path", "original_path", "ground_truth_sha256",
                  "original_sha256", "reconstructed_sha256", "final_test_count",
                  "mask_covering_test_count", "problem_id", "task_id"]


def sha_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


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


def destroyed_indices(baseline, ownership, number):
    """Baseline characters this category's edit plan actually removes.

    Text re-emitted inside a declared-operation replacement is NOT destroyed:
    that is how a preserved comment or one-line body survives a whole-line
    header deletion.
    """
    destroyed = []
    rescued = []
    for start, end, replacement in ownership[number]["edits"]:
        if replacement == "":
            destroyed.append((start, end))
            continue
        # Any other category's owned text inside this span must reappear verbatim.
        span_destroyed = [(start, end)]
        for other, _, _ in CATEGORIES:
            if other == number:
                continue
            for o_start, o_end in intersect(ownership[other]["owned_spans"],
                                            [(start, end)]):
                if baseline[o_start:o_end] in replacement:
                    span_destroyed = subtract(span_destroyed, [(o_start, o_end)])
                    rescued.append((o_start, o_end, other))
        destroyed.extend(span_destroyed)
    return normalise(destroyed), rescued


def main():
    source_rows = {json.loads(l)["task_id"]: json.loads(l)
                   for l in SOURCE_MANIFEST.read_text().splitlines() if l.strip()}

    manifest_rows = {}
    for _, _, variant in CATEGORIES:
        path = MANIFESTS / f"{variant}_manifest_bench_claude309.jsonl"
        for line in path.read_text().splitlines():
            if line.strip():
                row = json.loads(line)
                manifest_rows[(variant, row["task_id"])] = row

    task_rows, prompt_rows, mutation_rows, failures = [], [], [], []
    zero_effect = []
    counters = Counter()
    per_category = {number: Counter() for number, _, _ in CATEGORIES}

    for task_id, source in source_rows.items():
        baseline_prompt = (KIT / "prompts" / task_id / "prompt.txt").read_text(encoding="utf-8")
        prefix, baseline_visible, suffix = split_prompt(baseline_prompt, task_id)
        _, ownership = compute_ownership(baseline_visible)

        for number, name, variant in CATEGORIES:
            key = (variant, task_id)
            row = manifest_rows.get(key)
            variant_dir = DATASETS / variant / task_id
            visible_path = variant_dir / "visible_code_ablated.py"
            prompt_path = variant_dir / "prompt.txt"

            def fail(check, detail=""):
                failures.append({"task_id": task_id, "variant": variant,
                                 "check": check, "detail": str(detail)[:400]})

            counters["variants_audited"] += 1

            # ---- identity ---------------------------------------------------
            identity_ok = True
            if row is None:
                fail("identity: manifest row missing")
                identity_ok = False
            else:
                if row["task_id"] != task_id or row["problem_id"] != source["problem_id"]:
                    fail("identity: task/problem mismatch")
                    identity_ok = False
                if row["ablation_category_number"] != number \
                        or row["ablation_variant"] != variant \
                        or row["ablation_category_removed"] != name:
                    fail("identity: category mismatch")
                    identity_ok = False
            if not visible_path.is_file():
                fail("identity: ablated visible file missing")
                identity_ok = False
            if not prompt_path.is_file():
                fail("identity: prompt file missing")
                identity_ok = False
            if not identity_ok:
                continue

            written_visible = visible_path.read_text(encoding="utf-8")
            written_prompt = prompt_path.read_text(encoding="utf-8")

            # ---- independence: deterministic replay from the baseline -------
            replayed = transform(baseline_visible, ownership, number)
            independence_ok = replayed == written_visible
            if not independence_ok:
                fail("independence: file differs from baseline replay")
            if written_visible == baseline_visible:
                # per-model study: a category the detector finds present but that owns no
                # character under Option B (e.g. horizontal whitespace only inside protected
                # tokens) yields a variant identical to the baseline. Declared, not failed.
                if ownership[number]["owned_byte_count"] == 0:
                    counters["declared_zero_effect"] += 1
                    zero_effect.append({"task_id": task_id, "variant": variant})
                else:
                    fail("independence: variant identical to baseline")
            counters["independent"] += independence_ok

            # ---- prompt wrapper ---------------------------------------------
            w_prefix = written_prompt[:len(prefix)]
            w_suffix = written_prompt[len(written_prompt) - len(suffix):]
            w_visible = written_prompt[len(prefix):len(written_prompt) - len(suffix)]

            prefix_ok = sha_text(w_prefix) == sha_text(prefix)
            suffix_ok = sha_text(w_suffix) == sha_text(suffix)
            region_ok = w_visible == written_visible
            reassembly_ok = written_prompt == prefix + written_visible + suffix
            # The wrapper prefix legitimately contains the literal "[MASK]" in the
            # instruction line "The Python program contains exactly one [MASK]
            # placeholder."  §17 requires that line be preserved byte-identically,
            # so the invariant is: exactly one [MASK] in the VISIBLE CODE, and the
            # whole-prompt count unchanged from the baseline (none added or lost).
            mask_prompt = written_prompt.count("[MASK]")
            mask_visible = written_visible.count("[MASK]")
            mask_prompt_baseline = baseline_prompt.count("[MASK]")
            mask_prefix_ok = w_prefix.count("[MASK]") == prefix.count("[MASK]")

            if not prefix_ok:
                fail("prompt: prefix changed")
            if not suffix_ok:
                fail("prompt: suffix changed")
            if not region_ok:
                fail("prompt: visible region differs from the ablated file")
            if not reassembly_ok:
                fail("prompt: not prefix + visible + suffix")
            if mask_visible != 1:
                fail("visible: [MASK] count", mask_visible)
            if mask_prompt != mask_prompt_baseline:
                fail("prompt: [MASK] count differs from baseline",
                     f"{mask_prompt} vs {mask_prompt_baseline}")
            if not mask_prefix_ok:
                fail("prompt: [MASK] count in the prefix changed")
            if MARKER not in written_prompt or not written_prompt.endswith(SUFFIX):
                fail("prompt: wrapper markers missing")

            counters["prompt_wrapper_preserved"] += bool(prefix_ok and suffix_ok
                                                         and reassembly_ok)
            counters["single_mask"] += (mask_visible == 1
                                        and mask_prompt == mask_prompt_baseline
                                        and mask_prefix_ok)

            # ---- mutation attribution ---------------------------------------
            classified, unexplained = classify_edits(baseline_visible, ownership, number)
            destroyed = ownership[number]["destroyed_spans"]
            _, rescued = destroyed_indices(baseline_visible, ownership, number)
            footprint = record_footprints(ownership, number)

            outside_footprint = subtract(destroyed, footprint)
            if outside_footprint:
                fail("mutation: destroyed bytes outside the category footprint",
                     outside_footprint[:5])

            # ---- isolation: no other category's owned text destroyed --------
            collisions = []
            for other, other_name, _ in CATEGORIES:
                if other == number:
                    continue
                hit = intersect(destroyed, ownership[other]["owned_spans"])
                if hit:
                    collisions.append({"other_category": other,
                                       "other_name": other_name,
                                       "spans": [list(s) for s in hit[:5]],
                                       "text": [baseline_visible[s:e] for s, e in hit[:5]]})
            if collisions:
                fail("isolation: destroyed another category's owned spans", collisions[:3])
            counters["isolated"] += not collisions

            if unexplained:
                fail("mutation: unexplained changes", unexplained[:3])
            counters["zero_unexplained"] += not unexplained

            # ---- evaluation references --------------------------------------
            eval_ok = all(row.get(field) == source.get(field)
                          for field in PRIVATE_FIELDS if field in source)
            if not eval_ok:
                fail("evaluation: private reference changed")
            counters["evaluation_refs_preserved"] += eval_ok
            if row.get("evaluation_target") != "original benchmark masked.py":
                fail("evaluation: target is not the original masked.py")

            per_category[number]["variants"] += 1
            per_category[number]["bytes_destroyed"] += sum(e - s for s, e in destroyed)
            per_category[number]["rescued_spans"] += len(rescued)

            task_rows.append({
                "task_id": task_id, "variant": variant, "category_number": number,
                "identity_ok": True, "independence_ok": independence_ok,
                "isolation_ok": not collisions, "evaluation_refs_ok": eval_ok,
                "ablated_visible_code_sha256": sha_text(written_visible),
            })
            prompt_rows.append({
                "task_id": task_id, "variant": variant,
                "baseline_prompt_prefix_sha256": sha_text(prefix),
                "ablation_prompt_prefix_sha256": sha_text(w_prefix),
                "baseline_prompt_suffix_sha256": sha_text(suffix),
                "ablation_prompt_suffix_sha256": sha_text(w_suffix),
                "baseline_full_prompt_sha256": sha_text(baseline_prompt),
                "ablated_full_prompt_sha256": sha_text(written_prompt),
                "baseline_visible_code_sha256": sha_text(baseline_visible),
                "ablated_visible_code_sha256": sha_text(written_visible),
                "prefix_preserved": prefix_ok, "suffix_preserved": suffix_ok,
                "only_visible_region_changed": region_ok and reassembly_ok,
                "mask_count_visible_code": mask_visible,
                "mask_count_full_prompt": mask_prompt,
                "mask_count_full_prompt_baseline": mask_prompt_baseline,
            })
            mutation_rows.append({
                "task_id": task_id, "variant": variant, "category_number": number,
                "bytes_before": len(baseline_visible), "bytes_after": len(written_visible),
                "bytes_removed": len(baseline_visible) - len(written_visible),
                "bytes_changed": sum(e - s for s, e in normalise(
                    [tuple(c["span"]) for c in classified])),
                "owned_span_count": ownership[number]["owned_span_count"],
                "owned_byte_count": ownership[number]["owned_byte_count"],
                "destroyed_byte_count": sum(e - s for s, e in destroyed),
                "changed_byte_ranges": [list(s) for s in normalise(
                    [tuple(c["span"]) for c in classified])],
                "unexplained_changed_byte_ranges": [c["span"] for c in unexplained],
                "unexplained_changes": len(unexplained),
                "rescued_other_category_spans": len(rescued),
                "mask_count": mask_visible,
            })

    for directory in OUT.values():
        directory.mkdir(parents=True, exist_ok=True)
    digests = {
        "task_integrity.jsonl": write_jsonl_verified(OUT["task"] / "stage11_task_integrity.jsonl",
                                                     task_rows),
        "prompt_integrity.jsonl": write_jsonl_verified(
            OUT["prompt"] / "stage11_prompt_integrity.jsonl", prompt_rows),
        "mutation_checks.jsonl": write_jsonl_verified(
            OUT["mutation"] / "stage11_mutation_checks.jsonl", mutation_rows),
        "failures.jsonl": write_jsonl_verified(OUT["task"] / "stage11_failures.jsonl", failures),
    }

    expected = len(source_rows) * len(CATEGORIES)
    lines = ["=" * 78,
             "STAGE 11 -- CATEGORY-SPECIFIC, PROMPT AND MUTATION AUDITS",
             "=" * 78,
             f"variants expected           = {expected}",
             f"variants audited            = {counters['variants_audited']}",
             f"single-[MASK] variants      = {counters['single_mask']}",
             f"independent from baseline   = {counters['independent']}",
             f"category-isolated variants  = {counters['isolated']}",
             f"zero unexplained changes    = {counters['zero_unexplained']}",
             f"declared zero-effect variants (category present, nothing ownable) = {counters['declared_zero_effect']} {zero_effect}",
             f"prompt wrappers preserved   = {counters['prompt_wrapper_preserved']}",
             f"evaluation refs preserved   = {counters['evaluation_refs_preserved']}",
             f"failures                    = {len(failures)}",
             "",
             f"{'cat':<4}{'variants':>9}{'bytes_destroyed':>17}{'rescued_spans':>15}"]
    for number, _, _ in CATEGORIES:
        stats = per_category[number]
        lines.append(f"{number:02d}  {stats['variants']:>9}{stats['bytes_destroyed']:>17}"
                     f"{stats['rescued_spans']:>15}")
    lines.append("")
    if failures:
        lines.append("FAILURES (first 25):")
        for item in failures[:25]:
            lines.append(f"  {item['task_id']} {item['variant']} :: "
                         f"{item['check']} {item['detail'][:160]}")
    for name, digest in digests.items():
        lines.append(f"{name}: {digest}")
    lines.append("models executed: False | task programs executed: False | "
                 "tests executed: False | evaluators executed: False")
    ok = (not failures
          and counters["variants_audited"] == expected
          and counters["single_mask"] == expected
          and counters["independent"] == expected
          and counters["isolated"] == expected
          and counters["zero_unexplained"] == expected
          and counters["prompt_wrapper_preserved"] == expected
          and counters["evaluation_refs_preserved"] == expected)
    lines.append(f"STAGE 11 RESULT: {'PASS' if ok else 'FAIL'}")
    lines.append("=" * 78)

    report = "\n".join(lines) + "\n"
    write_verified(OUT["task"] / "stage11_audit_report.txt", report)
    print(report)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
