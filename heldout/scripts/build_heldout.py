#!/usr/bin/env python3
"""Create the held-out validation root heldout_<DS>_v1 for one model family (usage: build_heldout.py <fam>).
Held-out problems = the model's own solved set (solved_kit_bench_<DS>) minus the 95 common-solved problems. The TMEB selections and
the LongCodeZip rates are FROZEN from the common-95 study (Sections 6 and 7): nothing is selected or calibrated on the held-out problems.
(a) ports the frozen drivers of empirical_bench_<DS>_v1 (themselves ports of the run-1 execution scripts) with the manifest size set to
    the held-out count H and the manifest name pattern changed; (b) writes selection/ (the six budget-aware TMEB configurations of this
    family with their source: new multi-category set built here / set already evaluated on this model's own set in Section 5.2 / single
    category of Section 2.2 / empty) and the LongCodeZip rows; (c) builds the NEW multi-category sets on the held-out tasks (stage 3,
    same composition engine, n=1 parity against the released single-category datasets). The LongCodeZip compression (stage2_frozen),
    its manifests (stage3_lcz) and the config (stage 4) follow in the master chain. Nothing outside the new root is written."""
import csv, json, shutil, subprocess, sys
from pathlib import Path
FAM = sys.argv[1]; DS = {"qwen": "qwen205", "claude": "claude309", "gpt": "gpt200", "glm": "glm161"}[FAM]; N = int(DS[len(FAM):])
C = Path("<SERVER_ROOT>")
NEW = C / f"heldout_{DS}_v1"; EMP = C / f"empirical_bench_{DS}_v1"; SRC = EMP / "scripts"; HERE = Path(__file__).resolve().parent
KIT = C / f"solved_kit_bench_{DS}"; COM = C / "common_solved_kit_bench95"
NAME = {"01": "import_statements", "02": "global_declarations", "03": "function_class_signatures", "04": "conditional_headers", "05": "loop_headers", "06": "io_statements",
        "07": "return_control_transfer", "08": "assignment_expression_operations", "09": "comments", "10": "blank_lines", "11": "whitespace_formatting"}
common = {json.loads(l)["task_id"] for l in (COM / "dataset/manifest.jsonl").read_text().splitlines() if l.strip()}; assert len(common) == 95
kit_ids = [json.loads(l)["task_id"] for l in (KIT / "dataset/manifest.jsonl").read_text().splitlines() if l.strip()]; assert len(kit_ids) == N
held = [t for t in kit_ids if t not in common]; H = len(held); assert H == N - 95, (H, N)
assert not NEW.exists(), NEW
for d in ["scripts", "selection", "datasets", "manifests", "configs", "generation", "evaluation", "results", "audits", "logs", "token_counts", "compression"]:
    (NEW / d).mkdir(parents=True)
(NEW / "selection/heldout_task_ids.txt").write_text("\n".join(held) + "\n")
log = {"family": FAM, "N_own": N, "H_heldout": H, "ports": {}}
def port(name, dst, subs, optional=()):
    text = (SRC / name).read_text(encoding="utf-8", errors="surrogateescape"); counts = {}
    for a, b in subs:
        n = text.count(a)
        if n == 0 and a not in optional: sys.exit(f"substitution target not found in {name}: {a[:90]!r}")
        text = text.replace(a, b); counts[a[:70]] = n
    hdr = f"# PORTED 2026-11-29 for heldout_{DS}_v1 (held-out validation, {FAM}: H={H} problems of the own solved set outside the common 95) from {SRC / name}; substitutions in PORT_LOG.json."
    lines = text.split("\n"); text = "\n".join([lines[0], hdr] + lines[1:]) if lines[0].startswith("#!") else hdr + "\n" + text
    (NEW / "scripts" / dst).write_text(text, encoding="utf-8", errors="surrogateescape"); log["ports"][dst] = {"source": str(SRC / name), "substitutions": counts}
