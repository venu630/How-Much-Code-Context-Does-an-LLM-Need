#!/usr/bin/env python3
"""
Stage 13: leakage-safe natural-language problem description generation.

LEAKAGE BARRIER
---------------
build_prompt() takes exactly two parameters: masked_py and tests. There is no
parameter through which original.py, ground_truth.py, the hidden source, or the
CodeNet problem statement could reach the model, so the restriction is enforced
by the function signature rather than by discipline.

The CodeNet problem statement is deliberately EXCLUDED here even though Stage 9
used it for test-input generation. Reusing it would import the official problem
text into the benchmark description - a different leak, but a leak. Stage 9's
material stays quarantined in Stage 9.

The exact prompt sent for every task is persisted so the Stage 14 audit can
verify from the artifact what the model actually saw, rather than trusting this
docstring.

The model emits only: title, description, input_format, output_format.
It is instructed to emit no algorithm, solution, pseudocode or implementation
detail, and not to copy test cases verbatim.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
import time
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from llm_client import chat_with_retry, MODEL, SEED, DETERMINISTIC_OPTIONS  # noqa: E402
from pipeline_io import VerifiedJsonlWriter, write_text_verified  # noqa: E402

DS = Path("/ourdisk/hpc/synergy/research6302/dont_archive/dataset")
MAN = DS / "intermediate_manifests"
REPORTS = DS / "reports"

MAX_IO_CHARS = 400
MAX_MASKED_LINES = 520

SYSTEM = (
    "You write concise programming-problem statements. "
    'You output ONLY a single JSON object with exactly these four keys: '
    '{"title": "...", "description": "...", "input_format": "...", '
    '"output_format": "..."}. '
    "No prose outside the JSON. No markdown fences. "
    "STRICT PROHIBITIONS: do not describe an algorithm, a solution, an approach, "
    "pseudocode, or implementation steps. Do not mention Python, code, functions, "
    "variables, line numbers, or the placeholder token. Do not speculate about "
    "what any hidden or missing code does. Do not copy the sample inputs or "
    "outputs verbatim. Describe only WHAT the program must accomplish and the "
    "shape of its input and output."
)


def build_prompt(masked_py: str, tests: list) -> str:
    """Receives ONLY the masked source and the finalised test I/O.

    No other parameter exists, so original.py / ground_truth.py / the hidden
    region / the CodeNet statement cannot be passed in.
    """
    lines = masked_py.splitlines()
    if len(lines) > MAX_MASKED_LINES:
        lines = lines[:MAX_MASKED_LINES] + ["# ... (truncated)"]
    body = "\n".join(lines)

    io_lines = []
    for i, t in enumerate(tests, 1):
        si = t["stdin"]
        so = t["expected_output"]
        si_s = si if len(si) <= MAX_IO_CHARS else si[:MAX_IO_CHARS] + "...(truncated)"
        so_s = so if len(so) <= MAX_IO_CHARS else so[:MAX_IO_CHARS] + "...(truncated)"
        io_lines.append(f"--- example {i} ---\nINPUT:\n{si_s}\nOUTPUT:\n{so_s}")
    io_block = "\n".join(io_lines)

    return (
        "Here is a program with one region removed and replaced by a placeholder, "
        "followed by input/output examples showing how the program behaves.\n\n"
        f"```\n{body}\n```\n\n"
        f"{io_block}\n\n"
        "Write the problem statement this program solves.\n"
        "Use the examples ONLY to infer the structure of the input, the structure "
        "of the output, the vocabulary of output words, and newline/formatting "
        "conventions. Do not reproduce the examples themselves.\n"
        "Do not describe how to solve it. Do not describe any missing or hidden "
        "part of the program.\n"
        'Return ONLY: {"title": "...", "description": "...", '
        '"input_format": "...", "output_format": "..."}'
    )


def parse_desc(text: str):
    def norm(o):
        if isinstance(o, dict):
            keys = ("title", "description", "input_format", "output_format")
            if all(k in o for k in keys):
                return {k: str(o[k]) for k in keys}
        return None
    try:
        r = norm(json.loads(text))
        if r:
            return r
    except Exception:  # noqa: BLE001
        pass
    f = re.search(r"```(?:json)?\s*(.*?)```", text, re.S)
    if f:
        try:
            r = norm(json.loads(f.group(1).strip()))
            if r:
                return r
        except Exception:  # noqa: BLE001
            pass
    m = re.search(r"\{.*\}", text, re.S)
    if m:
        try:
            r = norm(json.loads(m.group(0)))
            if r:
                return r
        except Exception:  # noqa: BLE001
            pass
    return None


def main():
    start = time.time()
    masked = {json.loads(l)["source_id"]: json.loads(l)["masked_py"]
              for l in (MAN / "stage07_masked_valid.jsonl").open(encoding="utf-8")}
    tasks = [json.loads(l) for l in (MAN / "stage12_final_outputs.jsonl").open(encoding="utf-8")]
    print(f"[info] tasks={len(tasks):,}", flush=True)

    chat_with_retry([{"role": "system", "content": SYSTEM},
                     {"role": "user", "content":
                      'Return {"title":"t","description":"d",'
                      '"input_format":"i","output_format":"o"}'}], num_predict=64)

    ok = 0
    fail = Counter()
    lat = 0.0
    with VerifiedJsonlWriter(MAN / "stage13_descriptions.jsonl", "stage13_descriptions") as out:
        for i, t in enumerate(tasks, 1):
            mp = masked[t["source_id"]]
            prompt = build_prompt(mp, t["tests"])
            try:
                text, meta = chat_with_retry(
                    [{"role": "system", "content": SYSTEM},
                     {"role": "user", "content": prompt}], num_predict=1200)
                lat += meta["latency_seconds"]
            except Exception as exc:  # noqa: BLE001
                fail["generation_error"] += 1
                out.write({"source_id": t["source_id"], "problem_id": t["problem_id"],
                           "description_ok": False, "error": str(exc)[:200]})
                continue
            d = parse_desc(text)
            if d is None:
                fail["unparseable"] += 1
                out.write({"source_id": t["source_id"], "problem_id": t["problem_id"],
                           "description_ok": False, "raw_reply": text[:2000]})
                continue
            ok += 1
            out.write({
                "source_id": t["source_id"], "problem_id": t["problem_id"],
                "description_ok": True,
                "title": d["title"], "description": d["description"],
                "input_format": d["input_format"], "output_format": d["output_format"],
                "description_generation_input": ["masked.py", "finalized_test_io"],
                "description_generator_saw_original_py": False,
                "description_generator_saw_ground_truth_py": False,
                "description_generator_saw_problem_statement": False,
                "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(),
                "prompt_chars": len(prompt),
                "prompt_text": prompt,
            })
            if i % 50 == 0:
                el = time.time() - start
                print(f"[{i}/{len(tasks)}] ok={ok} | {el/60:.1f}m "
                      f"ETA {(len(tasks)-i)*(el/i)/60:.0f}m", flush=True)
        checks = out.checks

    rep = {
        "stage": 13, "model": MODEL, "seed": SEED,
        "decoding_options": DETERMINISTIC_OPTIONS,
        "tasks_in": len(tasks), "descriptions_generated": ok,
        "failures": dict(fail),
        "fields_generated": ["title", "description", "input_format", "output_format"],
        "fields_forbidden": ["algorithm", "solution", "implementation_notes",
                             "pseudocode", "step_by_step", "hidden_branch_explanation"],
        "generator_inputs": ["masked.py", "finalized test input/output pairs"],
        "generator_never_received": ["original.py", "ground_truth.py",
                                     "hidden masked source",
                                     "CodeNet problem statement"],
        "leakage_barrier": "build_prompt(masked_py, tests) has no parameter capable "
                           "of carrying the original source; the exact prompt is "
                           "persisted per task for independent audit",
        "total_generation_latency_seconds": round(lat, 1),
        "elapsed_seconds": round(time.time() - start, 1),
        "integrity_checks": checks,
    }
    write_text_verified(REPORTS / "stage13_description_report.json",
                        json.dumps(rep, indent=2) + "\n")
    print("\n[done]")
    print(json.dumps({k: v for k, v in rep.items() if k != "integrity_checks"}, indent=2))


if __name__ == "__main__":
    main()
