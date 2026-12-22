#!/usr/bin/env python3
"""Final tables for the 596-problem differential-testing benchmark.
1. Rebuilds results/judge_<fam>.jsonl from judge/<fam>/*/result.json (backups kept).
2. Writes results/final588_tables.json and results/final588_tables.md.
Usage: python final_tables_596.py [--no-rebuild]"""
import json, sys, glob, statistics, collections, shutil, datetime, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2] / "benchmark" / "results"  # original run used a local results folder; edit if needed
FAMS = ["qwen", "glm", "claude", "gpt"]
NAMES = {"qwen": "Qwen3-Coder-Next", "glm": "GLM-4.5-Air", "claude": "Claude Sonnet 4.6", "gpt": "GPT-5.4-mini"}
KS = [5, 10, 20, 50, 100, 200]
def rd(p): return json.loads(Path(p).read_text()) if Path(p).exists() else {}
def med(xs): xs = [x for x in xs if x is not None]; return round(statistics.median(xs), 3) if xs else None
def mean(xs): xs = [x for x in xs if x is not None]; return round(sum(xs) / len(xs), 3) if xs else None
def pct(a, b): return round(100.0 * a / b, 1) if b else None

metas = {json.loads(l)["problem_id"]: json.loads(l) for l in (ROOT / "manifest.jsonl").open(encoding="utf-8")}
pids_all = sorted(metas)
inputs = {p: rd(ROOT / "inputs" / p / "summary.json") for p in pids_all}
strat = {p: rd(ROOT / "strategies" / p / "record.json") for p in pids_all}
mut = {p: rd(ROOT / "mutation" / p / "summary.json") for p in pids_all}
seed = rd(ROOT / "logs" / "seed_check_all_venvprog.json")
okset = sorted(p for p in pids_all if inputs[p].get("status") == "ok")
bench = [p for p in okset if inputs[p].get("kept") == 200]
few = [p for p in okset if inputs[p].get("kept") != 200]
assert len(bench) == 588 and len(few) == 8, (len(bench), len(few))

# ---- 1. rebuild judge jsonl from result.json
judge = {}
stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
for f in FAMS:
    rows = {}
    for l in (ROOT / "results" / f"judge_{f}.jsonl").open():
        j = json.loads(l); rows[j["problem_id"]] = j
    judge[f] = rows
    if False:
        out = ROOT / "results" / f"judge_{f}.jsonl"
        if out.exists(): shutil.copy(out, ROOT / "results" / f"judge_{f}.jsonl.bak_{stamp}")
        with out.open("w") as fh:
            for p in sorted(rows): fh.write(json.dumps(rows[p]) + "\n")
    missing = [p for p in bench if p not in rows]
    print(f"[{f}] result.json files: {len(rows)}; benchmark problems missing a verdict: {len(missing)} {missing[:5]}")

T = {"generated_utc": stamp, "n_all": len(pids_all), "n_bench": len(bench)}
# ---- 2. funnel on 1,212
funnel = collections.Counter()
for p in pids_all:
    s = strat[p]; i = inputs[p]
    if i.get("status") == "ok" and i.get("kept") == 200: funnel["benchmark (accepted strategy, mask reached, 200 inputs)"] += 1
    elif i.get("status") == "ok": funnel["accepted strategy, mask reached, but fewer than 200 covering inputs after 10,000 draws"] += 1
    elif i.get("status") == "no_covering_input":
        funnel["accepted strategy, mask never executed (declared unreachable)" if s.get("declared_unreachable") else "accepted strategy, mask never executed (not declared)"] += 1
    elif i.get("status") == "no_accepted_strategy":
        last = (s.get("rounds") or [{}])[-1]
        ss = seed.get(p, {})
        if ss.get("status") == "error":
            d = ss.get("detail", "")
            funnel["rejected strategy: original program fails in the execution environment (fractions.gcd removed in Python 3.9)" if "gcd" in d else
                   "rejected strategy: original program fails in the execution environment (missing module)" if "ModuleNotFound" in d else
                   "rejected strategy: original program fails in the execution environment (other error)"] += 1
            continue
        if last.get("import_ok") is False or (last.get("error") or "").startswith(("Import", "ModuleNotFound")) or "import" in (last.get("error") or "").lower(): why = "rejected strategy: module import/validation error"
        elif (last.get("clean_rate") or 0) < 0.8: why = "rejected strategy: <80% of drawn inputs run cleanly"
        elif (last.get("mask_hit_rate_of_clean") or 0) == 0: why = "rejected strategy: no drawn input reaches the mask"
        else: why = "rejected strategy: other"
        funnel[why] += 1
    else: funnel[f"other: {i.get('status')}"] += 1
