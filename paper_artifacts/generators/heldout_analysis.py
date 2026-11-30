#!/usr/bin/env python3
"""Held-out validation (reviewer W3): for every model and error budget, the budget-aware TMEB selection chosen on the common 95 and the
LongCodeZip configuration calibrated against it on the common 95 are both applied unchanged to the model's other solved problems.
In-sample numbers: laptop canonical files (longcodezip_bench95/selection/matched_rates_tmeb_bench95.csv = TMEB, singletons carry the
ablation value; longcodezip_bench95/server/results/lcz_{error,tokens}_per_configuration.csv = LongCodeZip).
Held-out numbers: heldout/server/reference/{reference_units,reference_tokens}.csv (singletons from the Section 2.2 ablation, reused sets
from Section 5.2, filtered to held-out tasks); heldout/server/reference/heldout_units.csv (new TMEB sets + LongCodeZip, after POST DONE);
heldout/server/<fam>/token_counts/heldout_ablated_tokens_<fam>.csv, heldout/server/<fam>/compression/compression_log_<fam>.jsonl.
Writes heldout/analysis/heldout_pairs.csv and heldout_summary.json; the table/section writer reads those."""
import csv, json, collections, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; P = ROOT.parent; OUT = ROOT / "analysis"; OUT.mkdir(exist_ok=True)
FAM = ["qwen", "claude", "gpt", "glm"]; NAME = {"qwen": "Qwen3-Coder-Next", "claude": "Claude Sonnet 4.6", "gpt": "GPT-5.4-mini", "glm": "GLM-4.5-Air"}
BUD = [5, 7, 11, 19, 41, 71]
def load(f): return list(csv.DictReader(open(f)))
ins_t = {(r["model"], int(r["budget"])): r for r in load(P / "longcodezip_bench95/selection/matched_rates_tmeb_bench95.csv")}
ins_le = {(r["family"], r["config"]): r for r in load(P / "longcodezip_bench95/server/results/lcz_error_per_configuration.csv")}
ins_lt = {(r["family"], r["config"]): r for r in load(P / "longcodezip_bench95/server/results/lcz_tokens_per_configuration.csv")}
ref_u = collections.defaultdict(list)
for r in load(ROOT / "server/reference/reference_units.csv"):
    if r["heldout"] == "1": ref_u[(r["study"], r["fam"], r["set"])].append(r)
ref_t = collections.defaultdict(dict); base_t = collections.defaultdict(dict)
for r in load(ROOT / "server/reference/reference_tokens.csv"):
    if r["heldout"] == "1": ref_t[(r["source"], r["fam"], r["set"])][r["task"]] = int(r["ablated_tokens"]); base_t[r["fam"]][r["task"]] = int(r["baseline_tokens"])
new_u = collections.defaultdict(list)
hu = ROOT / "server/reference/heldout_units.csv"
if hu.exists():
    for r in load(hu): new_u[(r["fam"], r["set"])].append(r)
new_t = collections.defaultdict(dict); lcz_t = collections.defaultdict(dict)
for f in FAM:
    p = ROOT / f"server/{f}/token_counts/heldout_ablated_tokens_{f}.csv"
    if p.exists():
        for r in load(p): new_t[(f, r["set"])][r["task"]] = int(r["ablated_tokens"])
    p = ROOT / f"server/{f}/compression/compression_log_{f}.jsonl"
    if p.exists():
        for l in p.open():
            if l.strip(): d = json.loads(l); lcz_t[(f, d["config"])][d["task_id"]] = int(d["target_visible_tokens"])
rows = []; missing = []
for f in FAM:
    conf = load(ROOT / f"server/{f}/selection/configurations.csv") if (ROOT / f"server/{f}/selection/configurations.csv").exists() else load(ROOT / f"chosen/chosen_paper_grid_{f}.csv")
    held = [l.strip() for l in (ROOT / f"server/{f}/selection/heldout_task_ids.txt").read_text().splitlines() if l.strip()] if (ROOT / f"server/{f}/selection/heldout_task_ids.txt").exists() else sorted({r["task"] for k, v in ref_u.items() if k[1] == f for r in v})
    H = len(held); B = sum(base_t[f][t] for t in held)
    for c in conf:
        b = int(float(c.get("budget_pp") or c.get("budget"))); sub = c.get("subset_id") or ("(empty)" if c["|S|"] == "0" else "sub-" + c["S_star"].replace("+", "-"))
        src = c.get("source") or ("empty" if sub == "(empty)" else ("ablation_run_section2.2" if sub.count("-") == 1 else "new"))
        it = ins_t[(f, b)]; lc = f"lcz_{f}_b{b:02d}"
        # ---- TMEB on held-out
        if src == "empty": units = None; e_t = 0.0; corr = H; fail = 0; to = 0; unres = 0; red_t = 0.0
        else:
            if src == "ablation_run_section2.2": units = ref_u[("ablation_2.2", f, sub)]; toks = ref_t[("ablation_2.2", f, sub)]
            elif src == "reused_section5.2": units = ref_u[("empirical_5.2", f, sub)]; toks = ref_t[("empirical_5.2", f, sub)]
            else: units = new_u.get((f, sub), []); toks = new_t.get((f, sub), {})
            if len(units) != H: missing.append((f, b, sub, src, len(units))); units = None
            if units is None: e_t = corr = fail = to = unres = red_t = None
            else:
                corr = sum(int(u["correct"]) for u in units); fail = H - corr; e_t = 100.0 * fail / H; to = sum(u["final_class"] == "timeout" for u in units); unres = sum(int(u.get("unresolved", 0) or 0) for u in units)
                red_t = 100.0 * (B - sum(toks[t] for t in held)) / B if all(t in toks for t in held) else None
        # ---- LongCodeZip on held-out
        lu = new_u.get((f, lc), []); lt = lcz_t.get((f, lc), {})
        if len(lu) == H: lcorr = sum(int(u["correct"]) for u in lu); e_l = 100.0 * (H - lcorr) / H; lto = sum(u["final_class"] == "timeout" for u in lu); lun = sum(int(u.get("unresolved", 0) or 0) for u in lu)
        else: lcorr = e_l = lto = lun = None; missing.append((f, b, lc, "lcz", len(lu)))
        red_l = 100.0 * (B - sum(lt[t] for t in held)) / B if all(t in lt for t in held) and lt else None
        ie = ins_le.get((f, lc)); itk = ins_lt.get((f, lc))
        rows.append(dict(model=f, budget=b, beta=it["beta"], set=it["set"], subset_id=sub, size=0 if sub == "(empty)" else sub.count("-"), source=src, H=H,
            ins_tmeb_error=float(it["emp_err"]), ins_tmeb_reduction=float(it["meas_T"]), ins_lcz_error=float(ie["error_pp"]) if ie else None, ins_lcz_reduction=float(itk["reduction_visible_pct"]) if itk else None,
            ho_tmeb_error=None if e_t is None else round(e_t, 4), ho_tmeb_correct=corr, ho_tmeb_failures=fail, ho_tmeb_timeouts=to, ho_tmeb_unresolved=unres, ho_tmeb_reduction=None if red_t is None else round(red_t, 4),
            ho_lcz_error=None if e_l is None else round(e_l, 4), ho_lcz_correct=lcorr, ho_lcz_timeouts=lto, ho_lcz_unresolved=lun, ho_lcz_reduction=None if red_l is None else round(red_l, 4)))