ROOT = [(f"empirical_bench_{DS}_v1", f"heldout_{DS}_v1")]
MAN = [(f"_manifest_bench_{DS}.jsonl", f"_manifest_heldout_{DS}.jsonl")]
port("empirical_kit_v1.py", "empirical_kit_v1.py", ROOT + MAN + [(f"EXPECTED_TASKS_PER_CATEGORY = {N}", f"EXPECTED_TASKS_PER_CATEGORY = {H}  # held-out tasks")])
port("generate_common_emp_v1.py", "generate_common_emp_v1.py", ROOT, optional={ROOT[0][0]})
port("evaluate_empirical_v1.py", "evaluate_empirical_v1.py", ROOT, optional={ROOT[0][0]})
port(f"generate_{FAM}_empirical_v1.py", f"generate_{FAM}_empirical_v1.py", ROOT, optional={ROOT[0][0]})
for f in ["llamaserver_client_v2.py", "llamaserver_client_glm_v2.py", "det_check_v2.py", "det_check_glm_v2.py", "combination_ownership_bench95.py"]:
    if (SRC / f).exists(): shutil.copy2(SRC / f, NEW / "scripts" / f); log["ports"][f] = {"source": str(SRC / f), "substitutions": "copied"}
port("stage3_build_combinations.py", "stage3_build_combinations.py", ROOT + MAN + [
    (f"N_TASKS = {N};", f"N_TASKS = {H};"),
    (f'KIT = C / "solved_kit_bench_{DS}"', f'COMMON95 = {{json.loads(l)["task_id"] for l in (C / "common_solved_kit_bench95/dataset/manifest.jsonl").read_text().splitlines() if l.strip()}}  # excluded: held-out tasks only\nKIT = C / "solved_kit_bench_{DS}"'),
    ('task_ids = [r["task_id"] for r in man]; assert len(task_ids) == N_TASKS', 'task_ids = [r["task_id"] for r in man if r["task_id"] not in COMMON95]; assert len(task_ids) == N_TASKS and len(COMMON95) == 95'),
    (f"on the {N}-task per-model kit", f"on the {H} held-out tasks of the {N}-task per-model kit")])
port("stage4_make_config.py", "stage4_make_config.py", ROOT + [
    (f"N_TASKS = {N}", f"N_TASKS = {H}"), (f'== build["n1_parity_checked"] == {11 * N}', f'== build["n1_parity_checked"] == {11 * H}'),
    ('"manifest_pattern": "<subset>_manifest_bench_%s.jsonl"' % DS, '"manifest_pattern": "<subset>_manifest_heldout_%s.jsonl"' % DS),
    (f"ablation counts: %d sets x {N} tasks", f"ablation counts: %d sets x {H} held-out tasks"),
    (f"{N} tasks of the model's own solved set (Section 2.2)", f"{H} held-out tasks (the model's own solved set minus the 95 common-solved problems); selections and LongCodeZip rates frozen from the common-95 study"),
    ('"empirical validation of the Section 3 selections: TMEB (Ceiling-Sweep Greedy) and EMTT (EMTT_2) for beta in {0,0.4,0.6,0.8,1}, "', '"held-out validation of the budget-aware TMEB selections of the common-95 study and of the LongCodeZip rates calibrated against them, "'),
    ('"E in {5,7,16,48,80} pp, T in {5,7,13,27,42} %%; %d distinct combined-category sets for this model, ', '"E in {5,7,11,19,41,71} pp; %d sets/configurations generated for this model (new multi-category TMEB sets + LongCodeZip), "'),
    (f'"{N}/{N} in the selecting run (Section 2.2); the run-1 basis of Section 3.2 is reused, not regenerated"', f'"{H}/{H} on the held-out tasks (own solved set); nothing regenerated"')])
port("audit_empirical_v1.py", "audit_empirical_v1.py", ROOT + MAN + [
    (f"n_units = {N} * len(ms[fam])", f"n_units = {H} * len(ms[fam])"), (f"req(len(man) == {N},", f"req(len(man) == {H},"), (f"req(len(recs) == {N} and", f"req(len(recs) == {H} and"),
    (f'"EMPIRICAL BENCH_{DS.upper()} AUDIT"', f'"HELDOUT {DS.upper()} AUDIT"'), (f"results.jsonl rows = {N} per subset", f"results.jsonl rows = {H} per subset")])
for f in ["stage2_frozen_lcz_heldout.py", "stage3_lcz_manifests_heldout.py", "stage5_heldout.py", "stage6_tokens_heldout.py"]:
    if (HERE / f).exists(): shutil.copy2(HERE / f, NEW / "scripts" / f)