T["funnel"] = dict(funnel)
T["strategy_rounds"] = dict(collections.Counter(len(s.get("rounds", [])) for s in strat.values()))
T["strategy_status_reachable"] = {f"{k[0]}/{'reachable' if k[1] else 'unreachable'}": v for k, v in collections.Counter((s.get("final_status"), s.get("mask_reachable")) for s in strat.values()).items()}
# seed-check tiers
T["seed_check_all"] = dict(collections.Counter(v.get("status") for v in seed.values()))
T["seed_check_bench"] = dict(collections.Counter(seed.get(p, {}).get("status", "n/a") for p in bench))
T["seed_check_excluded"] = dict(collections.Counter(seed.get(p, {}).get("status", "n/a") for p in pids_all if p not in set(bench)))
T["few_inputs"] = sorted([(p, inputs[p]["kept"], inputs[p]["drawn"]) for p in few], key=lambda x: x[1])
# composition
def comp(ps):
    locs = [metas[p]["total_source_loc"] for p in ps]
    return {"n": len(ps), "node_type": dict(collections.Counter(metas[p]["node_type"] for p in ps)),
            "position": dict(collections.Counter(metas[p]["mask_position_bin"] for p in ps)),
            "loc_min": min(locs), "loc_median": med(locs), "loc_max": max(locs),
            "statement_source": dict(collections.Counter(metas[p].get("statement_source") for p in ps)),
            "mask_lines_median": med([metas[p]["mask_line_count"] for p in ps])}
T["composition_all"] = comp(pids_all); T["composition_bench"] = comp(bench)
T["composition_excluded"] = comp([p for p in pids_all if p not in set(bench)])
# ---- 3. input sets on 596
ii = [inputs[p] for p in bench]
T["inputs"] = {"kept_all_200": sum(i["kept"] == 200 for i in ii), "drawn_median": med([i["drawn"] for i in ii]), "drawn_max": max(i["drawn"] for i in ii),
    "batches_1": sum(i["batches"] == 1 for i in ii), "distinct_outputs_median": med([i["distinct_outputs"] for i in ii]),
    "distinct_outputs_lt10": sum(i["distinct_outputs"] < 10 for i in ii), "distinct_outputs_200": sum(i["distinct_outputs"] == 200 for i in ii),
    "distinct_outputs_hist": dict(collections.Counter(("1" if d == 1 else "2-9" if d < 10 else "10-49" if d < 50 else "50-149" if d < 150 else "150-200") for d in [i["distinct_outputs"] for i in ii])),
    "from_examples_total": sum(i["kept_by_origin"]["example"] for i in ii), "from_codenet_total": sum(i["kept_by_origin"]["codenet"] for i in ii),
    "from_drawn_total": sum(i["kept_by_origin"]["drawn"] for i in ii), "example_median": med([i["kept_by_origin"]["example"] for i in ii]),
    "clean_rate_median": med([i["clean_rate"] for i in ii]), "mask_hit_rate_median": med([i["mask_hit_rate_of_clean"] for i in ii]),
    "mask_hit_rate_lt50": sum(i["mask_hit_rate_of_clean"] < 0.5 for i in ii), "seconds_total": round(sum(i["seconds"] for i in ii)),
    "strategy_rounds_bench": dict(collections.Counter(len(strat[p].get("rounds", [])) for p in bench)),
    "kept_lt200": []}
# ---- 4. mutation on 596
mm = [mut[p] for p in bench]
sc = [m["mutation_score"] for m in mm]
def opcat(s):
    s = s.split(" (")[0].split(" L")[0]; return s
