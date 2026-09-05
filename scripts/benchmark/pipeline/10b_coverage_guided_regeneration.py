#!/usr/bin/env python3
"""
Stage 10b: coverage-guided test regeneration for zero-coverage tasks.

Stage 10 found 497 of 971 tasks where none of the 5 valid tests execute the
masked region. The cause is a missing feedback loop: Stage 9 asked the model to
PREFER inputs reaching the mask but never told it whether it had succeeded, and
coverage was only measured afterwards.

This stage closes the loop. Each candidate is traced immediately and the model is
told explicitly which inputs failed to reach the masked lines, together with the
masked region's actual branch condition. This is the same feedback principle that
lifted Stage 9 from 64% to 84% yield.

No hard requirement is weakened:
  - candidates are still validated by real execution (exit 0, non-empty stdout)
  - stability is still 3 identical byte-for-byte runs
  - expected outputs still come from executing original.py, never from the LLM
  - the >=1 mask-covering minimum is unchanged

The test-generation model is permitted to see original.py (and therefore the
masked code) because this material is NEVER shown to a benchmarked completion
model. Stage 13's description generator remains strictly limited to masked.py.
"""
from __future__ import annotations

import json
import sys
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from execution_sandbox import run_traced, sweep_stale_workdirs  # noqa: E402
from llm_client import chat_with_retry  # noqa: E402
from pipeline_io import VerifiedJsonlWriter, write_text_verified  # noqa: E402

DS = Path("/ourdisk/hpc/synergy/research6302/dont_archive/dataset")
MAN = DS / "intermediate_manifests"
REPORTS = DS / "reports"

TESTS_PER_TASK = 5
STABILITY_RUNS = 3
MAX_ROUNDS = 5
ASK_PER_ROUND = 8
TIMEOUT = 20
WORKERS = 8
MAX_STDIN_CHARS = 2000
MAX_STDIN_LINES = 60
DESC_CHARS = 1800

SYSTEM = (
    'You generate test INPUTS for a Python program. You output ONLY a single JSON '
    'object of the form {"candidate_inputs": ["<stdin>", "<stdin>"]}. No prose, no '
    'markdown fences. Each element is the COMPLETE stdin text for one run, with '
    'newlines written as \\n. Never output expected results. '
    'CRITICAL: keep every input SMALL - at most 40 lines and 500 characters.'
)


def build_prompt(original, lo, hi, node_type, mask_src, desc, failed, n):
    lines = original.splitlines()
    numbered = "\n".join(
        f"{'>>' if lo <= i <= hi else '  '}{i:4d}| {ln}"
        for i, ln in enumerate(lines, 1))
    p = []
    if desc:
        p.append(f"PROBLEM STATEMENT:\n{desc[:DESC_CHARS]}\n")
    p.append(f"```python\n{numbered}\n```\n")
    p.append(
        f"YOUR GOAL: produce stdin inputs that make execution actually ENTER the "
        f"{node_type} block on lines {lo}-{hi}. It is NOT enough for the program to "
        f"run; the marked lines must EXECUTE.\n")
    p.append(f"The marked region is:\n```python\n{mask_src.rstrip()}\n```\n")
    if failed:
        shown = "\n".join(f"  stdin={json.dumps(s)} -> {why}" for s, why in failed[-8:])
        p.append("Inputs already tried, and why each FAILED to reach the region:\n"
                 + shown + "\n"
                 "Reason about what value would make that condition true, or make "
                 "that loop run at least one iteration, and choose inputs "
                 "accordingly.\n")
    p.append(
        f"Produce {n} DIFFERENT candidate stdin inputs that satisfy the goal.\n"
        f"Each must be valid so the program exits normally with output.\n"
        f"Keep each input at most 40 lines and 500 characters.\n"
        f'Return ONLY: {{"candidate_inputs": [...]}}')
    return "\n".join(p)


def parse_candidates(text):
    import re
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


def probe(original, stdin_text, lo, hi):
    """One traced run: is it valid, and does it cover the mask?"""
    r = run_traced(original, stdin_text, timeout_seconds=TIMEOUT)
    lines = set(r["executed_lines"])
    body = sorted(x for x in lines if lo < x <= hi)
    ok = (r["trace_ok"] and r["program_error"] is None and len(r["stdout_raw"]) > 0)
    if not ok:
        why = ("timed out" if r["timed_out"] else
               f"crashed: {r['program_error']}" if r["program_error"] else
               "produced no output")
    elif not body:
        why = (f"ran fine but never entered lines {lo}-{hi} "
               f"({'condition was false' if lo in lines else 'region not reached at all'})")
    else:
        why = "covered"
    return {"stdin": stdin_text, "valid": ok, "covering": bool(body and ok),
            "body_lines": body, "header": lo in lines, "why": why,
            "stdout_raw": r["stdout_raw"], "executed_lines": sorted(lines)}


def confirm_stable(original, stdin_text):
    outs = []
    for _ in range(STABILITY_RUNS):
        r = run_traced(original, stdin_text, timeout_seconds=TIMEOUT)
        if r["program_error"] is not None or not r["stdout_raw"] or r["timed_out"]:
            return False
        outs.append(r["stdout_raw"])
    return len(set(outs)) == 1


