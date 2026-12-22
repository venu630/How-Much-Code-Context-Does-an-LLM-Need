#!/usr/bin/env python3
# PORTED 2026-11-21 for empirical_bench_claude309_v1 (per-model empirical validation, claude N=309) from <SERVER_ROOT>/empirical_bench95_v1/scripts/stage6_tokens.py; substitutions in PORT_LOG.json.
"""STAGE 6 -- empirical token reduction of every built set for every model that uses it, with the counting mechanism of
ablation_dataset_bench_claude309/token_counts_v1 (Qwen/GLM: pinned HF tokenizers, add_special_tokens=False; Claude/GPT: official
counting endpoints), imported from that study's count script. Baseline B_m = sum_baseline_tokens of the Section 3 inputs.
Mechanism validation: the released single-category counts are reproduced on all 1,045 variants for the local tokenizers
and on one variant per category for the API counters. Checkpointed; the ablated side is visible_code_ablated.py."""
import argparse, csv, hashlib, json, os, sys
from datetime import datetime, timezone
from pathlib import Path
C = Path("<SERVER_ROOT>")
AB = C / "ablation_dataset_bench_claude309"; TC = AB / "token_counts_v1"; NEW = C / "empirical_bench_claude309_v1"
sys.dont_write_bytecode = True; sys.path.insert(0, str(TC / "scripts"))
import count_bench_claude309_ablation_tokens_v1 as CT
CKPT = NEW / "token_counts/ablated_token_checkpoint.jsonl"; CKPT.parent.mkdir(parents=True, exist_ok=True)
def sha(t): return hashlib.sha256(t.encode("utf-8")).hexdigest()
ap = argparse.ArgumentParser(); ap.add_argument("--model", default="all")
ap.add_argument("--anthropic-env", default=str(C / "dataset/configs/secrets/claude.env")); ap.add_argument("--openai-env", default=str(C / "dataset/configs/secrets/gpt.env"))
args = ap.parse_args()
ms = json.loads((NEW / "selection/model_subsets.json").read_text()); fams = list(ms) if args.model == "all" else [args.model]
tids = [json.loads(l)["task_id"] for l in (C / "solved_kit_bench_claude309/dataset/manifest.jsonl").read_text().splitlines() if l.strip()]; assert len(tids) == 309
rel = {}
for r in csv.DictReader((TC / "results/ablation_token_counts_long.csv").open()):
    if r["count_success"] == "True": rel[(r["model_family"], r["ablation_variant"], r["task_id"])] = int(r["ablated_token_count"])
cts = {r["model_family"]: r for r in csv.DictReader((TC / "results/category_token_summary.csv").open())}
done = {}
if CKPT.exists():
    for l in CKPT.read_text().splitlines():
        if l.strip(): r = json.loads(l); done[(r["model_family"], r["subset_id"], r["task_id"])] = r
totals = json.loads((NEW / "token_counts/stage6_ablated_totals.json").read_text()) if (NEW / "token_counts/stage6_ablated_totals.json").exists() else {}
audit = json.loads((NEW / "audits/stage6_tokens.json").read_text()) if (NEW / "audits/stage6_tokens.json").exists() else {}
for fam in fams:
    B = int(cts[fam]["sum_baseline_tokens"])
    inp = {r["Category"]: r for r in csv.DictReader((NEW / "heuristics" / f"{fam}_strategy_inputs.csv").open())}
    counter, meta = CT.build_counter(fam, args); count = lambda t: counter(t)
    print("== %s: %s | baseline B = %d" % (fam, meta.get("tokenizer_or_counting_mechanism"), B), flush=True)
    keys = sorted(k for k in rel if k[0] == fam); n_val = len(keys) if fam in ("qwen", "glm") else 11
    if fam not in ("qwen", "glm"):
        seen = set(); pick = []
        for k in keys:
            if k[1] not in seen: seen.add(k[1]); pick.append(k)
        keys = pick
    ok = bad = 0
    for (_, variant, tid) in keys:
        p = AB / "datasets" / variant / tid / "visible_code_ablated.py"
        if count(p.read_text(encoding="utf-8")) == rel[(fam, variant, tid)]: ok += 1
        else: bad += 1; print("  MECHANISM MISMATCH", fam, variant, tid)
    print("  mechanism validation vs released counts: %d/%d" % (ok, ok + bad), flush=True)
    if bad: sys.exit("counting mechanism does not reproduce the released numbers for %s" % fam)
    per = {}
    with CKPT.open("a", encoding="utf-8") as ck:
        for sub in ms[fam]:
            tot = 0
            for tid in tids:
                text = (NEW / "datasets" / sub / tid / "visible_code_ablated.py").read_text(encoding="utf-8"); h = sha(text); k = (fam, sub, tid)
                if k in done and done[k].get("code_sha256") == h: tot += done[k]["ablated_tokens"]; continue
                n = count(text)
                if not isinstance(n, int) or n <= 0: sys.exit("bad count %r for %s" % (n, k))
                ck.write(json.dumps(dict(model_family=fam, subset_id=sub, task_id=tid, code_sha256=h, ablated_tokens=n)) + "\n"); ck.flush(); os.fsync(ck.fileno()); tot += n
            per[sub] = tot
            calc = sum(int(inp[x]["Token reduction (t_i)"]) for x in sub[4:].split("-"))
            print("  %-24s ablated=%6d removed=%6d (%.2f%%)  additive model=%6d (%.2f%%)" % (sub, tot, B - tot, 100.0 * (B - tot) / B, calc, 100.0 * calc / B), flush=True)
    totals[fam] = {k: dict(ablated_tokens=v, baseline_tokens=B) for k, v in per.items()}
    audit[fam] = dict(mechanism=meta, baseline_tokens=B, mechanism_validation_reproduced=ok, mechanism_validation_total=ok + bad, measured_at=datetime.now(timezone.utc).isoformat(),
                      per_combination={k: dict(ablated_tokens=v, empirical_tokens_removed=B - v, empirical_token_reduction_percent=round(100.0 * (B - v) / B, 4)) for k, v in per.items()})
    (NEW / "token_counts/stage6_ablated_totals.json").write_text(json.dumps(totals, indent=1) + "\n"); (NEW / "audits/stage6_tokens.json").write_text(json.dumps(audit, indent=1) + "\n")
print("STAGE 6 TOKENS DONE for", fams)
