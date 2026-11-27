#!/usr/bin/env python3
"""
benchmark_1212 step 4a: extract Project CodeNet sample input/output and problem metadata for the 1,212 problems.
Reads the corpus tarball once (streaming, read-only). Writes benchmark_1212_v1/seeds/codenet_io/<pid>/{input.txt,output.txt},
seeds/problem_list.csv (CodeNet metadata/problem_list.csv), seeds/seeds_report.json.
"""
import csv, hashlib, io, json, tarfile, time
from pathlib import Path
BASE = Path("<SERVER_ROOT>")
TARBALL = BASE / "PaperA_CodeNet_Completion" / "raw" / "Project_CodeNet.tar.gz"
ROOT = BASE / "benchmark_1212_v1"; OUT = ROOT / "seeds"
pids = {json.loads(l)["problem_id"] for l in (ROOT / "manifest.jsonl").open()}
assert len(pids) == 1212
(OUT / "codenet_io").mkdir(parents=True, exist_ok=True)
start = time.time(); got = {}; plist = None; scanned = 0
PREFIX = "Project_CodeNet/derived/input_output/data/"
with tarfile.open(TARBALL, "r|gz") as tar:
    for m in tar:
        scanned += 1
        if not m.isfile(): continue
        n = m.name
        if n == "Project_CodeNet/metadata/problem_list.csv":
            plist = tar.extractfile(m).read(); (OUT / "problem_list.csv").write_bytes(plist); continue
        if n.startswith(PREFIX):
            rest = n[len(PREFIX):].split("/")
            if len(rest) == 2 and rest[0] in pids and rest[1] in ("input.txt", "output.txt"):
                data = tar.extractfile(m).read()
                d = OUT / "codenet_io" / rest[0]; d.mkdir(exist_ok=True); (d / rest[1]).write_bytes(data)
                got.setdefault(rest[0], {})[rest[1]] = {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}
        if scanned % 2000000 == 0: print(f"[progress] members {scanned:,} pids {len(got)} {time.time()-start:.0f}s", flush=True)
# time limits for our pids
limits = {}
if plist:
    for row in csv.DictReader(io.StringIO(plist.decode("utf-8", errors="replace"))):
        if row.get("id") in pids: limits[row["id"]] = row
rep = {"problems": len(pids), "with_input": sum(1 for p in got if "input.txt" in got[p]),
       "with_output": sum(1 for p in got if "output.txt" in got[p]),
       "missing_input": sorted(pids - {p for p in got if "input.txt" in got[p]}),
       "problem_list_rows": len(limits), "members_scanned": scanned, "elapsed_s": round(time.time()-start, 1)}
(OUT / "seeds_index.json").write_text(json.dumps(got, indent=1, sort_keys=True))
(OUT / "problem_limits.json").write_text(json.dumps(limits, indent=1, sort_keys=True))
(OUT / "seeds_report.json").write_text(json.dumps(rep, indent=2)); print(json.dumps(rep, indent=2), flush=True)
