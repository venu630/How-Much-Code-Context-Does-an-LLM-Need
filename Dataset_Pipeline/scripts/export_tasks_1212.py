#!/usr/bin/env python3
"""
benchmark_1212 step 3: export the 1,212 Stage-3 programs as per-task folders with English CodeNet statements.
Inputs : dataset/intermediate_manifests/stage03_primary_sources.jsonl (read-only)
         benchmark_1212_v1/statements/codenet_statements_1212_en.jsonl (step 2)
Output : benchmark_1212_v1/tasks/task_<idx>_<pid>/{original.py, masked.py, ground_truth.py, statement.txt, metadata.json}
         benchmark_1212_v1/manifest.jsonl, SHA256SUMS, README.txt
"""
import hashlib, json, shutil
from pathlib import Path
BASE = Path("<SERVER_ROOT>")
MAN = BASE / "dataset" / "intermediate_manifests" / "stage03_primary_sources.jsonl"
ROOT = BASE / "benchmark_1212_v1"; EN = ROOT / "statements" / "codenet_statements_1212_en.jsonl"
TASKS = ROOT / "tasks"
rows = [json.loads(l) for l in MAN.open(encoding="utf-8")]
en = {json.loads(l)["problem_id"]: json.loads(l) for l in EN.open(encoding="utf-8")}
assert len(rows) == 1212 and len(en) == 1212 and {r["problem_id"] for r in rows} == set(en)
sha = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()
JA = __import__("re").compile(r"[぀-ヿ一-龯]")
bad = [r["problem_id"] for r in rows if sha(r["original_py"]) != r["original_sha256"] or sha(r["ground_truth_py"]) != r["ground_truth_sha256"]]
assert not bad, bad
if TASKS.exists(): shutil.rmtree(TASKS)
TASKS.mkdir(parents=True)
sums = []; man = (ROOT / "manifest.jsonl").open("w", encoding="utf-8")
def w(p, s):
    p.write_text(s, encoding="utf-8"); sums.append((hashlib.sha256(p.read_bytes()).hexdigest(), p.relative_to(ROOT).as_posix()))
srcs = {}
for i, r in enumerate(sorted(rows, key=lambda r: r["problem_id"])):
    pid = r["problem_id"]; e = en[pid]; tid = f"task_{i:06d}_{pid}"; d = TASKS / tid; d.mkdir()
    w(d / "original.py", r["original_py"]); w(d / "masked.py", r["masked_py"]); w(d / "ground_truth.py", r["ground_truth_py"])
    w(d / "statement.txt", e["statement_text"])
    meta = {k: v for k, v in r.items() if k not in ("original_py", "masked_py", "ground_truth_py")}
    meta.update({"task_id": tid, "title": e["title"], "title_source": e["title_source"],
                 "statement_chars": e["statement_chars"], "statement_source": e["statement_source"],
                 "statement_language_original": e["language_hint"], "statement_ja_chars_final": len(JA.findall(e["statement_text"])),
                 "codenet_html_sha256": e["html_sha256"]})
    srcs[e["statement_source"].split(":")[0]] = srcs.get(e["statement_source"].split(":")[0], 0) + 1
    w(d / "metadata.json", json.dumps(meta, indent=2, ensure_ascii=False)); man.write(json.dumps(meta, ensure_ascii=False) + "\n")
man.close()
(ROOT / "SHA256SUMS").write_text("".join(f"{h}  {p}\n" for h, p in sums))
(ROOT / "README.txt").write_text(f"""benchmark_1212_v1: the 1,212 one-source-per-problem programs (Stage 3 of the benchmark construction)
with official Project CodeNet problem statements, all in English.
Sources: dataset/intermediate_manifests/stage03_primary_sources.jsonl (programs, masks) and
statements/codenet_statements_1212_en.jsonl (CodeNet problem_descriptions/<pid>.html -> text, untruncated, with title;
Japanese statements translated to English by Claude ({srcs}); see statements/translation_report.json).
Per task: original.py, masked.py (one [MASK] block), ground_truth.py (the masked lines), statement.txt, metadata.json.
No tests are included. Task ids are sorted by CodeNet problem_id.
""")
print({"tasks": len(rows), "files": len(sums), "statement_sources": srcs,
       "residual_ja_tasks": sum(1 for p in TASKS.iterdir() if JA.search((p / "statement.txt").read_text(encoding="utf-8")))})
