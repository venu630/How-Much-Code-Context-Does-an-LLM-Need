#!/usr/bin/env python3
"""W7: mask/program characteristics of the 588 benchmark problems vs the 526 dead-region programs (and the 98 others)."""
import json, collections, statistics
from pathlib import Path
C = Path("<SERVER_ROOT>"); B = C / "benchmark_1212_v1"; ROOT = C / "w7_dead_regions_v1"
metas = {json.loads(l)["problem_id"]: json.loads(l) for l in (B / "manifest.jsonl").open(encoding="utf-8")}
group = {}
for p in metas:
    s = json.loads((B / "inputs" / p / "summary.json").read_text())
    group[p] = "bench588" if (s.get("status") == "ok" and s.get("kept") == 200) else ("dead526" if s.get("status") == "no_covering_input" else "other")
seed = json.load(open(B / "logs" / "seed_check_all_venvprog.json")) if (B / "logs" / "seed_check_all_venvprog.json").exists() else {}
out = {}
for g in ("bench588", "dead526", "other"):
    ms = [metas[p] for p in metas if group[p] == g]
    def q(key):
        xs = [m[key] for m in ms]; return {"median": statistics.median(xs), "mean": round(statistics.mean(xs), 1), "p25": sorted(xs)[len(xs)//4], "p75": sorted(xs)[3*len(xs)//4]}
    out[g] = {"n": len(ms), "node_type": dict(collections.Counter(m["node_type"] for m in ms)),
              "mask_position_bin": dict(collections.Counter(m["mask_position_bin"] for m in ms)),
              "parent_node_type": dict(collections.Counter(m["parent_node_type"] for m in ms).most_common()),
              "mask_line_count": q("mask_line_count"), "total_source_loc": q("total_source_loc"),
              "relative_position": {"mean": round(statistics.mean(m["relative_position"] for m in ms), 3)},
              "seed_check": dict(collections.Counter(seed.get(p, {}).get("status", "n/a") for p in metas if group[p] == g))}
(ROOT / "results" / "set_comparison.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1)); print("COMPARE DONE")
