#!/usr/bin/env python3
# PER-MODEL STUDY bench_claude309: ported from <SERVER_ROOT>/ablation_dataset_bench95/scripts/audit_cross_category_v2.py by build_model_study_bench.py (construction)
# PORTED 2026-11-14 from ablation_dataset_final91/scripts/audit_cross_category_v2.py (sha256 7438ff8803c4c655c8af6c491aefdd7f9ab1136751908e6d53366cc2b98906fb) onto the
# 309-task bench_claude309 kit by port_construction_bench_claude309.py; mechanical path/count substitutions only
# (plus the documented pre-construction-digest adaptation in audit_source_integrity_v2.py), see scripts/PORT_LOG.json.
# PORTED 2026-10-28 from ablation_dataset/scripts/audit_cross_category_v2.py (sha256 1dc0c7e660ff9c33) onto the
# 309-task final_dataset kit by port_ablation_scripts_bench_claude309.py; mechanical path/count
# substitutions only, see scripts/PORT_LOG.json.
"""
Stage 12 -- post-construction cross-category mutual-exclusivity audit.

Three independent relations are checked across the completed 3399-variant
construction:

  A  ownership disjointness      309 tasks x C(11,2) = 16,995 checks
     Every pair of categories must be character-disjoint, re-derived from the
     baseline sources rather than read back from Stage 6.

  B  transformation isolation    309 tasks x 11 x 10 = 33,990 checks
     The characters a category's transformation DESTROYS must not intersect any
     other category's owned spans.  This is the relation that failed under v1.

  C  map agreement
     The independently re-derived ownership must match ownership/baseline_
     ownership.jsonl span for span.

Line-level sharing is expected and is reported, not flagged: `x = input()  # c`
may legitimately carry category 06, 09 and 08 spans on one physical line, as
long as no character belongs to two categories (§23).

No model, benchmark program, test or evaluator is executed.
"""

import hashlib
import itertools
import json
import os
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path("<SERVER_ROOT>/ablation_dataset_bench_claude309")
sys.path.insert(0, str(ROOT / "scripts"))

from bench_claude309_ownership_v2 import (  # noqa: E402
    CATEGORIES, CATEGORY_NAME, compute_ownership, normalise, intersect,
)
from build_bench_claude309_ablation_datasets_v2 import split_prompt  # noqa: E402

