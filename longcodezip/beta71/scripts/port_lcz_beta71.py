#!/usr/bin/env python3
"""Create longcodezip_bench95_beta71_v1 (LongCodeZip vs TMEB at the 71 pp budget across the beta grid, common-95) from the finished
longcodezip_bench95_v1 root: ported drivers (experiment-name substitution only), stage scripts with the minimal patches listed in
PATCHES (one calibrated configuration per (model, beta) instead of per budget; no fixed-rate configurations regenerated; lower
calibration bracket for the 80-85 % targets), the model-independent fixed-rate compressions copied for the calibration curve, and the
16 matched-rate targets. Nothing in longcodezip_bench95_v1 is modified."""
import csv, json, re, shutil
from pathlib import Path
C = Path("<SERVER_ROOT>")
OLDR = C / "longcodezip_bench95_v1"; NEWR = C / "longcodezip_bench95_beta71_v1"; OLD = "longcodezip_bench95_v1"; NEW = "longcodezip_bench95_beta71_v1"
HERE = Path(__file__).resolve().parent
assert OLDR.exists() and not NEWR.exists(), NEWR
for d in ("scripts", "logs", "configs", "audits", "manifests", "datasets", "datasets_trials", "compression", "selection", "token_counts", "generation", "evaluation", "results"):
    (NEWR / d).mkdir(parents=True)
HDR = "# PORTED 2026-11-27 for longcodezip_bench95_beta71_v1 (LongCodeZip vs TMEB at 71 pp across beta); experiment-name substitution only.\n"
log = {"source": str(OLDR / "scripts"), "edits": [], "patches": []}
def port(name, text):
    o = text; text = text.replace(OLD, NEW)
    text = (text.split("\n", 1)[0] + "\n" + HDR + text.split("\n", 1)[1]) if text.startswith("#!") else HDR + text
    log["edits"].append({"file": name, "occurrences": o.count(OLD)}); return text
DRIVERS = ["empirical_kit_v1.py", "generate_common_emp_v1.py", "evaluate_empirical_v1.py", "llamaserver_client_v2.py", "llamaserver_client_glm_v2.py", "det_check_v2.py", "det_check_glm_v2.py",
           "generate_qwen_lcz_v1.py", "generate_claude_lcz_v1.py", "generate_gpt_lcz_v1.py", "generate_glm_lcz_v1.py"]
for name in DRIVERS:
    (NEWR / "scripts" / name).write_text(port(name, (OLDR / "scripts" / name).read_text(encoding="utf-8", errors="surrogateescape")), encoding="utf-8", errors="surrogateescape")
