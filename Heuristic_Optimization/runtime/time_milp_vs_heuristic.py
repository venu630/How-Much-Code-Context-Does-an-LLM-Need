#!/usr/bin/env python3
"""Per-configuration runtime of the exact MILP (HiGHS, model build + solve, as in milp_*.py) and of the heuristics
(TMEB Ceiling-Sweep Greedy, EMTT_2) on the common-95 instances (240 configurations) and the per-model instances
(200 configurations). Each configuration is timed REPS times; the per-configuration time is the mean over the
repetitions; the table averages over the configurations of each (instance, problem). No model calls."""
import csv, json, os, sys, time, importlib.util, statistics as st
from fractions import Fraction as F
import highspy
C = "<SERVER_ROOT>"
OUT = C + "/runtime_milp_heuristic_v1"
SETS = {"common95": (C + "/heuristics_bench95_v1", "run_heuristics_bench95.py", "milp_bench95.py", 95),
        "permodel": (C + "/heuristics_permodel_bench_v1", "run_heuristics_permodel.py", "milp_permodel.py", None)}
REPS_H, REPS_M = 200, 20
def load_heur(root, name):
    spec = importlib.util.spec_from_file_location("heur_" + name[:-3], f"{root}/scripts/{name}"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
def load_milp_funcs(root, name):
    src = open(f"{root}/scripts/{name}").read().split("rows = []")[0]   # definitions only (the module body runs the study)
    g = {"__name__": "milp_defs"}; exec(compile(src, name, "exec"), g); return g
rows = []
for setname, (root, hname, mname, N) in SETS.items():
    H = load_heur(root, hname); M = load_milp_funcs(root, mname)
    for fam in ["qwen", "claude", "gpt", "glm"]:
        I = H.Instance(fam); ids, e, t, base = M["exact_inst"](fam)
        for kind, levels_h, levels_m in (("tmeb", H.BUDGETS, M["BUDGETS"]), ("emtt", H.TARGETS, M["TARGETS"])):
            th, tm = [], []
            for b in H.BETAS:
                for lv_h, lv_m in zip(levels_h, levels_m):
                    # heuristic
                    if kind == "tmeb": f = lambda: I.tmeb(b, lv_h)
                    else:
                        Tt = I.base * lv_h / 100.0; f = lambda: I.emtt2(b, Tt)
                    f()
                    t0 = time.perf_counter()
                    for _ in range(REPS_H): f()
                    th.append((time.perf_counter() - t0) / REPS_H * 1e3)
                    # MILP
                    beta = F(str(b)) if b != 0 else F(0); bound = F(lv_m) if kind == "tmeb" else base * F(lv_m) / 100
                    g = lambda: M["solve_highs"](ids, e, t, beta, kind, bound)
                    g()
                    t0 = time.perf_counter()
                    for _ in range(REPS_M): g()
                    tm.append((time.perf_counter() - t0) / REPS_M * 1e3)
            rows.append({"instance_set": setname, "model_family": fam, "label": M["LABEL"][fam], "problem": "TMEB" if kind == "tmeb" else "EMTT", "n_configs": len(th),
                         "milp_ms": st.mean(tm), "heuristic_ms": st.mean(th), "milp_ms_median": st.median(tm), "heuristic_ms_median": st.median(th), "speedup": st.mean(tm) / st.mean(th)})
            print(f"{setname} {fam} {kind}: MILP {st.mean(tm):.3f} ms, heuristic {st.mean(th):.4f} ms, speedup {st.mean(tm)/st.mean(th):.0f}x", flush=True)
    for kind in ("TMEB", "EMTT"):
        rs = [r for r in rows if r["instance_set"] == setname and r["problem"] == kind]
        rows.append({"instance_set": setname, "model_family": "all", "label": "All instances", "problem": kind, "n_configs": sum(r["n_configs"] for r in rs),
                     "milp_ms": st.mean([r["milp_ms"] for r in rs]), "heuristic_ms": st.mean([r["heuristic_ms"] for r in rs]), "milp_ms_median": "", "heuristic_ms_median": "",
                     "speedup": st.mean([r["milp_ms"] for r in rs]) / st.mean([r["heuristic_ms"] for r in rs])})
with open(f"{OUT}/runtime_milp_vs_heuristic.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
import platform
json.dump({"reps_heuristic": REPS_H, "reps_milp": REPS_M, "python": sys.version, "highspy": getattr(highspy, "__version__", "?"), "cpu": platform.processor() or open("/proc/cpuinfo").read().split("model name")[1].split("\n")[0].strip(": \t") if os.path.exists("/proc/cpuinfo") else "", "node": platform.node(), "date_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}, open(f"{OUT}/runtime_env.json", "w"), indent=1)
print("DONE")
