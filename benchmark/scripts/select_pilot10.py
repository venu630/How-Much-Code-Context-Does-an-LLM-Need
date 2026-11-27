#!/usr/bin/env python3
"""Pick 10 pilot problems: 4 If / 3 For / 3 While, all inside the 454-task set (old 5-test verdicts available),
spread over mask positions, at least 2 with translated statements. Deterministic. Writes pilot/pilot10_pids.txt"""
import json
from pathlib import Path
C = Path("<SERVER_ROOT>"); ROOT = C / "benchmark_1212_v1"
old = {json.loads(l)["problem_id"] for l in (C / "dataset/data/final_benchmark/final_dataset/manifest.jsonl").open()}
en = {json.loads(l)["problem_id"]: json.loads(l) for l in (ROOT / "statements/codenet_statements_1212_en.jsonl").open(encoding="utf-8")}
rows = [json.loads(l) for l in (ROOT / "manifest.jsonl").open(encoding="utf-8")]
rows = [r for r in rows if r["problem_id"] in old]
want = {"If": 4, "For": 3, "While": 3}; pos_cycle = ["first_third", "middle_third", "last_third"]
chosen = []
# translated first
tr = [r for r in rows if en[r["problem_id"]]["statement_source"].startswith("translated")]
for r in tr:
    if want[r["node_type"]] > 0 and len([c for c in chosen if en[c["problem_id"]]["statement_source"].startswith("translated")]) < 2:
        chosen.append(r); want[r["node_type"]] -= 1
for nt, k in list(want.items()):
    cands = [r for r in rows if r["node_type"] == nt and r not in chosen]
    i = 0
    while want[nt] > 0 and cands:
        pos = pos_cycle[i % 3]; i += 1
        pick = next((r for r in cands if r["mask_position_bin"] == pos), cands[0])
        chosen.append(pick); cands.remove(pick); want[nt] -= 1
(ROOT / "pilot").mkdir(exist_ok=True)
(ROOT / "pilot" / "pilot10_pids.txt").write_text(",".join(r["problem_id"] for r in chosen))
for r in chosen: print(r["problem_id"], r["task_id"], r["node_type"], r["mask_position_bin"], en[r["problem_id"]]["statement_source"], "loc", r["total_source_loc"])
