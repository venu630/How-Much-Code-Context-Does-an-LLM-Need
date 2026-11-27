#!/usr/bin/env python3
"""
benchmark_1212 step 4b: ask Claude Opus to write one Hypothesis input strategy per problem, validate it against the
original program (clean-run rate), repair once on failure.
Outputs: strategies/<pid>/{strategy.py, record.json, validation.json, raw_response_<k>.txt}
Usage: python write_strategies_opus.py --env-file <claude.env> [--limit N] [--pids ...] [--workers 8] [--dry-run]
"""
from __future__ import annotations
import argparse, concurrent.futures as cf, datetime as dt, hashlib, json, os, re, subprocess, sys, threading, time
from pathlib import Path

ROOT = Path("<SERVER_ROOT>/benchmark_1212_v1")
TASKS, SEEDS, OUT = ROOT / "tasks", ROOT / "seeds" / "codenet_io", ROOT / "strategies"
VALIDATOR = ROOT / "scripts" / "validate_strategy.py"
MODEL, EFFORT, MAX_TOKENS = "claude-opus-5-5", "high", 16000
N_DRAW, SEED, CLEAN_MIN, MAX_REPAIRS = 60, 42, 0.8, 1

SYSTEM = """You write test-input generators for competitive-programming problems, using the Python Hypothesis library.

You will receive a problem statement, the reference Python program that solves it (it reads stdin and prints stdout), and
possibly one sample input. Write a Python module that generates VALID inputs for this problem.

The module must define exactly:
1. EXAMPLES: a list of 5 to 10 strings. Each is one complete, valid stdin text (ending with a newline) chosen by hand to
   cover edge cases: minimum sizes, maximum or large sizes within the limits below, boundary values, repeated values,
   special structures mentioned in the statement, and the sample input if one was given.
2. inputs(): a function returning a Hypothesis strategy (hypothesis.strategies) that generates one complete stdin text
   (a str ending with a newline) per draw. Use st.composite for multi-line formats. Every generated input must satisfy
   the statement's constraints and the exact format the reference program parses (line structure, separators,
   terminators such as a final 0 line, number of datasets, etc.).

The reference program contains a region of interest (given as a line range and quoted). Many of the generated
inputs, and several EXAMPLES, must make the program execute that region: study which input values make the program
reach those lines (branch conditions, loop entry, function calls) and bias the generator towards them while still
producing a variety of other valid inputs. If, after careful reading, the region can never be executed by any valid
input (for example it belongs to a helper that is never called), add the single comment line `# MASK_UNREACHABLE` at
the top of the module and still write a correct generator for the problem.

Rules:
- Keep inputs moderate so the program runs fast: at most about 200 elements per sequence and at most about 20,000
  characters in total, even if the statement allows more; but include small and boundary cases often.
- Values must respect all constraints (ranges, distinctness, ordering, graph validity, string alphabets).
- Use only: hypothesis.strategies as st, math, string, itertools. No random, no file or network access, no printing.
- Deterministic module import: no top-level computation other than definitions.
- Output only one Python code block (```python ... ```), nothing else."""

def load_env(path: Path):
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line: continue
        if line.startswith("export "): line = line[7:].strip()
        k, v = line.split("=", 1); os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))

def extract_code(text: str) -> str:
    m = re.findall(r"```(?:python)?\n(.*?)```", text, flags=re.S)
    if m: return max(m, key=len).rstrip() + "\n"
    return text.strip() + "\n"

def user_prompt(meta, statement, original, sample):
    lines = original.splitlines()
    region = "\n".join(f"{i}: {lines[i-1]}" for i in range(meta["start_line"], meta["end_line"] + 1) if 0 < i <= len(lines))
    parts = ["Write the Hypothesis input-generator module for this problem.", "", "<problem_statement>", statement.strip(), "</problem_statement>", "",
             "<reference_program>", original.rstrip(), "</reference_program>", "",
             f"<region_of_interest lines=\"{meta['start_line']}-{meta['end_line']}\">", region, "</region_of_interest>"]
    if sample is not None:
        parts += ["", "<sample_input>", sample.rstrip("\n"), "</sample_input>"]
    parts += ["", f"Problem id: {meta['problem_id']}. The reference program is the ground truth; your inputs must run on it without errors."]
    return "\n".join(parts)

def call_opus(client, messages):
    with client.beta.messages.stream(model=MODEL, max_tokens=MAX_TOKENS, system=SYSTEM, output_config={"effort": EFFORT},
                                     betas=["server-side-fallback-2026-07-01"], fallbacks="default", messages=messages) as stream:
        msg = stream.get_final_message()
    text = "".join(b.text for b in msg.content if b.type == "text")
    return text, {"model_served": msg.model, "stop_reason": msg.stop_reason, "usage": msg.usage.model_dump()}

