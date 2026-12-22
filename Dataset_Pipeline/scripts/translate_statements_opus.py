#!/usr/bin/env python3
"""
benchmark_1212 step 2: translate the Japanese CodeNet statements to English with Claude Opus.

Input : statements/codenet_statements_1212.jsonl  (step 1; rows with ja_chars > 0 are translated)
Output: statements/translations_opus/<problem_id>.json   one record per translated problem (resumable)
        statements/codenet_statements_1212_en.jsonl       English statement for all 1,212 problems
        statements/translation_report.json
Usage : python translate_statements_opus.py --env-file <claude.env> [--limit N] [--pids p00001,...] [--dry-run]
"""
from __future__ import annotations
import argparse, datetime as dt, hashlib, json, os, re, sys, time
from pathlib import Path

ROOT = Path("<SERVER_ROOT>/benchmark_1212_v1")
IN = ROOT / "statements" / "codenet_statements_1212.jsonl"
TR_DIR = ROOT / "statements" / "translations_opus"
OUT_EN = ROOT / "statements" / "codenet_statements_1212_en.jsonl"
REPORT = ROOT / "statements" / "translation_report.json"

MODEL = "claude-opus-5-5"
EFFORT = "high"
MAX_TOKENS = 32000
JA_RE = re.compile(r"[぀-ヿ一-龯]")

SYSTEM = """You translate competitive-programming problem statements from Japanese into English.

Rules:
- Translate faithfully and completely. Do not summarize, shorten, reorder, or add explanations, hints, or solution ideas.
- Keep the document structure: the same paragraphs and section headings (translate heading words such as 入力 -> Input, 出力 -> Output, 入力例 -> Sample Input, 出力例 -> Sample Output, 制約 -> Constraints).
- Copy every number, formula, variable name, identifier, symbol, inequality, and all sample input / sample output blocks exactly as they appear. Convert full-width digits and ASCII-range punctuation to their ASCII equivalents; leave everything else as is.
- Text that is already English stays unchanged.
- Output only the translated statement as plain text. No preamble, no notes, no markdown fences."""

def load_env(path: Path) -> None:
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line: continue
        if line.startswith("export "): line = line[len("export "):].strip()
        k, v = line.split("=", 1); os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))

