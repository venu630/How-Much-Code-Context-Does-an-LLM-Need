#!/usr/bin/env python3
"""Determinism audit: regenerate the given units with the family's client (same config) and compare byte for byte
with generation/<fam>/<tid>/raw_completion.txt. Writes audits/determinism_<fam>_<tag>.json. Does not touch generation/."""
import argparse, json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import generate_1212 as g
ap = argparse.ArgumentParser(); ap.add_argument("--family", required=True); ap.add_argument("--pids", required=True); ap.add_argument("--tag", required=True)
a = ap.parse_args(); fam = a.family
config = json.loads((g.ROOT / "configs" / f"{fam}_1212.json").read_text()); call, args, preflight = g.ADAPTERS[fam](config, argparse.Namespace(env_file=None))
print("[preflight]", json.dumps(preflight(), default=str)[:200], flush=True)
want = set(a.pids.split(",")); rows = [json.loads(l) for l in (g.ROOT / "prompts_manifest.jsonl").open() if json.loads(l)["problem_id"] in want]
out = []; same = 0
for r in rows:
    ref = (g.ROOT / "generation" / fam / r["task_id"] / "raw_completion.txt").read_text(encoding="utf-8")
    raw, timing = call(Path(r["prompt_path"]).read_text(encoding="utf-8"))
    identical = raw == ref; same += identical
    out.append({"task_id": r["task_id"], "problem_id": r["problem_id"], "identical": identical, "ref_len": len(ref), "new_len": len(raw),
                "cache_n": timing.get("llamaserver_cache_n"), "prompt_n": timing.get("llamaserver_prompt_n"), "seconds": timing.get("generation_seconds")})
    print(f"[{'same' if identical else 'DIFF'}] {r['task_id']} ref={len(ref)} new={len(raw)}", flush=True)
rep = {"family": fam, "tag": a.tag, "units": len(rows), "identical": same, "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "details": out}
(g.ROOT / "audits").mkdir(exist_ok=True); (g.ROOT / "audits" / f"determinism_{fam}_{a.tag}.json").write_text(json.dumps(rep, indent=1))
print(f"[result] {fam} identical {same}/{len(rows)}", flush=True)
