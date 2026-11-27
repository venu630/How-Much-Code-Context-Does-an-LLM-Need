#!/usr/bin/env python3
"""Pilot summary: per problem strategy status, inputs kept, mutation score, verdict per model (new differential judge)
and the old 5-test verdict from the final_dataset run 1. Writes pilot/<name>_summary.{json,md}.
Usage: python pilot_summary.py <pids_file> <name>"""
import json, sys
from pathlib import Path
C = Path("<SERVER_ROOT>"); ROOT = C / "benchmark_1212_v1"
OLD = {"qwen": C / "dataset/experiments/qwen_final_dataset/offline_outputs_unified/qwen3_coder_next_q8/qwen_offline_screening_results.jsonl",
       "claude": C / "dataset/experiments/claude_final_dataset/offline_outputs_unified/claude46/claude_offline_screening_results.jsonl",
       "gpt": C / "dataset/experiments/gpt_final_dataset/offline_outputs_unified/gpt54mini/gpt_offline_screening_results.jsonl",
       "glm": C / "dataset/experiments/glm45air_final_dataset/offline_outputs_unified/glm45air_q5km/glm_offline_screening_results.jsonl"}
FAMS = ["qwen", "claude", "gpt", "glm"]
pids = Path(sys.argv[1]).read_text().strip().split(","); name = sys.argv[2]
metas = {json.loads(l)["problem_id"]: json.loads(l) for l in (ROOT / "manifest.jsonl").open(encoding="utf-8")}
old = {f: {json.loads(l)["problem_id"]: json.loads(l) for l in OLD[f].open()} if OLD[f].exists() else {} for f in FAMS}
judge = {}
for f in FAMS:
    p = ROOT / "results" / f"judge_{f}.jsonl"
    judge[f] = {json.loads(l)["problem_id"]: json.loads(l) for l in p.open()} if p.exists() else {}
def rd(p): return json.loads(p.read_text()) if p.exists() else {}
rows = []
for pid in pids:
    m = metas[pid]; st = rd(ROOT / "strategies" / pid / "record.json"); inp = rd(ROOT / "inputs" / pid / "summary.json"); mu = rd(ROOT / "mutation" / pid / "summary.json")
    row = {"problem_id": pid, "task_id": m["task_id"], "node_type": m["node_type"], "position": m["mask_position_bin"], "loc": m["total_source_loc"],
           "strategy": st.get("final_status"), "strategy_rounds": len(st.get("rounds", [])), "mask_reachable": st.get("mask_reachable"),
           "inputs_kept": inp.get("kept"), "inputs_drawn": inp.get("drawn"), "clean_rate": inp.get("clean_rate"), "mask_hit_rate": inp.get("mask_hit_rate_of_clean"),
           "distinct_outputs": inp.get("distinct_outputs"), "mutants": mu.get("mutants_evaluated"), "mutation_score": mu.get("mutation_score"),
           "max_first_kill_index": mu.get("max_first_kill_index"), "survived": mu.get("survived")}
    for f in FAMS:
        j = judge[f].get(pid, {}); o = old[f].get(pid, {})
        row[f"{f}_new"] = (None if not j else ("correct" if j.get("correct") else "wrong")); row[f"{f}_agree"] = j.get("agree")
        row[f"{f}_old5"] = (None if not o else ("correct" if o.get("full_pass") else "wrong")); row[f"{f}_reason"] = j.get("first_disagreement_reason")
        row[f"{f}_verdict_at_k"] = j.get("verdict_at_k")
    rows.append(row)
(ROOT / "pilot" / f"{name}_summary.json").write_text(json.dumps(rows, indent=1))
hdr = ["pid", "type", "pos", "strat", "reach", "kept", "drawn", "hit%", "dout", "mut", "score"] + [f"{f[:3]} new/old" for f in FAMS]
lines = ["| " + " | ".join(hdr) + " |", "|" + "---|" * len(hdr)]
for r in rows:
    cells = [r["problem_id"], r["node_type"], r["position"][:3], str(r["strategy"])[:3], str(r["mask_reachable"])[:1], str(r["inputs_kept"]), str(r["inputs_drawn"]),
             str(None if r["mask_hit_rate"] is None else round(100 * r["mask_hit_rate"])), str(r["distinct_outputs"]), str(r["mutants"]), str(r["mutation_score"])]
    for f in FAMS:
        n = r[f"{f}_new"]; o = r[f"{f}_old5"]; cells.append(f"{(n or '-')[:1]}/{(o or '-')[:1]}" + (f" ({r[f'{f}_agree']})" if n == "wrong" else ""))
    lines.append("| " + " | ".join(cells) + " |")
tot = {f: {"new_correct": sum(r[f"{f}_new"] == "correct" for r in rows), "old_correct": sum(r[f"{f}_old5"] == "correct" for r in rows),
           "flips_old_correct_new_wrong": sum(r[f"{f}_old5"] == "correct" and r[f"{f}_new"] == "wrong" for r in rows),
           "flips_old_wrong_new_correct": sum(r[f"{f}_old5"] == "wrong" and r[f"{f}_new"] == "correct" for r in rows)} for f in FAMS}
md = "\n".join(lines) + "\n\nTotals: " + json.dumps(tot) + "\n"
(ROOT / "pilot" / f"{name}_summary.md").write_text(md); print(md)
