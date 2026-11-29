#!/usr/bin/env python3
"""Per-unit timeout provenance for the two empirical studies (Sections 5.1 and 5.2). Read-only over the finished roots.
Writes results/units_common95.csv and results/units_permodel.csv with one row per evaluated unit:
final failure classification (results.jsonl after the last restore), tests passed, whether the unit was a zero-pass
(first-input) timeout in the triage probe and what the probe saw, whether it was sent to recheck pass 1, whether it still
timed out after pass 1 (pass-2 list), and (common study) whether the serial pass 2 reached it."""
import json, csv, glob, os, collections
C = "<SERVER_ROOT>"
OUT = f"{C}/timeouts_summary_v1/results"
def load_list(path, ncol):
    s = set()
    if not os.path.exists(path): return s
    for l in open(path):
        p = l.split()
        if len(p) >= ncol: s.add(tuple(p[-3:]))  # (fam, subset, task)
    return s
def probe(path):
    d = {}
    if not os.path.exists(path): return d
    for l in open(path):
        r = json.loads(l); key = (r["model_family"], r["ablation_variant"], r["task_id"])
        outs = sorted({o["outcome"] for o in r.get("outcomes", [])})
        d[key] = dict(tests_passed_before=r.get("tests_passed"), variants=r.get("variants_probed"), outcomes="|".join(outs), full_recheck=r.get("full_recheck"))
    return d
def units(root, fams):
    for fam in fams:
        for f in sorted(glob.glob(f"{root}/evaluation/{fam}/*/results.jsonl")):
            sub = os.path.basename(os.path.dirname(f))
            for l in open(f):
                r = json.loads(l)
                yield fam, sub, r["task_id"], r.get("failure_classification") or ("correct" if r.get("fully_correct") else "?"), r.get("tests_passed"), r.get("total_tests"), bool(r.get("fully_correct"))
COLS = ["study", "fam", "subset", "task", "final_class", "tests_passed", "total_tests", "correct", "zero_pass", "probe_outcomes", "probe_tests_passed_before", "pass1", "pass2_list", "pass2_run"]
# ---- common-95
R = f"{C}/empirical_bench95_v1"
p1 = load_list(f"{R}/logs/recheck_pass1.txt", 3); p2 = load_list(f"{R}/logs/recheck_pass2.txt", 3); pr = probe(f"{R}/logs/timeout_triage/probe_report.jsonl")
ran2 = set()
for f in glob.glob(f"{R}/logs/recheck2_*.log"):
    b = os.path.basename(f)[len("recheck2_"):-4]; fam, rest = b.split("_", 1); sub, task = rest.split("_task_", 1); ran2.add((fam, sub, "task_" + task))
rows = []
for fam, sub, task, cls, tp, tt, ok in units(R, ["qwen", "claude", "gpt", "glm"]):
    k = (fam, sub, task); q = pr.get(k)
    rows.append(dict(study="common95", fam=fam, subset=sub, task=task, final_class=cls, tests_passed=tp, total_tests=tt, correct=int(ok), zero_pass=int(q is not None), probe_outcomes=q["outcomes"] if q else "", probe_tests_passed_before=q["tests_passed_before"] if q else "", pass1=int(k in p1), pass2_list=int(k in p2), pass2_run=int(k in ran2)))
with open(f"{OUT}/units_common95.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=COLS); w.writeheader(); w.writerows(rows)
print("common95 units", len(rows), "zero_pass", sum(r["zero_pass"] for r in rows), "pass1", sum(r["pass1"] for r in rows), "pass2_list", sum(r["pass2_list"] for r in rows), "pass2_run", sum(r["pass2_run"] for r in rows), "ran2 logs", len(ran2), "probe", len(pr))
print(" final classes", collections.Counter(r["final_class"] for r in rows))
# ---- per-model
ROOTS = dict(qwen=f"{C}/empirical_bench_qwen205_v1", claude=f"{C}/empirical_bench_claude309_v1", gpt=f"{C}/empirical_bench_gpt200_v1", glm=f"{C}/empirical_bench_glm161_v1")
p2all = set()
for l in open(f"{C}/empirical_bench_qwen205_v1/../recheck_pass2_all.txt") if os.path.exists(f"{C}/recheck_pass2_all.txt") else []:
    pass
# the 951-unit list: look in each root's logs and at $C
cands = glob.glob(f"{C}/recheck_pass2_all.txt") + glob.glob(f"{C}/empirical_bench_*_v1/logs/recheck_pass2*.txt") + glob.glob(f"{C}/empirical_bench_*_v1/recheck_pass2*.txt")
print(" pass2 list files:", cands)
for f in cands:
    for l in open(f):
        p = l.split()
        if len(p) >= 3: p2all.add(tuple(p[-3:]))
rows = []
for fam, root in ROOTS.items():
    p1 = load_list(f"{root}/logs/recheck_pass1.txt", 3); pr = probe(f"{root}/logs/timeout_triage/probe_report.jsonl")
    ran2 = {(fam,) + (os.path.basename(f)[len("recheck2_") + len(fam) + 1:-4].split("_task_", 1)[0], "task_" + os.path.basename(f)[len("recheck2_") + len(fam) + 1:-4].split("_task_", 1)[1]) for f in glob.glob(f"{root}/logs/recheck2_{fam}_*.log")}
    n0 = len(rows)
    for fam_, sub, task, cls, tp, tt, ok in units(root, [fam]):
        k = (fam, sub, task); q = pr.get(k)
        rows.append(dict(study="permodel", fam=fam, subset=sub, task=task, final_class=cls, tests_passed=tp, total_tests=tt, correct=int(ok), zero_pass=int(q is not None), probe_outcomes=q["outcomes"] if q else "", probe_tests_passed_before=q["tests_passed_before"] if q else "", pass1=int(k in p1), pass2_list=int(k in p2all), pass2_run=int(k in ran2)))
    rs = rows[n0:]
    print(fam, "units", len(rs), "zero_pass", sum(r["zero_pass"] for r in rs), "pass1", sum(r["pass1"] for r in rs), "pass2_list", sum(r["pass2_list"] for r in rs), "pass2_run", sum(r["pass2_run"] for r in rs), "probe", len(pr), collections.Counter(r["final_class"] for r in rs))
with open(f"{OUT}/units_permodel.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=COLS); w.writeheader(); w.writerows(rows)
print("permodel units", len(rows))