def validate(spath, original, start, end, out_json):
    p = subprocess.run([sys.executable, str(VALIDATOR), str(spath), str(original), str(start), str(end), str(N_DRAW), str(SEED), str(out_json)],
                       capture_output=True, text=True, timeout=1800)
    if out_json.exists():
        return json.loads(out_json.read_text())
    return {"import_ok": False, "error": "validator crashed: " + p.stderr[-800:]}

def repair_prompt(val):
    lines = ["Your module failed validation against the reference program. Fix it and return the complete corrected module."]
    if not val.get("import_ok"):
        lines += ["", "Import/draw error:", val.get("error", "")]
    else:
        lines += ["", f"Only {val['clean']} of {val['n_inputs']} generated inputs ran cleanly on the reference program "
                  f"(required: {int(CLEAN_MIN*100)}%). Timeouts: {val['timeouts']}.", "", "Failing inputs (head) and errors:"]
        for f in val.get("failing_examples", []):
            lines += ["---", f"status: {f['status']}", "input:", f["input_head"], "stderr:", f["stderr_tail"]]
    if val.get("import_ok") and val.get("mask_hit", 0) == 0 and not val.get("declared_unreachable"):
        lines += ["", f"None of the {val['clean']} clean inputs executed the region of interest (lines given in the first message). "
                  "If it is reachable, change EXAMPLES and the strategy so that many inputs reach it. If it can never execute, add the "
                  "comment line `# MASK_UNREACHABLE` at the top of the module."]
    lines += ["", "Check the exact line structure and terminators the reference program expects, the value ranges, and that every "
              "draw is a str ending with a newline. Output only one Python code block."]
    return "\n".join(lines)

