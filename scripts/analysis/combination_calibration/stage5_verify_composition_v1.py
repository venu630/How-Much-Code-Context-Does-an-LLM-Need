#!/usr/bin/env python3
"""
STAGE 5 preflight -- prove the composition rule before anything is materialised.

Four properties, all on the real 56-task benchmark:

  1. FIDELITY      For every task and every one of the 11 categories, the
                   combination builder restricted to a single category must
                   reproduce the SHIPPED single-category visible_code_ablated.py
                   byte for byte. 616 checks. If this fails the builder is not
                   the released methodology and nothing else matters.

  2. INVARIANT     For every task and every proposed subset, the source
                   characters removed must equal exactly the union of the frozen
                   destroyed_spans of the chosen categories -- no unrequested
                   transformation, no missed one.

  3. ORDER         transform_combination must not depend on the order the
                   categories are presented in.

  4. MASK          Exactly one [MASK] survives in every produced file.

Read-only. Writes one audit JSON. No file is materialised, no model is called,
no benchmark program or test is executed.
"""
import csv, json, sys, itertools, random
from datetime import datetime, timezone
from pathlib import Path

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
KIT = DA / "common_solved_kit"
AB = DA / "ablation_dataset"
NEW = DA / "qwen_combination_error_calibration"
sys.path.insert(0, str(NEW / "scripts"))

import combination_ownership_v1 as C

MARKER = "Python program:\n```python\n"
SUFFIX = "\n```\n"

man = [json.loads(l) for l in (KIT / "dataset/manifest.jsonl").read_text().splitlines() if l.strip()]
task_ids = [r["task_id"] for r in man]

calib = [r["subset_id"] for r in csv.DictReader(
    (NEW / "calibration/proposals/qwen_beta_calibration_batch01.csv").open())]
calib_cats = {r["subset_id"]: [int(x) for x in r["categories"].split("+")]
              for r in csv.DictReader(
                  (NEW / "calibration/proposals/qwen_beta_calibration_batch01.csv").open())}
val_cats = {r["subset_id"]: [int(x) for x in r["categories"].split("+")]
            for r in csv.DictReader(
                (NEW / "validation/proposals/qwen_final_validation_subsets.csv").open())}
subsets = dict(calib_cats); subsets.update(val_cats)

fail = []
def bad(msg):
    fail.append(msg)
    if len(fail) <= 20:
        print("  [FAIL]", msg)

fidelity_ok = 0
invariant_ok = 0
order_ok = 0
mask_ok = 0
stats_total = dict(top_level_edits=0, nested_edits=0,
                   nested_into_preserved=0, nested_into_destroyed=0)

rng = random.Random(20260814)
extra = []
for k in (2, 3, 5, 8, 11):
    for _ in range(3):
        extra.append(tuple(sorted(rng.sample(C.CATEGORY_NUMBERS, k))))
extra = sorted(set(extra))

print("tasks %d | proposed subsets %d | extra stress subsets %d"
      % (len(task_ids), len(subsets), len(extra)))
print()

for tid in task_ids:
    prompt = (KIT / "prompts" / tid / "prompt.txt").read_text()
    visible = prompt[prompt.index(MARKER) + len(MARKER): prompt.rindex(SUFFIX)]
    _an, own = C.compute_ownership(visible)

    # 1 FIDELITY
    for n, name, variant in C.CATEGORIES:
        shipped = (AB / "datasets" / variant / tid / "visible_code_ablated.py").read_text()
        got, edits, _st = C.transform_combination(visible, own, [n])
        if got == shipped:
            fidelity_ok += 1
        else:
            bad("fidelity %s %s" % (tid, variant))

    # 2,3,4 over the proposed subsets plus stress subsets
    for label, cats in list(subsets.items()) + [("stress_%s" % "+".join("%02d" % c for c in e), list(e))
                                                for e in extra]:
        try:
            out, edits, st = C.transform_combination(visible, own, cats)
        except C.CompositionError as exc:
            bad("compose %s %s: %s" % (tid, label, exc)); continue
        for k in stats_total:
            stats_total[k] += st[k]

        if out.count("[MASK]") == 1:
            mask_ok += 1
        else:
            bad("mask %s %s -> %d" % (tid, label, out.count("[MASK]")))

        ok, removed, expected = C.audit_removed_spans(visible, own, cats, edits)
        if ok:
            invariant_ok += 1
        else:
            extra_sp = C.subtract(removed, expected); miss = C.subtract(expected, removed)
            bad("invariant %s %s extra=%s missing=%s"
                % (tid, label, extra_sp[:3], miss[:3]))

        out2, _e2, _s2 = C.transform_combination(visible, own, list(reversed(cats)))
        out3, _e3, _s3 = C.transform_combination(visible, own, sorted(cats, reverse=True))
        if out == out2 == out3:
            order_ok += 1
        else:
            bad("order dependence %s %s" % (tid, label))

n_sub = len(subsets) + len(extra)
print("1 FIDELITY   single-category reproduction byte-identical : %d / %d"
      % (fidelity_ok, len(task_ids) * 11))
print("2 INVARIANT  removed source == union of destroyed spans  : %d / %d"
      % (invariant_ok, len(task_ids) * n_sub))
print("3 ORDER      output independent of category order        : %d / %d"
      % (order_ok, len(task_ids) * n_sub))
print("4 MASK       exactly one [MASK] preserved                : %d / %d"
      % (mask_ok, len(task_ids) * n_sub))
print()
print("composition statistics over every task and subset checked:")
for k, v in stats_total.items():
    print("   %-24s %d" % (k, v))

out = dict(experiment="qwen_combination_error_calibration",
           stage="STAGE 5 preflight -- composition rule verification",
           generated_at=datetime.now(timezone.utc).isoformat(),
           composition_rule="Option A: inner edits re-applied inside preserved replacement text",
           tasks=len(task_ids), proposed_subsets=len(subsets), stress_subsets=len(extra),
           fidelity_checks=len(task_ids) * 11, fidelity_pass=fidelity_ok,
           invariant_checks=len(task_ids) * n_sub, invariant_pass=invariant_ok,
           order_checks=len(task_ids) * n_sub, order_pass=order_ok,
           mask_checks=len(task_ids) * n_sub, mask_pass=mask_ok,
           composition_statistics=stats_total,
           failures=fail[:200], n_failures=len(fail),
           result="PASS" if not fail else "FAIL")
(NEW / "audits/stage5_composition_verification_v1.json").write_text(json.dumps(out, indent=2))
print()
print("STAGE 5 PREFLIGHT:", out["result"], " failures:", len(fail))
sys.exit(0 if not fail else 1)
