#!/usr/bin/env python3
"""
Model-specific code-only token counting for the 95-program common-solved set (final_dataset run 1).

Counts tokens for the exact contents of each task's masked.py, the Python
string that is embedded in the prompt, and nothing else. No description, no
title, no instructions, no tests, no fences, no chat template.

The identical code string is used for all four models. One SHA-256 per
program is recorded so this can be verified after the fact.

Counting mechanisms, which are deliberately not identical:

  Qwen    Qwen/Qwen3-Coder-Next  AutoTokenizer.encode(add_special_tokens=False)
  GLM     zai-org/GLM-4.5-Air    AutoTokenizer.encode(add_special_tokens=False)
  GPT     gpt-5.4-mini           OpenAI responses.input_tokens.count
  Claude  claude-sonnet-4-6      Anthropic messages.count_tokens

Qwen and GLM are direct tokenizations of the raw string. GPT and Claude are
official API counts for a request whose entire payload is the code, so they
may include request-formatting tokens. See the report for the distinction.

Results are checkpointed per program, so a rerun resumes rather than
recomputing. Any tokenizer or API failure aborts loudly.
"""

import argparse
import csv
import hashlib
import json
import os
import platform
import statistics
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

KIT = Path("<SERVER_ROOT>/common_solved_kit_bench95_reps")
DATASET = KIT / "dataset"
RESULTS = KIT / "results"
CHECKPOINT = RESULTS / "token_counts_checkpoint.jsonl"

CODE_FILE = "masked.py"
EXPECTED_PROGRAMS = 95

QWEN_TOKENIZER = "Qwen/Qwen3-Coder-Next"
GLM_TOKENIZER = "zai-org/GLM-4.5-Air"
GPT_MODEL = "gpt-5.4-mini"
CLAUDE_MODEL = "claude-sonnet-4-6"

MODEL_LABELS = [
    ("qwen_tokens", "Qwen3-Coder-Next Q8_0", "Qwen/Qwen3-Coder-Next AutoTokenizer, add_special_tokens=False"),
    ("gpt_tokens", "GPT-5.4-mini", "OpenAI responses.input_tokens.count, code as sole input"),
    ("claude_tokens", "Claude Sonnet 4.6", "Anthropic messages.count_tokens, code as sole message content"),
    ("glm_tokens", "GLM-4.5-Air Q5_K_M", "zai-org/GLM-4.5-Air AutoTokenizer, add_special_tokens=False"),
]


def load_secret(path, var):
    """Load an 'export KEY=VALUE' file into the environment. Never prints values."""
    import re
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError("secret file not found: %s" % p)
    for line in p.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)=(.*)", line)
        if m and (m.group(1) not in os.environ or not os.environ[m.group(1)]):
            os.environ[m.group(1)] = m.group(2).strip().strip('"').strip("'")
    if not os.environ.get(var):
        raise RuntimeError("%s is not configured. Ask the principal investigator." % var)


