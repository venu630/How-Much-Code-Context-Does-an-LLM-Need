#!/usr/bin/env python3
"""
benchmark_1212 step 5: model-facing prompts in the frozen v3 format
(50b_prepare_prompts_final454_v2_codenet.py build_prompt with --n-examples 0; template copied verbatim).
Writes tasks/<tid>/prompt.txt, prompts_manifest.jsonl, refreshes SHA256SUMS.
"""
import hashlib, json
from pathlib import Path
ROOT = Path("<SERVER_ROOT>/benchmark_1212_v1")
EN = {json.loads(l)["problem_id"]: json.loads(l) for l in (ROOT / "statements" / "codenet_statements_1212_en.jsonl").open(encoding="utf-8")}

def build_prompt(statement_row, shown, masked_code):
    title_block = ""
    if statement_row["title_source"] != "problem_id_fallback":
        title_block = f"Problem title:\n{statement_row['title']}\n\n"
    examples_block = ""
    statement = statement_row["statement_text"].strip()
    if title_block:
        first, _, rest = statement.partition("\n")
        if first.strip() == statement_row["title"].strip():
            statement = rest.strip()
    return (
        "Complete the missing code in the Python program.\n\n"
        f"{title_block}"
        "Problem statement:\n"
        f"{statement}\n\n"
        f"{examples_block}"
        "The Python program contains exactly one [MASK] placeholder.\n"
        "Return only the Python code that should replace the placeholder.\n"
        "Do not return Markdown fences, explanations, or the complete program.\n"
        "Preserve the indentation required by the surrounding Python code.\n\n"
        "Python program:\n"
        "```python\n"
        f"{masked_code.rstrip()}\n"
        "```\n"
    )

rows = [json.loads(l) for l in (ROOT / "manifest.jsonl").open(encoding="utf-8")]
out = (ROOT / "prompts_manifest.jsonl").open("w", encoding="utf-8"); n_title = 0
for r in rows:
    d = ROOT / "tasks" / r["task_id"]; masked = (d / "masked.py").read_text(encoding="utf-8")
    assert masked.count("[MASK]") == 1
    srow = EN[r["problem_id"]]; p = build_prompt(srow, [], masked)
    (d / "prompt.txt").write_text(p, encoding="utf-8"); n_title += srow["title_source"] != "problem_id_fallback"
    out.write(json.dumps({"task_id": r["task_id"], "problem_id": r["problem_id"], "node_type": r["node_type"],
                          "mask_position_bin": r["mask_position_bin"], "start_line": r["start_line"], "end_line": r["end_line"],
                          "prompt_path": str(d / "prompt.txt"), "prompt_sha256": hashlib.sha256(p.encode()).hexdigest(),
                          "masked_path": str(d / "masked.py"), "original_path": str(d / "original.py"),
                          "prompt_chars": len(p), "title_in_prompt": srow["title_source"] != "problem_id_fallback"}, ensure_ascii=False) + "\n")
out.close()
sums = []
for p in sorted((ROOT / "tasks").rglob("*")):
    if p.is_file(): sums.append((hashlib.sha256(p.read_bytes()).hexdigest(), p.relative_to(ROOT).as_posix()))
(ROOT / "SHA256SUMS").write_text("".join(f"{h}  {p}\n" for h, p in sums))
print({"prompts": len(rows), "with_title": n_title, "files_in_sha256sums": len(sums)})
