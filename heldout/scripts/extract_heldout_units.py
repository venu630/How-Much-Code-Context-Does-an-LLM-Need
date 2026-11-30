#!/usr/bin/env python3
"""Per-unit verdicts of the four held-out roots after POST DONE (read-only): results.jsonl rows + timeout provenance (probe report,
recheck pass-1 list, still-partial list). Writes heldout_reference_v1/heldout_units.csv."""
import csv, json, glob, os
C = "<SERVER_ROOT>"; OUT = f"{C}/heldout_reference_v1"
DS = {"qwen": "qwen205", "claude": "claude309", "gpt": "gpt200", "glm": "glm161"}
def lst(p):
    s = set()
    if os.path.exists(p):
        for l in open(p):
            q = l.split()
            if len(q) >= 3: s.add(tuple(q[-3:]))
    return s
with open(f"{OUT}/heldout_units.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["fam", "set", "task", "correct", "final_class", "tests_passed", "zero_pass", "probe_outcomes", "pass1", "unresolved"])
    for fam, ds in DS.items():
        R = f"{C}/heldout_{ds}_v1"; p1 = lst(f"{R}/logs/recheck_pass1.txt"); un = lst(f"{R}/logs/recheck_pass2_unresolved.txt"); pr = {}
        if os.path.exists(f"{R}/logs/timeout_triage/probe_report.jsonl"):
            for l in open(f"{R}/logs/timeout_triage/probe_report.jsonl"):
                r = json.loads(l); pr[(r["model_family"], r["ablation_variant"], r["task_id"])] = "|".join(sorted({o["outcome"] for o in r.get("outcomes", [])}))
        for f in sorted(glob.glob(f"{R}/evaluation/{fam}/*/results.jsonl")):
            s = os.path.basename(os.path.dirname(f))
            for l in open(f):
                r = json.loads(l); k = (fam, s, r["task_id"])
                w.writerow([fam, s, r["task_id"], int(bool(r["fully_correct"])), r.get("failure_classification") or ("correct" if r["fully_correct"] else "?"), r.get("tests_passed"), int(k in pr), pr.get(k, ""), int(k in p1), int(k in un)])
print("done")