def translate_one(client, row: dict) -> dict:
    import anthropic
    user = ("Translate the following problem statement into English.\n\n"
            "<statement>\n" + row["statement_text"] + "\n</statement>")
    req = {"model": MODEL, "max_tokens": MAX_TOKENS, "system": SYSTEM,
           "output_config": {"effort": EFFORT},
           "betas": ["server-side-fallback-2026-07-01"], "fallbacks": "default",
           "messages": [{"role": "user", "content": user}]}
    t0 = time.time()
    with client.beta.messages.stream(**req) as stream:
        msg = stream.get_final_message()
    text = "".join(b.text for b in msg.content if b.type == "text").strip()
    rec = {
        "problem_id": row["problem_id"], "source_id": row["source_id"],
        "input_sha256": hashlib.sha256(row["statement_text"].encode()).hexdigest(),
        "model_requested": MODEL, "model_served": msg.model, "effort": EFFORT, "max_tokens": MAX_TOKENS,
        "system_sha256": hashlib.sha256(SYSTEM.encode()).hexdigest(),
        "stop_reason": msg.stop_reason,
        "stop_details": (msg.stop_details.model_dump() if getattr(msg, "stop_details", None) else None),
        "usage": msg.usage.model_dump(),
        "fallback_ran": any(getattr(e, "type", None) == "fallback_message" for e in (msg.usage.iterations or [])) if hasattr(msg.usage, "iterations") else False,
        "seconds": round(time.time() - t0, 2),
        "timestamp_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "translation_text": text, "translation_chars": len(text),
        "residual_ja_chars": len(JA_RE.findall(text)),
        "input_chars": row["statement_chars"], "input_ja_chars": row["ja_chars"],
    }
    return rec

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--env-file", required=True); ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--pids", default=""); ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--min-ja-ratio", type=float, default=0.05)
    a = ap.parse_args()
    load_env(Path(a.env_file))
    rows = [json.loads(l) for l in IN.open(encoding="utf-8")]
    assert len(rows) == 1212, len(rows)
    todo = [r for r in rows if r["ja_ratio"] > a.min_ja_ratio]
    kept_minor = [r["problem_id"] for r in rows if 0 < r["ja_ratio"] <= a.min_ja_ratio]
    if a.pids: want = set(a.pids.split(",")); todo = [r for r in todo if r["problem_id"] in want]
    if a.limit: todo = todo[: a.limit]
    TR_DIR.mkdir(parents=True, exist_ok=True)
    pending = [r for r in todo if not (TR_DIR / f"{r['problem_id']}.json").exists()]
    print(f"[info] rows {len(rows)}, with Japanese {sum(1 for r in rows if r['ja_chars']>0)}, kept minor {len(kept_minor)}, "
          f"selected {len(todo)}, already done {len(todo)-len(pending)}, to run {len(pending)}", flush=True)
    if a.dry_run:
        print("[dry-run] no API calls"); return
    import anthropic
    client = anthropic.Anthropic()
    for i, r in enumerate(pending, 1):
        pid = r["problem_id"]
        for attempt in range(1, 4):
            try:
                rec = translate_one(client, r); break
            except anthropic.RateLimitError as e:
                wait = int(e.response.headers.get("retry-after", "60")); print(f"[rate-limit] {pid} wait {wait}s", flush=True); time.sleep(wait)
            except anthropic.APIStatusError as e:
                if e.status_code >= 500 and attempt < 3: print(f"[server-error] {pid} {e.status_code} retry", flush=True); time.sleep(30)
                else: raise
            except anthropic.APIConnectionError:
                if attempt < 3: print(f"[conn-error] {pid} retry", flush=True); time.sleep(30)
                else: raise
        (TR_DIR / f"{pid}.json").write_text(json.dumps(rec, indent=2, ensure_ascii=False), encoding="utf-8")
        u = rec["usage"]
        print(f"[done] {i}/{len(pending)} {pid} stop={rec['stop_reason']} in={u.get('input_tokens')} out={u.get('output_tokens')} "
              f"chars {rec['input_chars']}->{rec['translation_chars']} residual_ja={rec['residual_ja_chars']} {rec['seconds']}s", flush=True)
    # assemble the all-English file
    recs = {}
    for r in rows:
        if r["ja_ratio"] > a.min_ja_ratio:
            p = TR_DIR / f"{r['problem_id']}.json"
            if p.exists(): recs[r["problem_id"]] = json.loads(p.read_text(encoding="utf-8"))
    n_out, missing = 0, []
    with OUT_EN.open("w", encoding="utf-8") as f:
        for r in sorted(rows, key=lambda r: r["problem_id"]):
            o = dict(r)
            if r["ja_ratio"] > a.min_ja_ratio:
                rec = recs.get(r["problem_id"])
                if rec is None: missing.append(r["problem_id"]); continue
                o["statement_text_original"] = r["statement_text"]
                o["statement_text"] = rec["translation_text"]; o["statement_chars"] = rec["translation_chars"]
                o["statement_source"] = f"translated:{rec['model_served']}"
                o["translation_stop_reason"] = rec["stop_reason"]; o["residual_ja_chars"] = rec["residual_ja_chars"]
            elif r["ja_chars"] > 0:
                o["statement_source"] = "codenet_original_en_minor_ja_kept"
            else:
                o["statement_source"] = "codenet_original_en"
            o["language_final"] = "en"
            f.write(json.dumps(o, ensure_ascii=False) + "\n"); n_out += 1
    tot_in = sum(r["usage"].get("input_tokens", 0) for r in recs.values())
    tot_out = sum(r["usage"].get("output_tokens", 0) for r in recs.values())
    rep = {"model": MODEL, "effort": EFFORT, "min_ja_ratio": a.min_ja_ratio, "kept_minor_ja": kept_minor, "translated": len(recs), "english_rows_written": n_out,
           "missing_translations": missing,
           "non_end_turn": [p for p, r in recs.items() if r["stop_reason"] != "end_turn"],
           "residual_ja": {p: r["residual_ja_chars"] for p, r in recs.items() if r["residual_ja_chars"]},
           "fallback_ran": [p for p, r in recs.items() if r.get("fallback_ran")],
           "tokens": {"input": tot_in, "output": tot_out},
           "est_cost_usd": round(tot_in * 4 / 1e6 + tot_out * 20 / 1e6, 3),
           "output": str(OUT_EN), "output_sha256": hashlib.sha256(OUT_EN.read_bytes()).hexdigest() if OUT_EN.exists() else None}
    REPORT.write_text(json.dumps(rep, indent=2, ensure_ascii=False)); print(json.dumps(rep, indent=2, ensure_ascii=False), flush=True)

if __name__ == "__main__":
    main()