KIT = Path("<SERVER_ROOT>/solved_kit_bench_claude309")
SOURCE_MANIFEST = KIT / "dataset" / "manifest.jsonl"
OWNERSHIP = ROOT / "ownership" / "baseline_ownership.jsonl"
OUT_DIR = ROOT / "audits" / "mutual_exclusivity"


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
    task_ids = [json.loads(l)["task_id"]
                for l in SOURCE_MANIFEST.read_text().splitlines() if l.strip()]

    stored = defaultdict(lambda: defaultdict(list))
    for line in OWNERSHIP.read_text().splitlines():
        if line.strip():
            row = json.loads(line)
            stored[row["task_id"]][row["category_number"]].append(
                (row["source_span_start"], row["source_span_end"]))

    numbers = [number for number, _, _ in CATEGORIES]
    pairs = list(itertools.combinations(numbers, 2))

    ownership_checks = isolation_checks = 0
    ownership_violations, isolation_violations, map_disagreements = [], [], []
    per_task = []
    line_sharing = Counter()
    shared_line_examples = []

    for task_id in task_ids:
        prompt = (KIT / "prompts" / task_id / "prompt.txt").read_text(encoding="utf-8")
        _, baseline, _ = split_prompt(prompt, task_id)
        _, ownership = compute_ownership(baseline)

        owned = {number: ownership[number]["owned_spans"] for number in numbers}
        destroyed = {number: ownership[number]["destroyed_spans"] for number in numbers}

        # ---- C: agreement with the stored map --------------------------------
        for number in numbers:
            if normalise(stored[task_id].get(number, [])) != owned[number]:
                map_disagreements.append({"task_id": task_id, "category_number": number})

        # ---- A: ownership disjointness ---------------------------------------
        task_ownership_violations = 0
        for left, right in pairs:
            ownership_checks += 1
            shared = intersect(owned[left], owned[right])
            if shared:
                task_ownership_violations += len(shared)
                ownership_violations.append({
                    "task_id": task_id, "category_a": left, "category_b": right,
                    "spans": [list(s) for s in shared[:5]],
                    "text": [baseline[s:e] for s, e in shared[:5]],
                })

        # ---- B: transformation isolation --------------------------------------
        task_isolation_violations = 0
        for number in numbers:
            for other in numbers:
                if other == number:
                    continue
                isolation_checks += 1
                clash = intersect(destroyed[number], owned[other])
                if clash:
                    task_isolation_violations += len(clash)
                    isolation_violations.append({
                        "task_id": task_id,
                        "destroying_category": number,
                        "destroying_category_name": CATEGORY_NAME[number],
                        "owning_category": other,
                        "owning_category_name": CATEGORY_NAME[other],
                        "spans": [list(s) for s in clash[:5]],
                        "text": [baseline[s:e] for s, e in clash[:5]],
                    })

        # ---- line-level sharing (expected, informational) ---------------------
        by_line = defaultdict(set)
        for number in numbers:
            for start, end in owned[number]:
                first = baseline.count("\n", 0, start) + 1
                last = baseline.count("\n", 0, max(start, end - 1)) + 1
                for line_number in range(first, last + 1):
                    by_line[line_number].add(number)
        for line_number, cats in by_line.items():
            if len(cats) >= 2:
                line_sharing[len(cats)] += 1
                if len(cats) >= 4 and len(shared_line_examples) < 8:
                    start = 0
                    for _ in range(line_number - 1):
                        start = baseline.index("\n", start) + 1
                    end = baseline.find("\n", start)
                    shared_line_examples.append({
                        "task_id": task_id, "line": line_number,
                        "categories": sorted(cats),
                        "text": baseline[start:end if end != -1 else len(baseline)],
                    })

        per_task.append({
            "task_id": task_id,
            "category_pairs_checked": len(pairs),
            "isolation_checks": len(numbers) * (len(numbers) - 1),
            "ownership_overlap_violations": task_ownership_violations,
            "isolation_violations": task_isolation_violations,
        })

    digests = {
        "stage12_per_task.jsonl":
            write_jsonl_verified(OUT_DIR / "stage12_per_task.jsonl", per_task),
        "stage12_ownership_violations.jsonl":
            write_jsonl_verified(OUT_DIR / "stage12_ownership_violations.jsonl",
                                 ownership_violations),
        "stage12_isolation_violations.jsonl":
            write_jsonl_verified(OUT_DIR / "stage12_isolation_violations.jsonl",
                                 isolation_violations),
    }

    total_violations = (len(ownership_violations) + len(isolation_violations)
                        + len(map_disagreements))
    lines = ["=" * 78,
             "STAGE 12 -- POST-CONSTRUCTION CROSS-CATEGORY MUTUAL-EXCLUSIVITY AUDIT",
             "=" * 78,
             f"tasks_audited                     = {len(task_ids)}",
             "",
             "A. ownership disjointness",
             f"   category_pairs_per_task        = {len(pairs)}",
             f"   pairwise_ownership_checks      = {ownership_checks}",
             f"   overlap_violations             = {len(ownership_violations)}",
             "",
             "B. transformation isolation",
             f"   ordered category pairs/task    = {len(numbers) * (len(numbers) - 1)}",
             f"   isolation_checks               = {isolation_checks}",
             f"   isolation_violations           = {len(isolation_violations)}",
             "",
             "C. agreement with the stored ownership map",
             f"   map_disagreements              = {len(map_disagreements)}",
             "",
             "line-level sharing (expected; §23 permits it, characters must still be unique)"]
    for count in sorted(line_sharing):
        lines.append(f"   physical lines carrying {count:>2} categories : {line_sharing[count]}")
    for example in shared_line_examples[:5]:
        lines.append(f"     {example['task_id']} line {example['line']} "
                     f"cats={example['categories']} :: {example['text'].strip()[:64]!r}")
    lines.append("")
    if ownership_violations:
        lines.append("OWNERSHIP VIOLATIONS (first 10):")
        for item in ownership_violations[:10]:
            lines.append(f"  {item['task_id']} {item['category_a']:02d}x"
                         f"{item['category_b']:02d} {item['spans']} {item['text']}")
    if isolation_violations:
        lines.append("ISOLATION VIOLATIONS (first 10):")
        for item in isolation_violations[:10]:
            lines.append(f"  {item['task_id']} {item['destroying_category']:02d} destroys "
                         f"{item['owning_category']:02d} {item['spans']} {item['text']}")
    for name, digest in digests.items():
        lines.append(f"{name}: {digest}")
    lines.append("models executed: False | task programs executed: False | "
                 "tests executed: False | evaluators executed: False")
    lines.append(f"STAGE 12 RESULT: {'PASS' if total_violations == 0 else 'FAIL'}")
    lines.append("=" * 78)

    report = "\n".join(lines) + "\n"
    write_verified(OUT_DIR / "stage12_cross_category_report.txt", report)
    print(report)
    return 0 if total_violations == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