def resolved_revision(repo_id):
    """Best-effort local commit hash for a cached Hugging Face repo."""
    cache = Path(os.environ.get("HF_HOME", Path.home() / ".cache/huggingface")) / "hub"
    d = cache / ("models--" + repo_id.replace("/", "--")) / "snapshots"
    if d.exists():
        snaps = sorted(x.name for x in d.iterdir() if x.is_dir())
        if snaps:
            return snaps[-1]
    return "unresolved"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--force", action="store_true",
                        help="recompute every program, ignoring the checkpoint")
    parser.add_argument("--anthropic-env",
                        default="<SERVER_ROOT>/dataset/configs/secrets/claude.env")
    parser.add_argument("--openai-env",
                        default="<SERVER_ROOT>/dataset/configs/secrets/gpt.env")
    args = parser.parse_args()

    started_at = datetime.now(timezone.utc).isoformat()
    RESULTS.mkdir(parents=True, exist_ok=True)

    rows = [json.loads(l) for l in open(DATASET / "manifest.jsonl")]
    program_ids = [r["task_id"] for r in rows]

    if len(program_ids) != EXPECTED_PROGRAMS:
        raise RuntimeError("expected %d programs, manifest has %d"
                           % (EXPECTED_PROGRAMS, len(program_ids)))
    if len(set(program_ids)) != EXPECTED_PROGRAMS:
        raise RuntimeError("program ids are not unique")

    # ---- Stage 2: read the exact code string, no normalisation whatsoever
    code = {}
    for pid in program_ids:
        path = DATASET / "tasks" / pid / CODE_FILE
        if not path.exists():
            raise RuntimeError("%s: missing %s" % (pid, CODE_FILE))
        text = path.read_text(encoding="utf-8")
        if not text:
            raise RuntimeError("%s: %s is empty" % (pid, CODE_FILE))
        code[pid] = text

    sha = {pid: hashlib.sha256(t.encode("utf-8")).hexdigest() for pid, t in code.items()}

    load_secret(args.anthropic_env, "ANTHROPIC_API_KEY")
    load_secret(args.openai_env, "OPENAI_API_KEY")

    import transformers, tokenizers, openai, anthropic
    from transformers import AutoTokenizer

    print("loading tokenizers", flush=True)
    # final91: pinned to the revision validated by the 56-task pipeline, offline only
    qwen_tok = AutoTokenizer.from_pretrained(QWEN_TOKENIZER, revision="a7fbcb5c0e12d62a448eaa0e260346bf5dcc0feb", local_files_only=True)
    glm_tok = AutoTokenizer.from_pretrained(GLM_TOKENIZER, revision="a24ceef6ce4f3536971efe9b778bdaa1bab18daa", local_files_only=True)

    oa = openai.OpenAI()
    an = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

    done = {}
    if CHECKPOINT.exists() and not args.force:
        for line in CHECKPOINT.read_text(encoding="utf-8").splitlines():
            if line.strip():
                r = json.loads(line)
                if r.get("code_sha256") == sha.get(r["program_id"]):
                    done[r["program_id"]] = r
        print("checkpoint: %d programs already counted" % len(done), flush=True)

    results = []
    with CHECKPOINT.open("a", encoding="utf-8") as ck:
        for i, pid in enumerate(program_ids, 1):
            if pid in done:
                results.append(done[pid])
                continue

            text = code[pid]

            qwen_n = len(qwen_tok.encode(text, add_special_tokens=False))
            glm_n = len(glm_tok.encode(text, add_special_tokens=False))

            gpt_resp = oa.responses.input_tokens.count(model=GPT_MODEL, input=text)
            gpt_n = gpt_resp.input_tokens

            cl_resp = an.messages.count_tokens(
                model=CLAUDE_MODEL,
                messages=[{"role": "user", "content": text}],
            )
            claude_n = cl_resp.input_tokens

            for label, n in [("qwen", qwen_n), ("gpt", gpt_n),
                             ("claude", claude_n), ("glm", glm_n)]:
                if not isinstance(n, int) or n <= 0:
                    raise RuntimeError("%s: %s returned a non-positive count %r"
                                       % (pid, label, n))

            rec = {
                "program_id": pid,
                "code_file": CODE_FILE,
                "code_sha256": sha[pid],
                "code_characters": len(text),
                "code_lines": len(text.splitlines()),
                "code_bytes_utf8": len(text.encode("utf-8")),
                "ends_with_newline": text.endswith("\n"),
                "qwen_tokens": qwen_n,
                "gpt_tokens": gpt_n,
                "claude_tokens": claude_n,
                "glm_tokens": glm_n,
            }
            results.append(rec)
            ck.write(json.dumps(rec) + "\n")
            ck.flush()
            print("[%2d/%d] %s  chars=%5d qwen=%4d gpt=%4d claude=%4d glm=%4d"
                  % (i, len(program_ids), pid, rec["code_characters"],
                     qwen_n, gpt_n, claude_n, glm_n), flush=True)

    results.sort(key=lambda r: r["program_id"])
    if len(results) != EXPECTED_PROGRAMS:
        raise RuntimeError("expected %d results, produced %d" % (EXPECTED_PROGRAMS, len(results)))

    # ---- Stage 8: wide per-program CSV
    wide = RESULTS / "token_counts_56_programs.csv"
    cols = ["program_id", "code_file", "code_sha256", "code_characters", "code_lines",
            "qwen_tokens", "gpt_tokens", "claude_tokens", "glm_tokens"]
    with wide.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in results:
            w.writerow({k: r[k] for k in cols})

    # ---- Stage 9: long format
    long_path = RESULTS / "token_counts_56_programs_long.csv"
    with long_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["program_id", "model", "tokenizer_method", "token_count"])
        for r in results:
            for key, label, method in MODEL_LABELS:
                w.writerow([r["program_id"], label, method, r[key]])

    # ---- Stage 10: summary
    summary_path = RESULTS / "token_counts_56_programs_summary.csv"
    summary = []
    for key, label, method in MODEL_LABELS:
        v = [r[key] for r in results]
        summary.append({
            "model": label,
            "tokenizer_method": method,
            "number_of_programs": len(v),
            "total_tokens": sum(v),
            "mean_tokens": round(statistics.mean(v), 2),
            "median_tokens": statistics.median(v),
            "minimum_tokens": min(v),
            "maximum_tokens": max(v),
            "standard_deviation": round(statistics.stdev(v), 2),
        })
    with summary_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(summary[0].keys()))
        w.writeheader()
        w.writerows(summary)

    # ---- Stage 14/15: report
    lowest = min(summary, key=lambda s: s["total_tokens"])
    highest = max(summary, key=lambda s: s["total_tokens"])
    L = []
    L.append("CODE-ONLY TOKEN COUNTS FOR 95 PROGRAMS")
    L.append("=" * 78)
    L.append("run started (UTC): %s" % started_at)
    L.append("run finished (UTC): %s" % datetime.now(timezone.utc).isoformat())
    L.append("dataset: %s" % DATASET)
    L.append("code artifact: %s (the Python string embedded in the prompt)" % CODE_FILE)
    L.append("programs: %d" % len(results))
    L.append("")
    L.append("WHAT WAS COUNTED")
    L.append("the exact contents of each task's %s, read without any strip or" % CODE_FILE)
    L.append("normalisation, with spaces, tabs, blank lines, comments and the presence or")
    L.append("absence of a trailing newline preserved. Descriptions, titles, input and")
    L.append("output formats, instructions, tests, expected outputs, ground truth,")
    L.append("metadata, markdown fences and chat templates were all excluded.")
    L.append("")
    L.append("COUNTING MECHANISMS, WHICH ARE NOT IDENTICAL")
    L.append("Qwen:   native tokenizer, raw code, no special tokens, no chat template")
    L.append("GLM:    native tokenizer, raw code, no special tokens, no chat template")
    L.append("GPT:    official OpenAI input-token count with the code as the sole input")
    L.append("Claude: official Anthropic token-counting API with the code as the sole")
    L.append("        message content")
    L.append("")
    L.append("Qwen and GLM are direct tokenizations of the string. GPT and Claude are")
    L.append("counts for a request whose entire payload is the code, so they may include")
    L.append("request-formatting tokens. These mechanisms are not mathematically")
    L.append("equivalent and the totals should not be treated as such.")
    L.append("")
    L.append("IDENTIFIERS AND VERSIONS")
    L.append("Qwen tokenizer:   %s  (local revision %s)" % (QWEN_TOKENIZER, resolved_revision(QWEN_TOKENIZER)))
    L.append("GLM tokenizer:    %s  (local revision %s)" % (GLM_TOKENIZER, resolved_revision(GLM_TOKENIZER)))
    L.append("GPT model:        %s" % GPT_MODEL)
    L.append("Claude model:     %s" % CLAUDE_MODEL)
    L.append("Python:           %s" % platform.python_version())
    L.append("transformers:     %s" % transformers.__version__)
    L.append("tokenizers:       %s" % tokenizers.__version__)
    L.append("openai:           %s" % openai.__version__)
    L.append("anthropic:        %s" % anthropic.__version__)
    L.append("")
    L.append("AGGREGATE")
    L.append("%-24s %9s %14s %9s %9s %7s %7s %9s"
             % ("Model", "Programs", "Total", "Mean", "Median", "Min", "Max", "StdDev"))
    for s in summary:
        L.append("%-24s %9d %14d %9.2f %9.1f %7d %7d %9.2f"
                 % (s["model"], s["number_of_programs"], s["total_tokens"], s["mean_tokens"],
                    s["median_tokens"], s["minimum_tokens"], s["maximum_tokens"],
                    s["standard_deviation"]))
    L.append("")
    L.append("lowest total:  %s (%d tokens)" % (lowest["model"], lowest["total_tokens"]))
    L.append("highest total: %s (%d tokens)" % (highest["model"], highest["total_tokens"]))
    L.append("A larger count reflects tokenizer segmentation, not model quality.")
    L.append("")
    L.append("CODE SIZE")
    ch = [r["code_characters"] for r in results]
    ln = [r["code_lines"] for r in results]
    L.append("characters: total %d, mean %.1f, min %d, max %d" % (sum(ch), statistics.mean(ch), min(ch), max(ch)))
    L.append("lines:      total %d, mean %.1f, min %d, max %d" % (sum(ln), statistics.mean(ln), min(ln), max(ln)))
    L.append("files ending with a newline: %d of %d"
             % (sum(1 for r in results if r["ends_with_newline"]), len(results)))
    L.append("")
    L.append("VALIDATION")
    L.append("programs expected: %d" % EXPECTED_PROGRAMS)
    L.append("programs processed: %d" % len(results))
    L.append("unique program ids: %d" % len(set(r["program_id"] for r in results)))
    L.append("unique code hashes: %d" % len(set(r["code_sha256"] for r in results)))
    for key, label, _ in MODEL_LABELS:
        L.append("%s counts available: %d/%d, all positive: %s"
                 % (label, sum(1 for r in results if r[key] > 0), len(results),
                    all(r[key] > 0 for r in results)))
    L.append("total measurements: %d/%d" % (len(results) * 4, EXPECTED_PROGRAMS * 4))
    L.append("one code hash per program, shared by all four counts: yes")
    L.append("")
    L.append("OUTPUTS")
    for p in [wide, long_path, summary_path, RESULTS / "token_counting_report.txt"]:
        L.append(str(p))

    report = "\n".join(L) + "\n"
    (RESULTS / "token_counting_report.txt").write_text(report, encoding="utf-8")
    print()
    print(report)


if __name__ == "__main__":
    main()