def main():
    start = time.time()
    src = {json.loads(l)["source_id"]: json.loads(l)
           for l in (MAN / "stage03_primary_sources.jsonl").open(encoding="utf-8")}
    cov = [json.loads(l) for l in (MAN / "stage10_test_coverage.jsonl").open(encoding="utf-8")]
    targets = [c for c in cov if c["mask_covering_test_count"] == 0]

    descs = {}
    dp = DS / "data" / "problem_descriptions" / "stage09a_problem_descriptions.jsonl"
    for line in dp.open(encoding="utf-8"):
        d = json.loads(line)
        descs[d["problem_id"]] = d["description_text"]

    print(f"[info] zero-coverage tasks to rescue: {len(targets):,}", flush=True)
    sweep_stale_workdirs(0)
    chat_with_retry([{"role": "system", "content": SYSTEM},
                     {"role": "user", "content": 'Return {"candidate_inputs": ["1"]}'}],
                    num_predict=64)

    rescued = 0
    cov_gain = Counter()
    rounds_used = Counter()
    with VerifiedJsonlWriter(MAN / "stage10b_recovered.jsonl", "stage10b_recovered") as out:
        for i, c in enumerate(targets, 1):
            s = src[c["source_id"]]
            original = s["original_py"]
            lo, hi = c["start_line"], c["end_line"]
            mask_src = s["ground_truth_py"]
            desc = descs.get(c["problem_id"], "")

            existing = [{"stdin": t["stdin"]} for t in c["tests"]]
            failed = [(t["stdin"],
                       f"ran but never entered lines {lo}-{hi}") for t in c["tests"]]
            seen = {t["stdin"] for t in c["tests"]}
            covering = []
            extra_valid = []

            for rnd in range(1, MAX_ROUNDS + 1):
                if len(covering) >= TESTS_PER_TASK:
                    break
                prompt = build_prompt(original, lo, hi, c["node_type"], mask_src,
                                      desc, failed, ASK_PER_ROUND)
                try:
                    text, _ = chat_with_retry(
                        [{"role": "system", "content": SYSTEM},
                         {"role": "user", "content": prompt}], num_predict=1536)
                except Exception:  # noqa: BLE001
                    break
                fresh = []
                for x in parse_candidates(text):
                    if x in seen:
                        continue
                    seen.add(x)
                    if len(x) > MAX_STDIN_CHARS or x.count("\n") > MAX_STDIN_LINES:
                        continue
                    fresh.append(x)
                if not fresh:
                    continue

                with ThreadPoolExecutor(max_workers=min(WORKERS, len(fresh))) as ex:
                    probes = list(ex.map(lambda x: probe(original, x, lo, hi), fresh))

                new_cov = 0
                for pr in probes:
                    if pr["covering"]:
                        if confirm_stable(original, pr["stdin"]):
                            covering.append(pr)
                            new_cov += 1
                    elif pr["valid"]:
                        extra_valid.append(pr)
                    else:
                        failed.append((pr["stdin"], pr["why"]))
                    if not pr["covering"] and pr["valid"]:
                        failed.append((pr["stdin"], pr["why"]))
                rounds_used[rnd] += 1
                if covering and new_cov == 0:
                    break

            if covering:
                rescued += 1
                keep_cov = covering[:TESTS_PER_TASK]
                need = TESTS_PER_TASK - len(keep_cov)
                filler = [{"stdin": e["stdin"]} for e in extra_valid[:need]]
                if len(filler) < need:
                    filler += [t for t in existing][:need - len(filler)]
                tests = ([{"stdin": k["stdin"], "mask_covering": True} for k in keep_cov]
                         + [{"stdin": f["stdin"], "mask_covering": False} for f in filler])
                cov_gain[len(keep_cov)] += 1
                out.write({
                    "source_id": c["source_id"], "problem_id": c["problem_id"],
                    "node_type": c["node_type"], "start_line": lo, "end_line": hi,
                    "mask_position_bin": c["mask_position_bin"],
                    "rescued": True,
                    "final_test_count": len(tests),
                    "mask_covering_test_count": len(keep_cov),
                    "tests": tests,
                })
            else:
                out.write({"source_id": c["source_id"], "problem_id": c["problem_id"],
                           "node_type": c["node_type"], "start_line": lo, "end_line": hi,
                           "mask_position_bin": c["mask_position_bin"],
                           "rescued": False, "final_test_count": 0,
                           "mask_covering_test_count": 0, "tests": []})

            if i % 25 == 0:
                el = time.time() - start
                print(f"[{i}/{len(targets)}] rescued={rescued} "
                      f"({100*rescued/i:.1f}%) | {el/60:.1f}m "
                      f"ETA {(len(targets)-i)*(el/i)/60:.0f}m", flush=True)
            if i % 100 == 0:
                sweep_stale_workdirs(120)
        checks = out.checks

    rep = {
        "stage": "10b",
        "zero_coverage_tasks_in": len(targets),
        "tasks_rescued": rescued,
        "tasks_still_zero_coverage": len(targets) - rescued,
        "rescue_rate_percent": round(100 * rescued / len(targets), 2) if targets else 0,
        "covering_tests_gained_distribution": {str(k): v for k, v in sorted(cov_gain.items())},
        "elapsed_seconds": round(time.time() - start, 1),
        "integrity_checks": checks,
    }
    write_text_verified(REPORTS / "stage10b_report.json", json.dumps(rep, indent=2) + "\n")
    print("\n[done]")
    print(json.dumps({k: v for k, v in rep.items() if k != "integrity_checks"}, indent=2))


if __name__ == "__main__":
    main()
