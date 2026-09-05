#!/usr/bin/env python3
"""
STAGE 0 -- classification of cross-category edit collisions.

stage0_probe_edit_disjointness_v1 established that 11 of the 55 category pairs
have edit ranges that intersect. This script classifies every intersection so
the reconciliation rule for combination construction can be chosen on evidence
rather than assumption.

Classes
  pure_deletion_containment : one edit range contains the other and the
      containing edit replaces its range with the empty string. Dropping the
      contained edit is EXACT: deleting a superset already deletes the subset.
  replacement_containment   : one edit range contains the other and the
      containing edit writes non-empty text back (a preserved inline body or
      preserved comment). Dropping the contained edit UNDER-ABLATES: text the
      contained category owns survives inside the preserved replacement.
  partial_overlap           : the ranges cross without containment. Neither
      edit subsumes the other; an explicit rule is required.

Read-only. No model call, no benchmark execution, no test execution.
"""
import json, sys, collections
from datetime import datetime, timezone
from pathlib import Path

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
KIT = DA / "common_solved_kit"
AB = DA / "ablation_dataset"
NEW = DA / "qwen_combination_error_calibration"

sys.dont_write_bytecode = True
sys.path.insert(0, str(AB / "scripts"))
from final56_ownership_v2 import CATEGORIES, compute_ownership  # noqa

MARKER = "Python program:\n```python\n"
SUFFIX = "\n```\n"

man = [json.loads(l) for l in (KIT / "dataset/manifest.jsonl").read_text().splitlines() if l.strip()]
task_ids = [r["task_id"] for r in man]
numbers = [n for n, _, _ in CATEGORIES]

klass = collections.Counter()
pair_klass = collections.defaultdict(collections.Counter)
examples = collections.defaultdict(list)
affected_tasks = collections.defaultdict(set)

for tid in task_ids:
    prompt = (KIT / "prompts" / tid / "prompt.txt").read_text()
    visible = prompt[prompt.index(MARKER) + len(MARKER): prompt.rindex(SUFFIX)]
    _analysis, own = compute_ownership(visible)
    edits = {n: [(s, e, r) for s, e, r in own[n]["edits"] if e > s] for n in numbers}

    for i, a in enumerate(numbers):
        for b in numbers[i + 1:]:
            for s1, e1, r1 in edits[a]:
                for s2, e2, r2 in edits[b]:
                    if min(e1, e2) <= max(s1, s2):
                        continue
                    if s1 <= s2 and e2 <= e1:
                        outer, inner, orep = (a, b, r1)
                    elif s2 <= s1 and e1 <= e2:
                        outer, inner, orep = (b, a, r2)
                    else:
                        k = "partial_overlap"
                        klass[k] += 1; pair_klass[(a, b)][k] += 1
                        affected_tasks[(a, b, k)].add(tid)
                        if len(examples[(a, b, k)]) < 3:
                            examples[(a, b, k)].append(dict(
                                task_id=tid, a=a, b=b,
                                a_range=[s1, e1], a_text=visible[s1:e1][:80], a_repl=r1[:80],
                                b_range=[s2, e2], b_text=visible[s2:e2][:80], b_repl=r2[:80]))
                        continue
                    k = "pure_deletion_containment" if orep == "" else "replacement_containment"
                    klass[k] += 1; pair_klass[(a, b)][k] += 1
                    affected_tasks[(a, b, k)].add(tid)
                    if len(examples[(a, b, k)]) < 3:
                        examples[(a, b, k)].append(dict(
                            task_id=tid, outer_category=outer, inner_category=inner,
                            outer_range=[s1, e1] if outer == a else [s2, e2],
                            outer_text=(visible[s1:e1] if outer == a else visible[s2:e2])[:120],
                            outer_replacement=orep[:120],
                            inner_range=[s2, e2] if outer == a else [s1, e1],
                            inner_text=(visible[s2:e2] if outer == a else visible[s1:e1])[:120]))

out = dict(
    experiment="qwen_combination_error_calibration",
    stage="STAGE 0 -- edit collision classification",
    generated_at=datetime.now(timezone.utc).isoformat(),
    tasks=len(task_ids),
    totals=dict(klass),
    by_pair={f"{a:02d}+{b:02d}": dict(c) for (a, b), c in sorted(pair_klass.items())},
    tasks_affected={f"{a:02d}+{b:02d}:{k}": len(v) for (a, b, k), v in sorted(affected_tasks.items())},
    examples={f"{k[0]:02d}+{k[1]:02d}:{k[2]}": v for k, v in sorted(examples.items())},
)
(NEW / "audits/stage0_edit_collision_classes_v1.json").write_text(json.dumps(out, indent=2))

print("collision classes across all 56 tasks and all 55 pairs:")
for k, v in sorted(klass.items()):
    print("   %-28s %6d" % (k, v))
print()
print("per pair:")
for (a, b), c in sorted(pair_klass.items()):
    print("   (%02d,%02d)  %s" % (a, b, dict(c)))
print()
for k, v in sorted(examples.items()):
    if k[2] == "replacement_containment" and v:
        ex = v[0]
        print("EXAMPLE replacement_containment (%02d,%02d) %s" % (k[0], k[1], ex["task_id"]))
        print("   outer cat %d text     : %r" % (ex["outer_category"], ex["outer_text"]))
        print("   outer replacement    : %r" % ex["outer_replacement"])
        print("   inner cat %d text     : %r" % (ex["inner_category"], ex["inner_text"]))
        print()
