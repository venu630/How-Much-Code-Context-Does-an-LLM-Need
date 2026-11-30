#!/usr/bin/env python3
# PORTED 2026-11-29 for heldout_claude309_v1 (held-out validation, claude: H=214 problems of the own solved set outside the common 95) from <SERVER_ROOT>/empirical_bench_claude309_v1/scripts/audit_empirical_v1.py; substitutions in PORT_LOG.json.
# PORTED 2026-11-21 for heldout_claude309_v1 (per-model empirical validation, claude N=309) from <SERVER_ROOT>/empirical_bench95_v1/scripts/audit_empirical_v1.py; substitutions in PORT_LOG.json.
"""Integrity audit for heldout_claude309_v1, four models (no model calls, nothing executed):
(A) generation: every (subset, task) of each model has raw_completion.txt + generation_metadata.json, status generated,
    prompt digest equal to the manifest digest and to the prompt file, request parameters identical to those recorded in
    run 1 (rq1_bench_claude309_ablation_execution_v1) for the same model, model identifier equal to the run-1 config;
(B) evaluation: every unit has offline_screening_result.json; results.jsonl rows = 214 per subset; evaluation target is the
    kit's masked.py (outside this root); 200 inputs each; summary recount;
(C) kit task files unchanged (sha256 of the kit manifest); no baseline generation under this root;
(D) timeouts listed."""
import csv, json, hashlib, sys
from pathlib import Path
C = Path("<SERVER_ROOT>")
NEW = C / "heldout_claude309_v1"; KIT = C / "solved_kit_bench_claude309"; V1 = C / "ablation_dataset_bench_claude309/rq1_bench_claude309_ablation_execution_v1"
ms = json.loads((NEW / "selection/model_subsets.json").read_text())
fails, timeouts, lines = [], [], []
def req(c, m):
    if not c: fails.append(m)
for fam in ["claude"]:
    REF = json.loads((V1 / "configs" / f"{fam}_bench_claude309_ablation.json").read_text())
    ref_unit = sorted((V1 / "generation" / fam / "01_no_import_statements").glob("task_*/generation_metadata.json"))[0]
    want_params = json.loads(ref_unit.read_text())["request_parameters"]
    n_gen = n_eval = 0; n_units = 214 * len(ms[fam])
    for sub in ms[fam]:
        man = {json.loads(l)["task_id"]: json.loads(l) for l in (NEW / "manifests" / f"{sub}_manifest_heldout_claude309.jsonl").read_text().splitlines() if l.strip()}
        req(len(man) == 214, f"{fam} {sub}: manifest rows {len(man)}")
        for tid, m in man.items():
            g = NEW / "generation" / fam / sub / tid; raw, meta = g / "raw_completion.txt", g / "generation_metadata.json"
            if not (raw.exists() and meta.exists()): fails.append(f"{fam} {sub}/{tid}: missing generation"); continue
            md = json.loads(meta.read_text()); n_gen += 1
            req(md["status"] == "generated", f"{fam} {sub}/{tid}: status {md['status']}")
            req(md["prompt_sha256"] == m["ablated_full_prompt_sha256"], f"{fam} {sub}/{tid}: prompt digest")
            req(hashlib.sha256(Path(m["final_prompt_path"]).read_bytes()).hexdigest() == m["ablated_full_prompt_sha256"], f"{fam} {sub}/{tid}: prompt file digest")
            req(md["request_parameters"] == want_params, f"{fam} {sub}/{tid}: request parameters {md['request_parameters']}")
            req(md["model_identifier"] == REF["model_identifier"], f"{fam} {sub}/{tid}: model {md['model_identifier']}")
            req(raw.stat().st_size > 0, f"{fam} {sub}/{tid}: empty response")
            e = NEW / "evaluation" / fam / sub / tid / "offline_screening_result.json"
            if not e.exists(): fails.append(f"{fam} {sub}/{tid}: missing evaluation"); continue
            n_eval += 1
        rp = NEW / "evaluation" / fam / sub / "results.jsonl"
        if rp.exists():
            recs = [json.loads(l) for l in rp.read_text().splitlines() if l.strip()]
            req(len(recs) == 214 and {r["task_id"] for r in recs} == set(man), f"{fam} {sub}: results rows {len(recs)}")
            for r in recs:
                req(r["total_tests"] == 200, f"{fam} {sub}/{r['task_id']}: tests {r['total_tests']}")
                req(r["evaluation_target"] == "original benchmark masked.py", f"{fam} {sub}/{r['task_id']}: target")
                req(Path(r["evaluation_target_path"]).resolve() == (KIT / "dataset/tasks" / r["task_id"] / "masked.py").resolve(), f"{fam} {sub}/{r['task_id']}: target path")
                req(NEW not in Path(r["evaluation_target_path"]).parents, f"{fam} {sub}/{r['task_id']}: target inside experiment root")
                if r.get("failure_classification") == "timeout": timeouts.append((fam, sub, r["task_id"]))
            summ = json.loads((NEW / "evaluation" / fam / sub / "summary.json").read_text())
            req(summ["fully_correct"] == sum(1 for r in recs if r["fully_correct"]), f"{fam} {sub}: summary recount")
        else: fails.append(f"{fam} {sub}: no results.jsonl")
    lines.append(f"{fam}: subsets {len(ms[fam])}; generation units present {n_gen}/{n_units}; evaluation units present {n_eval}/{n_units}")
kitman = [json.loads(l) for l in (KIT / "dataset/manifest.jsonl").read_text().splitlines() if l.strip()]
bad = 0
for r in kitman:
    for fn, want in r["sha256"].items():
        if hashlib.sha256((KIT / "dataset/tasks" / r["task_id"] / fn).read_bytes()).hexdigest() != want: bad += 1
req(bad == 0, f"kit task files changed: {bad}")
req(not (NEW / "baseline_generation").exists() and not (NEW / "baseline_generations").exists(), "a baseline generation exists under the experiment root")
out = ["HELDOUT CLAUDE309 AUDIT"] + lines + [f"kit task files verified against kit manifest: {sum(len(r['sha256']) for r in kitman)} files, mismatches {bad}",
       "baseline regenerated: no", f"timeouts: {len(timeouts)} " + " ".join(f"{f}/{s}/{t}" for f, s, t in timeouts), f"failures: {len(fails)}"] + [f"  FAIL {f}" for f in fails[:60]] + ["RESULT: " + ("PASS" if not fails else "FAIL")]
(NEW / "audits/audit_empirical_v1.txt").write_text("\n".join(out) + "\n"); print("\n".join(out)); sys.exit(0 if not fails else 1)