# ---- selection: the six budget-aware TMEB configurations of this family (common-95 study) and their source on the held-out tasks
chosen = list(csv.DictReader((HERE / "chosen" / f"chosen_paper_grid_{FAM}.csv").open())); assert len(chosen) == 6
sec52 = json.loads((EMP / "selection/model_subsets.json").read_text())[FAM]
rates = {int(r["budget"]): r for r in csv.DictReader((C / "longcodezip_bench95_v1/selection" / f"calibrated_rates_{FAM}.csv").open())}; assert len(rates) == 6
conf, uniq = [], []
for r in chosen:
    b = int(float(r["budget"])); cats = r["S_star"]; size = int(r["|S|"])
    sub = "(empty)" if size == 0 else "sub-" + cats.replace("+", "-")
    if size == 0: src = "empty"
    elif size == 1: src = "ablation_run_section2.2"
    elif sub in sec52: src = "reused_section5.2"
    else: src = "new"
    conf.append(dict(model_family=FAM, problem="TMEB", beta=r["beta_star"].rstrip("0").rstrip(".") if "." in r["beta_star"] else r["beta_star"], budget_pp=b, subset_id=sub, categories=cats if size else "(empty)",
                     names="+".join(NAME[x] for x in cats.split("+")) if size else "(empty)", size=size, predicted_error_pp=r["E_beta"], source=src,
                     insample_measured_reduction=rates[b]["meas_T"], insample_empirical_error=rates[b]["emp_err"], lcz_config=f"lcz_{FAM}_b{b:02d}", lcz_rate=rates[b]["calibrated_rate"], lcz_unreachable=rates[b]["unreachable"]))
    if src == "new" and sub not in [u["subset_id"] for u in uniq]:
        uniq.append(dict(subset_id=sub, categories=cats, category_names="+".join(NAME[x] for x in cats.split("+")), size=size, models=FAM, n_configs=1, **{f"{FAM}_configs": 1}))
    elif src == "new":
        for u in uniq:
            if u["subset_id"] == sub: u["n_configs"] += 1; u[f"{FAM}_configs"] += 1
with (NEW / "selection/configurations.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(conf[0].keys())); w.writeheader(); w.writerows(conf)
with (NEW / "selection/unique_combinations.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(uniq[0].keys())); w.writeheader(); w.writerows(uniq)
lcz = [f"lcz_{FAM}_b{b:02d}" for b in sorted(rates)]
(NEW / "selection/model_subsets.json").write_text(json.dumps({FAM: [u["subset_id"] for u in uniq] + lcz}, indent=1) + "\n")
(NEW / "selection/tmeb_subsets.json").write_text(json.dumps({FAM: [u["subset_id"] for u in uniq]}, indent=1) + "\n")
log["selection"] = {c["budget_pp"]: (c["subset_id"], c["source"], c["lcz_config"], c["lcz_rate"]) for c in conf}
(NEW / "scripts/PORT_LOG.json").write_text(json.dumps(log, indent=2) + "\n")
for f in ["generate_common_emp_v1.py", "evaluate_empirical_v1.py", "stage3_build_combinations.py", "stage4_make_config.py", "audit_empirical_v1.py", "empirical_kit_v1.py"]:
    t = "\n".join(l for l in (NEW / "scripts" / f).read_text(errors="surrogateescape").splitlines() if not l.lstrip().startswith("#") and " x " not in l and "tests" not in l)  # code lines; docstring arithmetic and the 200-tests checks skipped
    for bad in [f"empirical_bench_{DS}_v1", f"_manifest_bench_{DS}.jsonl", f"= {N}\n", f"= {N} ", f"/{N}", f"== {N}", f"{N} *"]:
        if bad in t: sys.exit(f"{f} still references {bad!r}")
print("BUILD ROOT OK", NEW, "H =", H, "| TMEB sources:", {c["budget_pp"]: c["source"] for c in conf}, "| new sets:", [u["subset_id"] for u in uniq], "| lcz:", lcz, "| prompts to generate:", (len(uniq) + len(lcz)) * H)
PY = "/home/<user>/paper_a/bin/python"
if uniq:
    print("=== stage3_build_combinations.py", flush=True); r = subprocess.run([PY, str(NEW / "scripts/stage3_build_combinations.py")], cwd=str(NEW / "scripts"), text=True, capture_output=True)
    (NEW / "logs/stage3_build_combinations.log").write_text(r.stdout + r.stderr); print(r.stdout[-2500:], r.stderr[-2000:])
    if r.returncode != 0: sys.exit("stage3 FAILED rc=%d" % r.returncode)
print("BUILD DONE", DS)
