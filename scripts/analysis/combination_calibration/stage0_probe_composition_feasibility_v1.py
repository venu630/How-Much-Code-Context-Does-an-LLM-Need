#!/usr/bin/env python3
"""
STAGE 0 -- feasibility of EXACT composition for colliding category edits.

Every cross-category edit collision is a replacement containment: an outer
category (01-05) deletes whole physical lines but re-emits a preserved fragment
(structural indentation, an inline body, a retained trailing comment, the line
ending), and an inner category owns characters lying inside that deleted range.

The frozen implementation already distinguishes the two parts of an outer edit:

    result[n]["destroyed_spans"] = edit ranges minus the source ranges the
                                   replacement re-emits verbatim

so preserved(n) = edit_ranges(n) - destroyed_spans(n) are source ranges copied
character for character into the replacement. An inner edit that lands inside
preserved(n) can therefore be re-applied at an exactly known offset inside the
replacement text; an inner edit inside destroyed(n) is already removed by the
outer edit and needs nothing.

The only case that would block exact composition is an inner edit STRADDLING
the preserved/destroyed boundary. This script counts all three cases.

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
from final56_ownership_v2 import CATEGORIES, compute_ownership, normalise, subtract, intersect  # noqa

MARKER = "Python program:\n```python\n"
SUFFIX = "\n```\n"

man = [json.loads(l) for l in (KIT / "dataset/manifest.jsonl").read_text().splitlines() if l.strip()]
task_ids = [r["task_id"] for r in man]
numbers = [n for n, _, _ in CATEGORIES]

cases = collections.Counter()
straddles = []
by_pair = collections.defaultdict(collections.Counter)

for tid in task_ids:
    prompt = (KIT / "prompts" / tid / "prompt.txt").read_text()
    visible = prompt[prompt.index(MARKER) + len(MARKER): prompt.rindex(SUFFIX)]
    _a, own = compute_ownership(visible)

    edit_ranges = {n: normalise([(s, e) for s, e, _ in own[n]["edits"] if e > s]) for n in numbers}
    destroyed = {n: normalise(own[n]["destroyed_spans"]) for n in numbers}
    preserved = {n: subtract(edit_ranges[n], destroyed[n]) for n in numbers}

    for i, a in enumerate(numbers):
        for b in numbers[i + 1:]:
            shared = intersect(edit_ranges[a], edit_ranges[b])
            if not shared:
                continue
            for outer, inner in ((a, b), (b, a)):
                # inner edit ranges that fall inside the outer edit ranges
                inside = intersect(edit_ranges[inner], edit_ranges[outer])
                if not inside:
                    continue
                for s, e in inside:
                    in_pres = intersect([(s, e)], preserved[outer])
                    in_dest = intersect([(s, e)], destroyed[outer])
                    np = sum(y - x for x, y in in_pres)
                    nd = sum(y - x for x, y in in_dest)
                    if np and nd:
                        k = "STRADDLES preserved/destroyed boundary"
                        straddles.append(dict(task_id=tid, outer=outer, inner=inner,
                                              span=[s, e], text=visible[s:e][:120],
                                              chars_in_preserved=np, chars_in_destroyed=nd))
                    elif np:
                        k = "inner edit inside PRESERVED text (re-apply into replacement)"
                    elif nd:
                        k = "inner edit inside DESTROYED text (already removed, no action)"
                    else:
                        k = "inner edit in neither (unexpected)"
                    cases[k] += 1
                    by_pair[(outer, inner)][k] += 1

out = dict(
    experiment="qwen_combination_error_calibration",
    stage="STAGE 0 -- exact composition feasibility",
    generated_at=datetime.now(timezone.utc).isoformat(),
    tasks=len(task_ids),
    cases=dict(cases),
    straddle_count=len(straddles),
    straddle_examples=straddles[:20],
    by_outer_inner={"outer_%02d_inner_%02d" % k: dict(v) for k, v in sorted(by_pair.items())},
    verdict=("EXACT COMPOSITION IS IMPLEMENTABLE - every colliding inner edit lies wholly "
             "inside either the preserved or the destroyed part of the outer edit"
             if not straddles else
             "STRADDLING EDITS EXIST - exact composition needs an extra tie-break rule"),
)
(NEW / "audits/stage0_composition_feasibility_v1.json").write_text(json.dumps(out, indent=2))

for k, v in sorted(cases.items()):
    print("   %-58s %5d" % (k, v))
print()
print("by (outer, inner) category:")
for k, v in sorted(by_pair.items()):
    print("   outer %02d / inner %02d : %s" % (k[0], k[1], dict(v)))
print()
print("VERDICT:", out["verdict"])
