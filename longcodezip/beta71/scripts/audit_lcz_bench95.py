#!/usr/bin/env python3
# PORTED 2026-11-27 for longcodezip_bench95_beta71_v1 (LongCodeZip vs TMEB at 71 pp across beta); experiment-name substitution only.
"""Integrity audit for longcodezip_bench95_beta71_v1, one family (no model calls, nothing executed): every (config, task) has a generation with
status generated, prompt digest = manifest digest, request parameters = run-1 ablation config, model id correct; every unit evaluated
against the kit's masked.py (outside this root) with 200 tests; kit files untouched."""
import csv, hashlib, json, sys
from pathlib import Path
fam = sys.argv[1]
C = Path("<SERVER_ROOT>"); NEW = C / "longcodezip_bench95_beta71_v1"; KIT = C / "common_solved_kit_bench95"; N = 95
cfg = json.loads((NEW / "configs" / f"{fam}_empirical.json").read_text()); REF = json.loads(Path(cfg["derived_from_config"]).read_text())
subs = [r["config"] for r in csv.DictReader((NEW / "selection/lcz_configurations.csv").open()) if r["family"] == fam]; assert len(subs) == 4
PK = {"qwen": ("temperature", "seed", "top_k", "top_p", "num_ctx", "num_predict"), "glm": ("temperature", "seed", "top_k", "top_p", "num_ctx", "num_predict"),
      "claude": ("temperature", "max_tokens"), "gpt": ("temperature", "top_p", "seed", "max_completion_tokens")}[fam]
want = {k: v["sent"] for k, v in REF["generation_parameters"].items() if k in PK}
fails, timeouts = [], []; n_gen = n_eval = 0
def req(c, m):
    if not c: fails.append(m)
for sub in subs:
    man = {json.loads(l)["task_id"]: json.loads(l) for l in (NEW / "manifests" / f"{sub}_manifest_bench95.jsonl").read_text().splitlines() if l.strip()}
    req(len(man) == N, f"{sub}: manifest rows {len(man)}")
    for tid, m in man.items():
        g = NEW / "generation" / fam / sub / tid; raw, meta = g / "raw_completion.txt", g / "generation_metadata.json"
        if not (raw.exists() and meta.exists()): fails.append(f"{sub}/{tid}: missing generation"); continue
        md = json.loads(meta.read_text()); n_gen += 1
        req(md["status"] == "generated", f"{sub}/{tid}: status {md['status']}")
        req(md["prompt_sha256"] == m["ablated_full_prompt_sha256"], f"{sub}/{tid}: prompt digest")
        req(hashlib.sha256(Path(m["final_prompt_path"]).read_bytes()).hexdigest() == m["ablated_full_prompt_sha256"], f"{sub}/{tid}: prompt file digest")
        req(md["request_parameters"] == want, f"{sub}/{tid}: request parameters {md['request_parameters']} != {want}")
        req(md["model_identifier"] == REF["model_identifier"], f"{sub}/{tid}: model {md['model_identifier']}")
        if (NEW / "evaluation" / fam / sub / tid / "offline_screening_result.json").exists(): n_eval += 1
        else: fails.append(f"{sub}/{tid}: missing evaluation")
    rp = NEW / "evaluation" / fam / sub / "results.jsonl"
    if rp.exists():
        recs = [json.loads(l) for l in rp.read_text().splitlines() if l.strip()]
        req(len(recs) == N and {r["task_id"] for r in recs} == set(man), f"{sub}: results rows {len(recs)}")
        for r in recs:
            req(r["total_tests"] == 200, f"{sub}/{r['task_id']}: tests {r['total_tests']}"); req(r["evaluation_target"] == "original benchmark masked.py", f"{sub}/{r['task_id']}: target")
            req(Path(r["evaluation_target_path"]).resolve() == (KIT / "dataset/tasks" / r["task_id"] / "masked.py").resolve(), f"{sub}/{r['task_id']}: target path")
            if r["failure_classification"] == "timeout": timeouts.append((sub, r["task_id"]))
        summ = json.loads((NEW / "evaluation" / fam / sub / "summary.json").read_text())
        req(summ["fully_correct"] == sum(1 for r in recs if r["fully_correct"]), f"{sub}: summary recount")
    else: fails.append(f"{sub}: no results.jsonl")
kitman = [json.loads(l) for l in (KIT / "dataset/manifest.jsonl").read_text().splitlines() if l.strip()]
bad = sum(1 for r in kitman for fn, w in r["sha256"].items() if hashlib.sha256((KIT / "dataset/tasks" / r["task_id"] / fn).read_bytes()).hexdigest() != w)
req(bad == 0, f"kit task files changed: {bad}")
out = [f"LONGCODEZIP BENCH95 AUDIT ({fam})", f"configs: {len(subs)}", f"generation units: {n_gen}/380", f"evaluation units: {n_eval}/380", f"kit files verified: mismatches {bad}",
       "baseline regenerated: no (Table 10 basis 95/95 reused)", f"timeouts: {len(timeouts)}", f"failures: {len(fails)}"] + [f"  FAIL {f}" for f in fails[:50]] + ["RESULT: " + ("PASS" if not fails else "FAIL")]
(NEW / "audits").mkdir(exist_ok=True); (NEW / "audits" / f"audit_lcz_{fam}.txt").write_text("\n".join(out) + "\n"); print("\n".join(out)); sys.exit(0 if not fails else 1)
