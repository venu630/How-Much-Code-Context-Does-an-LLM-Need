#!/usr/bin/env python3
"""
Stage 9 (v2): generate and validate candidate stdin test inputs.

The model produces STDIN STRINGS ONLY. Expected outputs always come from
executing original.py in the Stage 8 sandbox. LLM output never becomes ground
truth.

v2 changes, driven by the 25-task pilot (64% yield, 275s):

  1. PRE-FLIGHT RUNNABILITY SCREEN. The pilot burned all 5 generation rounds on
     programs that cannot run for ANY input - e.g. `import lib` (a personal
     library), `from fractions import gcd` (removed in Python 3.9+). Each task is
     now probed with a few trivial stdins first. If every probe fails with the
     same import-time exception, the task is dropped as structurally unrunnable
     before a single token is generated. A probe that happens to succeed is kept
     as a free candidate.

  2. ERROR FEEDBACK ON RETRY. Failed candidates are fed back to the model as
     (stdin, error) pairs. The pilot's dominant failure was ValueError "not
     enough values to unpack" - the model guessing the input shape. Showing it
     the real error lets it correct. This also breaks the duplicate loop: greedy
     decoding returned 31-36 duplicate candidates per failing task because the
     prompt barely changed between rounds.

  3. REAL PROBLEM DESCRIPTIONS. The CodeNet problem statement for the task's
     problem_id is included, giving the true input format. Leakage-safe: it
     describes the problem, not the masked code, and is never shown to a
     benchmarked completion model.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from execution_sandbox import run_program, sweep_stale_workdirs  # noqa: E402
from llm_client import chat_with_retry, MODEL, SEED, DETERMINISTIC_OPTIONS  # noqa: E402
from pipeline_io import VerifiedJsonlWriter, write_text_verified  # noqa: E402

DS = Path("/ourdisk/hpc/synergy/research6302/dont_archive/dataset")
MAN = DS / "intermediate_manifests"
REPORTS = DS / "reports"

TESTS_PER_TASK = 5
STABILITY_RUNS = 3
MAX_ROUNDS = 5
ASK_PER_ROUND = 8
EXEC_TIMEOUT = 10
EXEC_WORKERS = 12
DESC_CHARS = 2500
MAX_STDIN_CHARS = 2000
MAX_STDIN_LINES = 60

PREFLIGHT_PROBES = ["", "1\n", "1 2\n", "3\n1 2 3\n", "5\n1 2 3 4 5\n", "2\n1 2\n3 4\n"]
IMPORT_TIME_ERRORS = {"ModuleNotFoundError", "ImportError", "SyntaxError",
                      "IndentationError", "TabError"}

SYSTEM = (
    'You generate test INPUTS for a Python program. '
    'You output ONLY a single JSON object of the form '
    '{"candidate_inputs": ["<stdin string>", "<stdin string>"]}. '
    'No prose. No explanation. No markdown fences. '
    'Each element is the COMPLETE stdin text for one run of the program, '
    'with newlines written as \\n. Never output expected results. '
    'CRITICAL: keep every input SMALL - at most 40 lines and at most 500 '
    'characters. Never emit a maximum-size stress input; a huge input will '
    'overflow the reply and be discarded.'
)


def last_error(stderr: str) -> str:
    lines = [l for l in stderr.strip().splitlines() if l.strip()]
    return lines[-1][:160] if lines else ""


def error_class(stderr: str) -> str:
    e = last_error(stderr)
    m = re.match(r"([A-Za-z_][A-Za-z0-9_]*)\s*:", e)
    return m.group(1) if m else (e.split(":")[0] if e else "")


def preflight(original: str) -> dict:
    """Is this program runnable at all? Returns verdict + any working stdin."""
    results = []
    for p in PREFLIGHT_PROBES:
        r = run_program(original, p, timeout_seconds=EXEC_TIMEOUT)
        results.append((p, r))
    successes = [p for p, r in results
                 if r["exit_code"] == 0 and not r["timed_out"] and r["stdout_bytes"] > 0]
    classes = {error_class(r["stderr"]) for _, r in results
               if r["exit_code"] != 0 and not r["timed_out"]}
    nonempty_classes = {c for c in classes if c}
    unrunnable = (
        not successes
        and len(nonempty_classes) == 1
        and next(iter(nonempty_classes)) in IMPORT_TIME_ERRORS
    )
    return {
        "runnable_probe_inputs": successes,
        "error_classes": sorted(nonempty_classes),
        "structurally_unrunnable": bool(unrunnable),
        "unrunnable_reason": (next(iter(nonempty_classes)) if unrunnable else None),
        "sample_error": next((last_error(r["stderr"]) for _, r in results
                              if r["stderr"].strip()), ""),
    }


def build_prompt(original, lo, hi, node_type, n, avoid, failures, desc):
    lines = original.splitlines()
    numbered = "\n".join(
        f"{'>>' if lo <= i <= hi else '  '}{i:4d}| {ln}"
        for i, ln in enumerate(lines, 1))
    parts = []
    if desc:
        parts.append("PROBLEM STATEMENT (authoritative input format):\n"
                     f"{desc[:DESC_CHARS]}\n")
    parts.append(
        f"Below is a complete Python program. Lines marked with >> are a "
        f"{node_type} block spanning lines {lo}-{hi}.\n\n"
        f"```python\n{numbered}\n```\n")
    if failures:
        shown = "\n".join(f"  stdin={json.dumps(s)} -> ERROR: {e}"
                          for s, e in failures[-6:])
        parts.append("These inputs were TRIED AND FAILED. Read the errors and fix "
                     "the input format:\n" + shown + "\n")
    if avoid:
        parts.append("Already used, do not repeat:\n"
                     + json.dumps(avoid[:15]) + "\n")
    parts.append(
        f"Produce {n} DIFFERENT candidate stdin inputs.\n"
        f"1. Each must match the program's expected input format exactly so it "
        f"exits normally with output.\n"
        f"2. Prefer inputs that cause execution to REACH lines {lo}-{hi}.\n"
        f"3. Vary sizes, boundary values, and branch outcomes.\n"
        f"4. Keep each input SMALL: at most 40 lines and 500 characters. Do NOT\n"
        f"   generate maximum-constraint stress inputs.\n"
        f'Return ONLY: {{"candidate_inputs": [...]}}')
    return "\n".join(parts)


def parse_candidates(text: str):
    def norm(o):
        if isinstance(o, dict):
            v = o.get("candidate_inputs")
            if isinstance(v, list):
                return [x for x in v if isinstance(x, str)]
        if isinstance(o, list):
            return [x for x in o if isinstance(x, str)]
        return None
    try:
        r = norm(json.loads(text))
        if r is not None:
            return r
    except Exception:  # noqa: BLE001
        pass
    f = re.search(r"```(?:json)?\s*(.*?)```", text, re.S)
    if f:
        try:
            r = norm(json.loads(f.group(1).strip()))
            if r is not None:
                return r
        except Exception:  # noqa: BLE001
            pass
    for pat in (r"\{.*\}", r"\[.*\]"):
        m = re.search(pat, text, re.S)
        if m:
            try:
                r = norm(json.loads(m.group(0)))
                if r is not None:
                    return r
            except Exception:  # noqa: BLE001
                pass
    # Salvage a TRUNCATED reply. The model can exhaust num_predict mid-array
    # (done_reason="length"); every COMPLETE string literal before the cut is
    # still usable, so recover those rather than discarding the whole round.
    if "candidate_inputs" in text:
        tail = text.split("candidate_inputs", 1)[1]
        out = []
        for m in re.finditer(r'"((?:[^"\\]|\\.)*)"', tail):
            try:
                out.append(json.loads('"' + m.group(1) + '"'))
            except Exception:  # noqa: BLE001
                pass
        if out:
            return out
    return []


def validate_candidate(original: str, stdin_text: str) -> dict:
    runs = [run_program(original, stdin_text, timeout_seconds=EXEC_TIMEOUT)
            for _ in range(STABILITY_RUNS)]
    first = runs[0]
    all_zero = all(r["exit_code"] == 0 and not r["timed_out"] for r in runs)
    nonempty = len(first["stdout_raw"]) > 0
    identical = len({r["stdout_raw"] for r in runs}) == 1
    reason = None
    if any(r["timed_out"] for r in runs):
        reason = "timeout"
    elif not all_zero:
        reason = "nonzero_exit"
    elif not nonempty:
        reason = "empty_stdout"
    elif not identical:
        reason = "unstable_output"
    return {"stdin": stdin_text, "valid": bool(all_zero and nonempty and identical),
            "reason": reason, "error": last_error(first["stderr"]),
            "stdout": first["stdout"], "stdout_bytes": first["stdout_bytes"]}


def process_task(task: dict, desc: str) -> dict:
    original = task["original_py"]
    lo, hi = task["start_line"], task["end_line"]

    pf = preflight(original)
    base = {
        "source_id": task["source_id"], "problem_id": task["problem_id"],
        "node_type": task["node_type"], "start_line": lo, "end_line": hi,
        "mask_position_bin": task["mask_position_bin"],
        "preflight": pf, "has_problem_description": bool(desc),
    }
    if pf["structurally_unrunnable"]:
        return {**base, "attempts": 0, "candidates_generated": 0,
                "invalid_candidates": 0, "timeout_candidates": 0,
                "unstable_candidates": 0, "empty_stdout_candidates": 0,
                "nonzero_exit_candidates": 0, "duplicate_inputs": 0,
                "final_valid_inputs": 0, "has_five": False,
                "dropped_reason": f"structurally_unrunnable:{pf['unrunnable_reason']}",
                "generation_latency_seconds": 0.0, "rounds": [], "tests": []}

    valid, tried, rounds, failures = [], [], [], []
    seen = set()
    gen_latency = 0.0

    for p in pf["runnable_probe_inputs"]:
        if p in seen:
            continue
        seen.add(p)
        r = validate_candidate(original, p)
        tried.append(r)
        if r["valid"] and len(valid) < TESTS_PER_TASK:
            valid.append(r)

    for rnd in range(1, MAX_ROUNDS + 1):
        if len(valid) >= TESTS_PER_TASK:
            break
        prompt = build_prompt(original, lo, hi, task["node_type"],
                              ASK_PER_ROUND, list(seen), failures, desc)
        try:
            text, meta = chat_with_retry(
                [{"role": "system", "content": SYSTEM},
                 {"role": "user", "content": prompt}], num_predict=1536)
            gen_latency += meta["latency_seconds"]
        except Exception as exc:  # noqa: BLE001
            rounds.append({"round": rnd, "error": str(exc)[:200]})
            break

        cands = parse_candidates(text)
        fresh, dups, oversized = [], 0, 0
        for c in cands:
            if c in seen:
                dups += 1
                continue
            seen.add(c)
            if len(c) > MAX_STDIN_CHARS or c.count("\n") > MAX_STDIN_LINES:
                oversized += 1
                continue
            fresh.append(c)

        results = []
        if fresh:
            with ThreadPoolExecutor(max_workers=EXEC_WORKERS) as ex:
                results = list(ex.map(lambda c: validate_candidate(original, c), fresh))
        for r in results:
            tried.append(r)
            if r["valid"]:
                if len(valid) < TESTS_PER_TASK:
                    valid.append(r)
            elif r["error"]:
                failures.append((r["stdin"], r["error"]))

        rounds.append({"round": rnd, "requested": ASK_PER_ROUND,
                       "returned": len(cands), "duplicates": dups,
                       "oversized_discarded": oversized,
                       "new_validated": len(fresh),
                       "newly_valid": sum(1 for r in results if r["valid"]),
                       "gen_latency_seconds": meta["latency_seconds"]})
        # Abort only when the model genuinely repeated itself. A parse failure
        # (cands == []) must NOT end the task - the pilot lost whole tasks that
        # way when one truncated reply aborted all remaining rounds.
        if cands and not fresh and dups and not oversized:
            break

    return {**base,
            "attempts": len(rounds),
            "candidates_generated": len(tried),
            "invalid_candidates": sum(1 for t in tried if not t["valid"]),
            "timeout_candidates": sum(1 for t in tried if t["reason"] == "timeout"),
            "unstable_candidates": sum(1 for t in tried if t["reason"] == "unstable_output"),
            "empty_stdout_candidates": sum(1 for t in tried if t["reason"] == "empty_stdout"),
            "nonzero_exit_candidates": sum(1 for t in tried if t["reason"] == "nonzero_exit"),
            "duplicate_inputs": sum(r.get("duplicates", 0) for r in rounds),
            "final_valid_inputs": len(valid),
            "has_five": len(valid) >= TESTS_PER_TASK,
            "dropped_reason": None if len(valid) >= TESTS_PER_TASK else "insufficient_valid_tests",
            "generation_latency_seconds": round(gen_latency, 2),
            "rounds": rounds,
            "tests": [{"stdin": v["stdin"], "stdout_stage9": v["stdout"]} for v in valid]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--tag", default="full")
    args = ap.parse_args()

    tasks = [json.loads(l) for l in (MAN / "stage03_primary_sources.jsonl").open(encoding="utf-8")]
    tasks.sort(key=lambda r: r["problem_id"])
    if args.limit and args.limit < len(tasks):
        n = len(tasks)
        idx = sorted({round(i * (n - 1) / (args.limit - 1)) for i in range(args.limit)})
        tasks = [tasks[i] for i in idx]

    descs = {}
    dpath = DS / "data" / "problem_descriptions" / "stage09a_problem_descriptions.jsonl"
    if dpath.exists():
        for line in dpath.open(encoding="utf-8"):
            d = json.loads(line)
            descs[d["problem_id"]] = d["description_text"]
    print(f"[info] tasks={len(tasks):,} descriptions_loaded={len(descs):,} tag={args.tag}",
          flush=True)

    sweep_stale_workdirs(0)
    t0 = time.time()
    chat_with_retry([{"role": "system", "content": SYSTEM},
                     {"role": "user", "content": 'Return {"candidate_inputs": ["1"]}'}],
                    num_predict=64)
    print(f"[info] model warm-up {time.time()-t0:.1f}s", flush=True)

    out_path = MAN / f"stage09_test_candidates_{args.tag}.jsonl"
    start = time.time()
    ok = unrunnable = 0
    times = []
    with VerifiedJsonlWriter(out_path, f"stage09_{args.tag}") as out:
        for i, t in enumerate(tasks, 1):
            ts = time.time()
            r = process_task(t, descs.get(t["problem_id"], ""))
            el = time.time() - ts
            times.append(el)
            r["wall_seconds"] = round(el, 2)
            out.write(r)
            if r["has_five"]:
                ok += 1
            if r.get("dropped_reason", "") and str(r["dropped_reason"]).startswith("structurally"):
                unrunnable += 1
            if i % 10 == 0 or i <= 20:
                rate = (time.time() - start) / i
                eta = (len(tasks) - i) * rate / 60
                print(f"[{i}/{len(tasks)}] {r['problem_id']} valid={r['final_valid_inputs']}/5 "
                      f"rounds={r['attempts']} wall={el:.1f}s | ok={ok} "
                      f"unrunnable={unrunnable} | {(time.time()-start)/60:.1f}m "
                      f"ETA {eta:.0f}m", flush=True)
            if i % 200 == 0:
                sweep_stale_workdirs(120)
        checks = out.checks

    total = time.time() - start
    times.sort()
    rep = {
        "stage": 9, "version": 2, "tag": args.tag,
        "model": MODEL, "seed": SEED, "decoding_options": DETERMINISTIC_OPTIONS,
        "structured_output_enforced_by_server": False,
        "problem_descriptions_used": True,
        "tasks_processed": len(tasks),
        "tasks_with_5_valid_tests": ok,
        "tasks_structurally_unrunnable": unrunnable,
        "tasks_dropped_insufficient_tests": len(tasks) - ok - unrunnable,
        "yield_percent": round(100 * ok / len(tasks), 2) if tasks else 0,
        "total_wall_seconds": round(total, 1),
        "total_wall_minutes": round(total / 60, 2),
        "mean_seconds_per_task": round(total / len(tasks), 2) if tasks else 0,
        "median_seconds_per_task": round(times[len(times)//2], 2) if times else 0,
        "max_seconds_per_task": round(times[-1], 2) if times else 0,
        "tests_per_task": TESTS_PER_TASK,
        "stability_runs_per_candidate": STABILITY_RUNS,
        "max_generation_rounds": MAX_ROUNDS,
        "integrity_checks": checks, "output": str(out_path),
    }
    write_text_verified(REPORTS / f"stage09_report_{args.tag}.json",
                        json.dumps(rep, indent=2) + "\n")
    print("\n[done]")
    print(json.dumps({k: v for k, v in rep.items() if k != "integrity_checks"}, indent=2))


if __name__ == "__main__":
    main()