PATCHES = {
 "stage2_compress_lcz_bench95.py": [
  ('ap.add_argument("--tol", type=float, default=0.25); ap.add_argument("--max_trials", type=int, default=6)',
   'ap.add_argument("--tol", type=float, default=0.25); ap.add_argument("--max_trials", type=int, default=8)'),
  ('matched = {int(r["budget"]): r for r in csv.DictReader((OUT / "selection/matched_rates_tmeb_bench95.csv").open()) if r["model"] == fam}\nbudgets = [int(x) for x in a.budgets.split(",")]; assert all(b in matched for b in budgets)',
   'matched_rows = [r for r in csv.DictReader((OUT / "selection/matched_rates_tmeb_bench95.csv").open()) if r["model"] == fam]\nbudgets = [int(x) for x in a.budgets.split(",")]; matched_rows = [r for r in matched_rows if int(r["budget"]) in budgets]; assert matched_rows\ndef blab(r): return "b%02d_beta%s" % (int(r["budget"]), r["beta"].replace(".", ""))'),
  ('if a.dry: log("dry: targets " + ", ".join("%d:%s" % (b, matched[b]["meas_T"]) for b in budgets)); sys.exit(0)',
   'if a.dry: log("dry: targets " + ", ".join("%s:%s" % (blab(r), r["meas_T"]) for r in matched_rows)); sys.exit(0)'),
  ('for bb in budgets:\n    m = matched[bb]; T = float(m["meas_T"]); cfgname = "lcz_%s_b%02d" % (fam, bb)',
   'for m in matched_rows:\n    bb = int(m["budget"]); T = float(m["meas_T"]); cfgname = "lcz_%s_%s" % (fam, blab(m))'),
  ('tdir = OUT / "datasets_trials" / ("%s_b%02d" % (fam, bb)) / ("r%.4f" % rate)', 'tdir = OUT / "datasets_trials" / ("%s_%s" % (fam, blab(m))) / ("r%.4f" % rate)'),
  ('src = OUT / "datasets_trials" / ("%s_b%02d" % (fam, bb)) / ("r%.4f" % rate)', 'src = OUT / "datasets_trials" / ("%s_%s" % (fam, blab(m))) / ("r%.4f" % rate)'),
  ('TRI.write(json.dumps(dict(family=fam, budget_pp=bb, target=T,', 'TRI.write(json.dumps(dict(family=fam, budget_pp=bb, beta=m["beta"], target=T,'),
  ('if lo is None: lo = (0.3, None)', 'if lo is None: lo = (0.02, None)'),
 ],
 "stage3_build_manifests_lcz_bench95.py": [
  ('cfgs += [r for r in csv.DictReader(open(p)) if r["kind"] in ("fixed", "calibrated")]', 'cfgs += [r for r in csv.DictReader(open(p)) if r["kind"] in ("calibrated",)]'),
  ('require(all(v == 10 for v in fam_counts.values()), "family config counts %s" % fam_counts)', 'require(all(v == 4 for v in fam_counts.values()), "family config counts %s" % fam_counts)'),
 ],
 "stage4_make_config_lcz_bench95.py": [
  ('assert len(subs) == 10, (fam, subs)', 'assert len(subs) == 4, (fam, subs)'),
  ('"(0.9/0.8/0.6/0.4) and 6 calibrated rates matching the measured token reduction of the budget-aware TMEB set at 5/7/11/19/41/71 pp; "',
   '"(none regenerated here) and 4 calibrated rates matching the measured token reduction of the TMEB selection at 71 pp for beta in {0, 0.6, 0.8, 1} (beta=0.4 is the budget-aware pair of longcodezip_bench95_v1); "'),
  ('"ablation.categories replaced by the 10 LongCodeZip configurations of this family (4 fixed + 6 calibrated)", "ablation counts: 10 configurations x 95 tasks = 950 generations",',
   '"ablation.categories replaced by the 4 LongCodeZip configurations of this family (calibrated to the 71 pp TMEB selections at beta 0/0.6/0.8/1)", "ablation counts: 4 configurations x 95 tasks = 380 generations",'),
 ],
 "audit_lcz_bench95.py": [
  ('assert len(subs) == 10', 'assert len(subs) == 4'),
  ('f"generation units: {n_gen}/950", f"evaluation units: {n_eval}/950"', 'f"generation units: {n_gen}/380", f"evaluation units: {n_eval}/380"'),
 ],
 "stage5_lcz_error_bench95.py": [], "stage6_lcz_tokens_bench95.py": [], "stage2_summary_lcz.py": [], "run_lcz_api.sh": [], "run_lcz_local.sh": [], "run_lcz_post.sh": [],
}
for name, pats in PATCHES.items():
    t = (OLDR / "scripts" / name).read_text(encoding="utf-8")
    assert OLD in t or name in ("stage2_summary_lcz.py",), name
    for old, new in pats:
        assert t.count(old) == 1, (name, old[:60], t.count(old)); t = t.replace(old, new); log["patches"].append({"file": name, "old": old[:80], "new": new[:80]})
    (NEWR / "scripts" / name).write_text(port(name, t) if not name.endswith(".sh") else t.replace(OLD, NEW), encoding="utf-8")
for name in ("run_lcz_api.sh", "run_lcz_local.sh", "run_lcz_post.sh"): assert OLD not in (NEWR / "scripts" / name).read_text()
# model-independent fixed-rate compressions (calibration curve only; not regenerated)
for d in sorted((OLDR / "datasets").glob("lcz_fixed_*")): shutil.copytree(d, NEWR / "datasets" / d.name)
for f in ["configurations_fixed.csv", "compression_log_fixed.jsonl"] + [p.name for p in (OLDR / "compression").glob("done_lcz_fixed_*")]: shutil.copy(OLDR / "compression" / f, NEWR / "compression" / f)
for p in (OLDR / "token_counts").glob("calib_token_checkpoint_*.jsonl"): shutil.copy(p, NEWR / "token_counts" / p.name)   # sha-keyed count cache
rows = list(csv.DictReader((HERE / "matched_rates_tmeb_bench95_beta71.csv").open())); assert len(rows) == 16 and {r["budget"] for r in rows} == {"71"}
shutil.copy(HERE / "matched_rates_tmeb_bench95_beta71.csv", NEWR / "selection/matched_rates_tmeb_bench95.csv")
(NEWR / "PORT_LOG.json").write_text(json.dumps(log, indent=2) + "\n")
t = (NEWR / "scripts/empirical_kit_v1.py").read_text(); assert f'EXPERIMENT = "{NEW}"' in t and OLD not in t
for name in DRIVERS + list(PATCHES): assert OLD not in (NEWR / "scripts" / name).read_text(errors="surrogateescape"), name
print("ported", NEWR, "drivers", len(DRIVERS), "patches", len(log["patches"]), "fixed datasets", len(list((NEWR / "datasets").glob("lcz_fixed_*"))))