def work(meta, client, lock, stats):
    pid = meta["problem_id"]; tid = meta["task_id"]; d = OUT / pid; d.mkdir(parents=True, exist_ok=True)
    rec_path = d / "record.json"
    if rec_path.exists() and json.loads(rec_path.read_text()).get("final_status") in ("accepted", "rejected"):
        return "skip"
    tdir = TASKS / tid
    statement = (tdir / "statement.txt").read_text(encoding="utf-8"); original = tdir / "original.py"
    sample_p = SEEDS / pid / "input.txt"
    sample = sample_p.read_text(encoding="utf-8", errors="replace") if sample_p.exists() and sample_p.stat().st_size <= 4000 else None
    messages = [{"role": "user", "content": user_prompt(meta, statement, original.read_text(encoding="utf-8"), sample)}]
    rounds = []; t0 = time.time()
    for k in range(MAX_REPAIRS + 1):
        text, info = call_opus(client, messages)
        (d / f"raw_response_{k}.txt").write_text(text, encoding="utf-8")
        code = extract_code(text); spath = d / (f"strategy.py" if True else "")
        spath.write_text(code, encoding="utf-8")
        val = validate(spath, original, meta["start_line"], meta["end_line"], d / f"validation_{k}.json")
        declared_unreachable = "# MASK_UNREACHABLE" in code
        val["declared_unreachable"] = declared_unreachable
        ok = bool(val.get("import_ok")) and val.get("clean_rate", 0) >= CLEAN_MIN and (val.get("mask_hit", 0) >= 1 or declared_unreachable)
        rounds.append({"round": k, **info, "clean_rate": val.get("clean_rate"), "mask_hit_rate_of_clean": val.get("mask_hit_rate_of_clean"),
                       "distinct_rate": val.get("distinct_rate"), "timeouts": val.get("timeouts"), "import_ok": val.get("import_ok"),
                       "error": val.get("error"), "code_sha256": hashlib.sha256(code.encode()).hexdigest()})
        if ok: break
        if k < MAX_REPAIRS:
            messages += [{"role": "assistant", "content": text}, {"role": "user", "content": repair_prompt(val)}]
    final = "accepted" if ok else "rejected"
    (d / "validation.json").write_text(json.dumps(val, indent=1))
    rec = {"problem_id": pid, "task_id": tid, "mask_reachable": (val.get("mask_hit", 0) or 0) >= 1,
           "declared_unreachable": bool(val.get("declared_unreachable")), "model": MODEL, "effort": EFFORT, "n_draw": N_DRAW, "seed": SEED, "clean_min": CLEAN_MIN,
           "sample_input_given": sample is not None, "rounds": rounds, "final_status": final, "seconds": round(time.time()-t0, 1),
           "timestamp_utc": dt.datetime.now(dt.timezone.utc).isoformat()}
    rec_path.write_text(json.dumps(rec, indent=1))
    with lock:
        stats[final] = stats.get(final, 0) + 1
        for r in rounds:
            stats["in"] = stats.get("in", 0) + r["usage"].get("input_tokens", 0); stats["out"] = stats.get("out", 0) + r["usage"].get("output_tokens", 0)
        n = stats["accepted"] if "accepted" in stats else 0
        print(f"[{final}] {pid} rounds={len(rounds)} clean={val.get('clean_rate')} mask_hit={val.get('mask_hit_rate_of_clean')} "
              f"{round(time.time()-t0)}s | acc={stats.get('accepted',0)} rej={stats.get('rejected',0)} tokens in/out={stats.get('in',0)}/{stats.get('out',0)}", flush=True)
    return final

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--env-file", required=True); ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--pids", default=""); ap.add_argument("--workers", type=int, default=8); ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--revalidate-only", action="store_true", help="re-run validation on existing strategy.py files, no API calls")
    a = ap.parse_args(); load_env(Path(a.env_file))
    metas = [json.loads(l) for l in (ROOT / "manifest.jsonl").open(encoding="utf-8")]
    if a.pids: want = set(a.pids.split(",")); metas = [m for m in metas if m["problem_id"] in want]
    if a.limit: metas = metas[: a.limit]
    todo = [m for m in metas if not ((OUT / m["problem_id"] / "record.json").exists() and
            json.loads((OUT / m["problem_id"] / "record.json").read_text()).get("final_status") in ("accepted", "rejected"))]
    print(f"[info] selected {len(metas)}, to run {len(todo)}, workers {a.workers}", flush=True)
    if a.dry_run: return
    if a.revalidate_only:
        for m in metas:
            d = OUT / m["problem_id"]; sp = d / "strategy.py"
            if not sp.exists(): continue
            val = validate(sp, TASKS / m["task_id"] / "original.py", m["start_line"], m["end_line"], d / "validation_re.json")
            code = sp.read_text(); val["declared_unreachable"] = "# MASK_UNREACHABLE" in code
            ok = bool(val.get("import_ok")) and val.get("clean_rate", 0) >= CLEAN_MIN and (val.get("mask_hit", 0) >= 1 or val["declared_unreachable"])
            (d / "validation.json").write_text(json.dumps(val, indent=1))
            rec = json.loads((d / "record.json").read_text()) if (d / "record.json").exists() else {"problem_id": m["problem_id"], "rounds": []}
            rec["final_status"] = "accepted" if ok else "rejected"; rec["revalidated"] = True
            rec["mask_reachable"] = (val.get("mask_hit", 0) or 0) >= 1; rec["declared_unreachable"] = val["declared_unreachable"]
            (d / "record.json").write_text(json.dumps(rec, indent=1))
            print(f"[{rec['final_status']}] {m['problem_id']} clean={val.get('clean_rate')} mask_hit={val.get('mask_hit_rate_of_clean')} distinct={val.get('distinct_rate')}", flush=True)
        return
    import anthropic
    client = anthropic.Anthropic(max_retries=4); lock = threading.Lock(); stats = {}
    with cf.ThreadPoolExecutor(max_workers=a.workers) as ex:
        futs = [ex.submit(work, m, client, lock, stats) for m in todo]
        for f in cf.as_completed(futs):
            try: f.result()
            except Exception as e: print(f"[error] {type(e).__name__}: {str(e)[:300]}", flush=True)
    recs = [json.loads((OUT / m["problem_id"] / "record.json").read_text()) for m in metas if (OUT / m["problem_id"] / "record.json").exists()]
    rep = {"model": MODEL, "effort": EFFORT, "problems": len(metas), "accepted": sum(r["final_status"] == "accepted" for r in recs),
           "rejected": sum(r["final_status"] == "rejected" for r in recs), "repaired": sum(len(r["rounds"]) > 1 for r in recs),
           "mask_unreachable": sum(not r.get("mask_reachable", True) for r in recs),
           "tokens_in": sum(x["usage"].get("input_tokens", 0) for r in recs for x in r["rounds"]),
           "tokens_out": sum(x["usage"].get("output_tokens", 0) for r in recs for x in r["rounds"])}
    rep["est_cost_usd"] = round(rep["tokens_in"] * 4 / 1e6 + rep["tokens_out"] * 20 / 1e6, 2)
    (OUT / "strategies_report.json").write_text(json.dumps(rep, indent=2)); print(json.dumps(rep, indent=2), flush=True)

if __name__ == "__main__":
    main()