for r in rows:
    r["ins_lower"] = None if r["ins_lcz_error"] is None else ("TMEB" if r["ins_tmeb_error"] < r["ins_lcz_error"] else "LCZ" if r["ins_lcz_error"] < r["ins_tmeb_error"] else "tie")
    r["ho_lower"] = None if r["ho_tmeb_error"] is None or r["ho_lcz_error"] is None else ("TMEB" if r["ho_tmeb_error"] < r["ho_lcz_error"] else "LCZ" if r["ho_lcz_error"] < r["ho_tmeb_error"] else "tie")
    r["ho_tmeb_within"] = None if r["ho_tmeb_error"] is None else r["ho_tmeb_error"] <= r["budget"] + 1e-9
    r["ho_lcz_within"] = None if r["ho_lcz_error"] is None else r["ho_lcz_error"] <= r["budget"] + 1e-9
    r["ins_tmeb_within"] = r["ins_tmeb_error"] <= r["budget"] + 1e-9; r["ins_lcz_within"] = None if r["ins_lcz_error"] is None else r["ins_lcz_error"] <= r["budget"] + 1e-9
    r["tmeb_shift"] = None if r["ho_tmeb_error"] is None else round(r["ho_tmeb_error"] - r["ins_tmeb_error"], 4)
    r["lcz_shift"] = None if r["ho_lcz_error"] is None or r["ins_lcz_error"] is None else round(r["ho_lcz_error"] - r["ins_lcz_error"], 4)
with (OUT / "heldout_pairs.csv").open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
done = [r for r in rows if r["ho_lower"] is not None]
summ = dict(pairs=len(rows), pairs_complete=len(done), missing=missing,
            ins=dict(tmeb=sum(r["ins_lower"] == "TMEB" for r in rows), lcz=sum(r["ins_lower"] == "LCZ" for r in rows), tie=sum(r["ins_lower"] == "tie" for r in rows), tmeb_within=sum(bool(r["ins_tmeb_within"]) for r in rows), lcz_within=sum(bool(r["ins_lcz_within"]) for r in rows)),
            ho=dict(tmeb=sum(r["ho_lower"] == "TMEB" for r in done), lcz=sum(r["ho_lower"] == "LCZ" for r in done), tie=sum(r["ho_lower"] == "tie" for r in done), tmeb_within=sum(bool(r["ho_tmeb_within"]) for r in done), lcz_within=sum(bool(r["ho_lcz_within"]) for r in done)),
            by_budget={b: dict(ins=collections.Counter(r["ins_lower"] for r in rows if r["budget"] == b), ho=collections.Counter(r["ho_lower"] for r in done if r["budget"] == b)) for b in BUD},
            by_source=collections.Counter(r["source"] for r in rows),
            tmeb_shift_mean=round(sum(r["tmeb_shift"] for r in rows if r["tmeb_shift"] is not None) / max(1, sum(1 for r in rows if r["tmeb_shift"] is not None)), 3),
            lcz_shift_mean=round(sum(r["lcz_shift"] for r in done) / max(1, len(done)), 3))
json.dump(summ, (OUT / "heldout_summary.json").open("w"), indent=1, default=str)
print(json.dumps({k: v for k, v in summ.items() if k != "missing"}, indent=0, default=str)); print("missing:", len(missing))
for r in rows: print(r["model"], r["budget"], r["source"], r["subset_id"], "TMEB ins", r["ins_tmeb_error"], "ho", r["ho_tmeb_error"], "red", r["ins_tmeb_reduction"], r["ho_tmeb_reduction"], "| LCZ ins", r["ins_lcz_error"], "ho", r["ho_lcz_error"], "red", r["ins_lcz_reduction"], r["ho_lcz_reduction"])
