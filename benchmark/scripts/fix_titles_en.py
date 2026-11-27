#!/usr/bin/env python3
"""
benchmark_1212 step 2b: for translated statements, use the English title (first line of the translation), as stage 49b did
for the 454 set (title_en when title_source != problem_id_fallback). Keeps the Japanese title under title_original_ja.
Rewrites statements/codenet_statements_1212_en.jsonl in place (backup .bak_titles).
"""
import json, shutil
from pathlib import Path
ROOT = Path("<SERVER_ROOT>/benchmark_1212_v1")
EN = ROOT / "statements" / "codenet_statements_1212_en.jsonl"
shutil.copy(EN, EN.with_suffix(".jsonl.bak_titles"))
rows = [json.loads(l) for l in EN.open(encoding="utf-8")]; changed = 0
for r in rows:
    if r.get("statement_source", "").startswith("translated") and r["title_source"] != "problem_id_fallback":
        orig = r["statement_text_original"]; tr = r["statement_text"]
        if orig.split("\n", 1)[0].strip() == r["title"].strip():
            r["title_original_ja"] = r["title"]; r["title"] = tr.split("\n", 1)[0].strip(); changed += 1
with EN.open("w", encoding="utf-8") as f:
    for r in rows: f.write(json.dumps(r, ensure_ascii=False) + "\n")
print({"rows": len(rows), "titles_translated": changed})