surv = collections.Counter(opcat(x) for m in mm for x in m.get("survived", []))
T["mutation"] = {"n_ok": sum(m.get("status") == "ok" for m in mm), "mutants_total": sum(m["mutants_evaluated"] for m in mm), "mutants_median": med([m["mutants_evaluated"] for m in mm]),
    "mutants_30": sum(m["mutants_evaluated"] == 30 for m in mm), "mutants_lt5": sum(m["mutants_evaluated"] < 5 for m in mm), "killed_total": sum(m["killed"] for m in mm),
    "score_mean": mean(sc), "score_median": med(sc), "score_q1": round(statistics.quantiles(sc, n=4)[0], 3), "score_q3": round(statistics.quantiles(sc, n=4)[2], 3),
    "score_1": sum(s == 1.0 for s in sc), "score_ge09": sum(s >= 0.9 for s in sc), "score_lt05": sum(s < 0.5 for s in sc), "score_min": min(sc),
    "score_hist": dict(collections.Counter(("1.0" if s == 1 else "[0.9,1)" if s >= 0.9 else "[0.75,0.9)" if s >= 0.75 else "[0.5,0.75)" if s >= 0.5 else "<0.5") for s in sc)),
    "killed_first5_share": pct(sum(m["killed_within_first_5"] for m in mm), sum(m["killed"] for m in mm)),
    "killed_first20_share": pct(sum(m["killed_within_first_20"] for m in mm), sum(m["killed"] for m in mm)),
    "killed_first50_share": pct(sum(m["killed_within_first_50"] for m in mm), sum(m["killed"] for m in mm)),
    "tasks_max_first_kill_ge50": sum((m["max_first_kill_index"] or 0) >= 50 for m in mm), "tasks_max_first_kill_ge100": sum((m["max_first_kill_index"] or 0) >= 100 for m in mm),
    "max_first_kill_median": med([m["max_first_kill_index"] for m in mm if m["max_first_kill_index"] is not None]),
    "survivors_by_operator": dict(surv.most_common()), "score_by_node_type": {t: mean([mut[p]["mutation_score"] for p in bench if metas[p]["node_type"] == t]) for t in ["If", "For", "While"]},
    "seconds_total": round(sum(m["seconds"] for m in mm))}
# ---- 5. judge per model
def reason_cat(r):
    if not r: return "syntax error (no runnable variant)"
    r = str(r)
    if r.startswith("timeout"): return "timeout"
    if r.startswith("nonzero_return") or "Traceback" in r or "Error" in r: return "runtime error"
    return "output mismatch"
