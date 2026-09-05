#!/usr/bin/env python3
"""
STAGE 0 -- feasibility probe for multi-category combination construction.

The audited property of the single-category datasets is that category OWNED
SPANS are pairwise disjoint. Combination construction additionally needs the
per-category EDIT LISTS to be pairwise disjoint, because a combination is the
union of edit plans applied in a single pass. Those are not the same property:
an edit may legitimately extend past an owned span (for example a header line
deletion that also consumes the line ending).

This probe recomputes ownership for all 56 baseline visible programs with the
frozen final56_ownership_v2 implementation and measures, for every one of the
55 category pairs, whether their edit character ranges intersect.

It also confirms that re-applying a single category reproduces the shipped
single-category artifact byte for byte, which validates that the recomputation
path is identical to the one that produced the released datasets.

Read-only with respect to every existing repository.
No model call, no benchmark execution, no test execution.
"""
import json, sys, hashlib, collections
from datetime import datetime, timezone
from pathlib import Path

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
KIT = DA / "common_solved_kit"
AB = DA / "ablation_dataset"
NEW = DA / "qwen_combination_error_calibration"

sys.dont_write_bytecode = True
sys.path.insert(0, str(AB / "scripts"))
from final56_ownership_v2 import CATEGORIES, compute_ownership, transform, apply_edits  # noqa

MARKER = "Python program:\n```python\n"
SUFFIX = "\n```\n"

def visible_from_prompt(prompt_text):
    i = prompt_text.index(MARKER) + len(MARKER)
    j = prompt_text.rindex(SUFFIX)
    return prompt_text[i:j]

man = [json.loads(l) for l in (KIT / "dataset/manifest.jsonl").read_text().splitlines() if l.strip()]
task_ids = [r["task_id"] for r in man]

numbers = [n for n, _, _ in CATEGORIES]
pair_hits = collections.Counter()
pair_tasks = collections.defaultdict(list)
repro_ok = 0
repro_bad = []
edit_stats = []

for tid in task_ids:
    prompt = (KIT / "prompts" / tid / "prompt.txt").read_text()
    visible = visible_from_prompt(prompt)
    _analysis, own = compute_ownership(visible)

    # reproduce each shipped single-category artifact
    for n, name, variant in CATEGORIES:
        shipped = (AB / "datasets" / variant / tid / "visible_code_ablated.py").read_text()
        got = transform(visible, own, n)
        if got == shipped:
            repro_ok += 1
        else:
            repro_bad.append(dict(task_id=tid, category=n, variant=variant))

    # pairwise EDIT-range disjointness
    ranges = {}
    for n in numbers:
        ranges[n] = sorted((s, e) for s, e, _ in own[n]["edits"] if e > s)
        edit_stats.append(dict(task_id=tid, category=n,
                               n_edits=len(own[n]["edits"]),
                               n_nonempty_ranges=len(ranges[n]),
                               chars=sum(e - s for s, e in ranges[n])))
    for a_i, a in enumerate(numbers):
        for b in numbers[a_i + 1:]:
            hit = 0
            for s1, e1 in ranges[a]:
                for s2, e2 in ranges[b]:
                    if min(e1, e2) > max(s1, s2):
                        hit += 1
            if hit:
                pair_hits[(a, b)] += hit
                pair_tasks[(a, b)].append(tid)

total_pairs = len(numbers) * (len(numbers) - 1) // 2
colliding = sorted(pair_hits)
out = dict(
    experiment="qwen_combination_error_calibration",
    stage="STAGE 0 -- edit-plan disjointness feasibility probe",
    generated_at=datetime.now(timezone.utc).isoformat(),
    tasks=len(task_ids),
    categories=len(numbers),
    category_pairs=total_pairs,
    single_category_reproductions_attempted=len(task_ids) * len(numbers),
    single_category_reproductions_byte_identical=repro_ok,
    single_category_reproduction_failures=repro_bad,
    colliding_pairs=[dict(a=a, b=b, overlapping_edit_range_pairs=pair_hits[(a, b)],
                          tasks_affected=len(set(pair_tasks[(a, b)])),
                          example_tasks=sorted(set(pair_tasks[(a, b)]))[:5])
                     for a, b in colliding],
    colliding_pair_count=len(colliding),
    verdict=("EDIT PLANS PAIRWISE DISJOINT - simple union is safe"
             if not colliding else
             "EDIT PLANS COLLIDE - union requires an explicit reconciliation rule"),
)
(NEW / "audits/stage0_edit_disjointness_v1.json").write_text(json.dumps(out, indent=2))

print("tasks %d  categories %d  pairs %d" % (out["tasks"], out["categories"], total_pairs))
print(f"single-category reproductions byte-identical: {repro_ok} / {len(task_ids)*len(numbers)}")
if repro_bad:
    print("  REPRODUCTION FAILURES:", repro_bad[:5])
print(f"colliding category pairs: {len(colliding)} / {total_pairs}")
for a, b in colliding:
    print(f"   ({a:02d},{b:02d}) overlaps={pair_hits[(a,b)]:5d} tasks={len(set(pair_tasks[(a,b)])):3d}")
print()
print("VERDICT:", out["verdict"])