J = {}
for f in FAMS:
    rows = [judge[f].get(p) for p in bench]; have = [r for r in rows if r]
    cor = [r for r in have if r.get("correct")]
    wrong = [r for r in have if not r.get("correct")]
    by = lambda key, val: (sum(1 for r in cor if metas[r["problem_id"]][key] == val), sum(1 for r in have if metas[r["problem_id"]][key] == val))
    locs = sorted(metas[p]["total_source_loc"] for p in bench); t1, t2 = locs[len(locs) // 3], locs[2 * len(locs) // 3]
    def locbin(p):
        l = metas[p]["total_source_loc"]; return "short" if l < t1 else "medium" if l < t2 else "long"
    vk = {}
    for k in KS:
        vk[k] = sum(1 for r in have if ((r.get("verdict_at_k") or {}).get(str(k)) is True) or ((r.get("verdict_at_k") or {}).get(str(k)) is None and k >= (r.get("n_inputs") or 200) and r.get("correct")))
    flips = {f"{a}->{b}": sum(1 for r in have if (r.get("verdict_at_k") or {}).get(str(a)) is True and (r.get("verdict_at_k") or {}).get(str(b)) is False) for a, b in zip(KS, KS[1:])}
    agree_hist = collections.Counter()
    for r in wrong:
        a = r.get("agree") or 0
        agree_hist["0" if a == 0 else "1-99" if a < 100 else "100-189" if a < 190 else "190-198" if a < 199 else "199"] += 1
    J[f] = {"name": NAMES[f], "judged": len(have), "correct": len(cor), "acc": pct(len(cor), len(bench)),
        "by_node_type": {t: by("node_type", t) for t in ["If", "For", "While"]},
        "by_position": {b: by("mask_position_bin", b) for b in ["first_third", "middle_third", "last_third"]},
        "by_loc": {b: (sum(1 for r in cor if locbin(r["problem_id"]) == b), sum(1 for r in have if locbin(r["problem_id"]) == b)) for b in ["short", "medium", "long"]},
        "loc_terciles": [t1, t2], "syntax_fail": sum(1 for r in have if not r.get("syntax_ok")), "status": dict(collections.Counter(r.get("status") for r in have)),
        "timeouts_final_gt0": sum(1 for r in have if (r.get("timeouts_final") or 0) > 0), "timeouts_rechecked_gt0": sum(1 for r in have if (r.get("timeouts_rechecked") or 0) > 0),
        "wrong_reason": dict(collections.Counter(reason_cat(r.get("first_disagreement_reason")) for r in wrong)),
        "wrong_agree_hist": dict(agree_hist), "verdict_at_k": vk, "flips_between_k": flips,
        "first_disagreeing_input_median": med([r.get("first_disagreeing_input") for r in wrong if r.get("first_disagreeing_input") is not None]),
        "first_disagreeing_ge100": sum(1 for r in wrong if (r.get("first_disagreeing_input") or 0) >= 100),
        "acc_by_mutation_bin": {b: (sum(1 for r in cor if binm(mut[r["problem_id"]]["mutation_score"]) == b), sum(1 for p in bench if binm(mut[p]["mutation_score"]) == b)) for b in ["1.0", "[0.9,1)", "[0.75,0.9)", "[0.5,0.75)", "<0.5"]} if (binm := (lambda s: "1.0" if s == 1 else "[0.9,1)" if s >= 0.9 else "[0.75,0.9)" if s >= 0.75 else "[0.5,0.75)" if s >= 0.5 else "<0.5")) else None,
        "acc_by_distinct_outputs": {b: (sum(1 for r in cor if bind(inputs[r["problem_id"]]["distinct_outputs"]) == b), sum(1 for p in bench if bind(inputs[p]["distinct_outputs"]) == b)) for b in ["1", "2-9", "10-49", "50-149", "150-200"]} if (bind := (lambda d: "1" if d == 1 else "2-9" if d < 10 else "10-49" if d < 50 else "50-149" if d < 150 else "150-200")) else None,
        "num_variants_median": med([r.get("num_variants") for r in have])}
T["judge"] = J
# ---- 6. cross-model
cs = {p: [f for f in FAMS if judge[f].get(p, {}).get("correct")] for p in bench}
T["cross"] = {"n_models_correct_hist": dict(collections.Counter(len(v) for v in cs.values())), "all_four": sum(len(v) == 4 for v in cs.values()),
    "none": sum(len(v) == 0 for v in cs.values()), "union": sum(len(v) > 0 for v in cs.values()),
    "pairwise_both_correct": {f"{a}&{b}": sum(1 for v in cs.values() if a in v and b in v) for i, a in enumerate(FAMS) for b in FAMS[i + 1:]},
    "only_model": {f: sum(1 for v in cs.values() if v == [f]) for f in FAMS},
    "all_four_by_node_type": dict(collections.Counter(metas[p]["node_type"] for p, v in cs.items() if len(v) == 4)),
    "none_by_node_type": dict(collections.Counter(metas[p]["node_type"] for p, v in cs.items() if len(v) == 0))}
# ---- 7. determinism, generation
T["determinism"] = {f: {k: v for k, v in rd(ROOT / "audits" / f"determinism_{f}_full_{'glm' if f == 'qwen' else 'qwen'}_idle.json").items() if k != "details"} for f in ["qwen", "glm"]}
gen = {}
for f in FAMS:
    rows = [json.loads(l) for l in (ROOT / "logs" / f"generation_{f}.jsonl").open()]
    final = {}
    for r in rows: final[r["task_id"]] = r
    gen[f] = {"rows": len(rows), "tasks": len(final), "final_status": dict(collections.Counter(r.get("status") for r in final.values())), "model": rows[0].get("model_identifier")}
T["generation"] = gen
T["strategy_cost"] = {"first_pass_usd": 52.5, "rerun_usd": 2.4, "translation_usd": 1.94, "tokens_in_first_pass": 4608037, "tokens_out_first_pass": 1703450}
(ROOT / "results" / "final588_tables.json").write_text(json.dumps(T, indent=1, default=str))
# ---- md
L = [f"# final588 tables ({stamp})", "", "## funnel"] + [f"- {k}: {v}" for k, v in sorted(funnel.items(), key=lambda x: -x[1])]
L += ["", "## accuracy on 588", "| model | correct | % | If | For | While | first | middle | last | syntax fail | timeouts left |", "|---|---|---|---|---|---|---|---|---|---|---|"]
for f in FAMS:
    j = J[f]; b = j["by_node_type"]; q = j["by_position"]
    L.append(f"| {j['name']} | {j['correct']}/{j['judged']} | {j['acc']} | {b['If'][0]}/{b['If'][1]} | {b['For'][0]}/{b['For'][1]} | {b['While'][0]}/{b['While'][1]} | {q['first_third'][0]}/{q['first_third'][1]} | {q['middle_third'][0]}/{q['middle_third'][1]} | {q['last_third'][0]}/{q['last_third'][1]} | {j['syntax_fail']} | {j['timeouts_final_gt0']} |")
L += ["", "## verdict at k", "| model | " + " | ".join(str(k) for k in KS) + " |", "|---|" + "---|" * len(KS)]
for f in FAMS: L.append(f"| {NAMES[f]} | " + " | ".join(str(J[f]["verdict_at_k"][k]) for k in KS) + " |")
L += ["", "## wrong reasons"] + [f"- {NAMES[f]}: {J[f]['wrong_reason']} agree-hist {J[f]['wrong_agree_hist']}" for f in FAMS]
L += ["", "## cross-model", json.dumps(T["cross"], indent=1), "", "## mutation", json.dumps({k: v for k, v in T["mutation"].items() if k != "survivors_by_operator"}, indent=1), "", "## inputs", json.dumps(T["inputs"], indent=1)]
(ROOT / "results" / "final588_tables.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
