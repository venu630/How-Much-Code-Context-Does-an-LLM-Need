#!/usr/bin/env python3
# PER-MODEL STUDY bench_claude309: ported from <SERVER_ROOT>/ablation_dataset_bench95/token_counts_v1/scripts/validate_bench95_baseline_tokens_v1.py by build_model_study_bench.py (token counts)
# PORTED 2026-11-14 from ablation_dataset_final91/token_counts_v1/scripts/validate_final91_baseline_tokens_v1.py onto the 309-task bench_claude309 ablation by port_tokens_bench_claude309.py; mechanical substitutions only.
# PORTED 2026-10-28 from ablation_dataset/token_counts_v1/scripts/validate_final56_baseline_tokens_v1.py onto the
# 309-task final_dataset ablation by port_token_scripts_bench_claude309.py; see PORT_LOG.json.
"""
Stage 4 -- reproduce and validate the 309-task baseline code-token counts.

Re-runs the recovered baseline methodology over the 309 masked.py files and
compares the result, per task and in total, against the stored historical
counts in common_solved_kit/results/token_counts_checkpoint.jsonl.

Derived from common_solved_kit/scripts/count_tokens_309_programs.py, which is
NOT modified.  Two deliberate differences, both hardening rather than
methodology:

  1. Tokenizers are pinned with revision=<hash> and local_files_only=True so a
     Hub-side change cannot silently alter the revision (§9).
  2. Each program is additionally counted on masked.py.rstrip(), the exact
     string every ablated variant descends from, so the trailing-newline
     offset can be quantified.  The masked.py counts remain authoritative.

Token-count API calls only.  No generation, no benchmark program, no test,
no evaluator.
"""

import argparse
import csv
import hashlib
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

KIT = Path("<SERVER_ROOT>/solved_kit_bench_claude309")
OUT = Path("<SERVER_ROOT>/ablation_dataset_bench_claude309/token_counts_v1")

HISTORICAL = KIT / "results" / "token_counts_checkpoint.jsonl"
CHECKPOINT = OUT / "logs" / "baseline_validation_checkpoint.jsonl"

QWEN_TOKENIZER = "Qwen/Qwen3-Coder-Next"
QWEN_REVISION = "a7fbcb5c0e12d62a448eaa0e260346bf5dcc0feb"
GLM_TOKENIZER = "zai-org/GLM-4.5-Air"
GLM_REVISION = "a24ceef6ce4f3536971efe9b778bdaa1bab18daa"
GPT_MODEL = "gpt-5.4-mini"
CLAUDE_MODEL = "claude-sonnet-4-6"

EXPECTED_TOTALS = None  # bench_claude309: derived from the kit checkpoint in main()
EXPECTED_MEANS = None   # bench_claude309: derived from the kit checkpoint in main()

MODELS = [
    ("qwen", "Qwen3-Coder-Next Q8_0",
     f"{QWEN_TOKENIZER} AutoTokenizer, add_special_tokens=False"),
    ("gpt", "GPT-5.4-mini",
     "OpenAI responses.input_tokens.count, code as sole input"),
    ("claude", "Claude Sonnet 4.6",
     "Anthropic messages.count_tokens, code as sole message content"),
    ("glm", "GLM-4.5-Air Q5_K_M",
     f"{GLM_TOKENIZER} AutoTokenizer, add_special_tokens=False"),
]


def load_secret(path, var):
    """Load 'export KEY=VALUE' into the environment.  Never prints a value."""
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"secret file not found: {p}")
    for line in p.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)=(.*)", line)
        if m and not os.environ.get(m.group(1)):
            os.environ[m.group(1)] = m.group(2).strip().strip('"').strip("'")
    if not os.environ.get(var):
        raise RuntimeError(f"{var} is not configured. Ask the principal investigator.")


def write_verified(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    data = text.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    if path.read_bytes() != data:
        raise IOError(f"verified write failed for {path}")
    return hashlib.sha256(data).hexdigest()


def main():
    global EXPECTED_TOTALS, EXPECTED_MEANS
    parser = argparse.ArgumentParser()
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--anthropic-env", default=str(
        Path("<SERVER_ROOT>/dataset/configs/secrets/claude.env")))
    parser.add_argument("--openai-env", default=str(
        Path("<SERVER_ROOT>/dataset/configs/secrets/gpt.env")))
    args = parser.parse_args()

    started = datetime.now(timezone.utc).isoformat()
    task_ids = [json.loads(l)["task_id"]
                for l in (KIT / "dataset" / "manifest.jsonl").read_text().splitlines() if l.strip()]
    assert len(task_ids) == 309 == len(set(task_ids))

    historical = {}
    for line in HISTORICAL.read_text().splitlines():
        if line.strip():
            row = json.loads(line)
            historical[row["program_id"]] = row
    # bench_claude309 ADAPTATION: no prior 309-task history exists, so the expected totals are
    # the kit checkpoint totals (count_tokens_309_programs.py, pinned tokenizers).
    EXPECTED_TOTALS = {k: sum(r[f"{k}_tokens"] for r in historical.values()) for k, _, _ in MODELS}
    EXPECTED_MEANS = {k: round(EXPECTED_TOTALS[k] / len(historical), 2) for k in EXPECTED_TOTALS}

    code, code_rstrip, sha = {}, {}, {}
    for task_id in task_ids:
        text = (KIT / "dataset" / "tasks" / task_id / "masked.py").read_text(encoding="utf-8")
        code[task_id] = text
        code_rstrip[task_id] = text.rstrip()
        sha[task_id] = hashlib.sha256(text.encode("utf-8")).hexdigest()

    load_secret(args.anthropic_env, "ANTHROPIC_API_KEY")
    load_secret(args.openai_env, "OPENAI_API_KEY")

    import transformers, tokenizers, openai, anthropic
    from transformers import AutoTokenizer

    print("loading pinned tokenizers", flush=True)
    qwen_tok = AutoTokenizer.from_pretrained(
        QWEN_TOKENIZER, revision=QWEN_REVISION, local_files_only=True)
    glm_tok = AutoTokenizer.from_pretrained(
        GLM_TOKENIZER, revision=GLM_REVISION, local_files_only=True)

    client_openai = openai.OpenAI()
    client_anthropic = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

    done = {}
    if CHECKPOINT.exists() and not args.force:
        for line in CHECKPOINT.read_text().splitlines():
            if line.strip():
                row = json.loads(line)
                if row.get("code_sha256") == sha.get(row["task_id"]):
                    done[row["task_id"]] = row
        print(f"checkpoint: {len(done)} tasks already measured", flush=True)

    def count_gpt(text):
        return client_openai.responses.input_tokens.count(
            model=GPT_MODEL, input=text).input_tokens

    def count_claude(text):
        return client_anthropic.messages.count_tokens(
            model=CLAUDE_MODEL,
            messages=[{"role": "user", "content": text}]).input_tokens

    CHECKPOINT.parent.mkdir(parents=True, exist_ok=True)
    results = []
    with CHECKPOINT.open("a", encoding="utf-8") as handle:
        for index, task_id in enumerate(task_ids, 1):
            if task_id in done:
                results.append(done[task_id])
                continue
            text, stripped = code[task_id], code_rstrip[task_id]

            counts = {
                "qwen": len(qwen_tok.encode(text, add_special_tokens=False)),
                "glm": len(glm_tok.encode(text, add_special_tokens=False)),
                "gpt": count_gpt(text),
                "claude": count_claude(text),
            }
            rstrip_counts = {
                "qwen": len(qwen_tok.encode(stripped, add_special_tokens=False)),
                "glm": len(glm_tok.encode(stripped, add_special_tokens=False)),
                "gpt": count_gpt(stripped) if stripped != text else counts["gpt"],
                "claude": count_claude(stripped) if stripped != text else counts["claude"],
            }
            for key, value in list(counts.items()) + list(rstrip_counts.items()):
                if not isinstance(value, int) or value <= 0:
                    raise RuntimeError(f"{task_id}: {key} returned {value!r}")

            record = {
                "task_id": task_id,
                "code_file": "masked.py",
                "code_sha256": sha[task_id],
                "code_characters": len(text),
                "code_lines": len(text.splitlines()),
                "ends_with_newline": text.endswith("\n"),
                "rstrip_differs": stripped != text,
                "rstrip_sha256": hashlib.sha256(stripped.encode("utf-8")).hexdigest(),
                "rstrip_characters": len(stripped),
                **{f"{k}_tokens": v for k, v in counts.items()},
                **{f"{k}_tokens_rstrip": v for k, v in rstrip_counts.items()},
            }
            results.append(record)
            handle.write(json.dumps(record) + "\n")
            handle.flush()
            os.fsync(handle.fileno())
            print(f"[{index:2d}/309] {task_id} qwen={counts['qwen']:4d} "
                  f"gpt={counts['gpt']:4d} claude={counts['claude']:4d} "
                  f"glm={counts['glm']:4d}", flush=True)

    results.sort(key=lambda r: r["task_id"])
    assert len(results) == 309

    # ---- comparison against the stored historical counts --------------------
    per_task_mismatch = []
    for record in results:
        old = historical.get(record["task_id"])
        if old is None:
            per_task_mismatch.append((record["task_id"], "no historical row"))
            continue
        if old["code_sha256"] != record["code_sha256"]:
            per_task_mismatch.append((record["task_id"], "source digest differs"))
        for key, _, _ in MODELS:
            if old[f"{key}_tokens"] != record[f"{key}_tokens"]:
                per_task_mismatch.append(
                    (record["task_id"], f"{key}: {old[f'{key}_tokens']} -> "
                                        f"{record[f'{key}_tokens']}"))

    totals = {k: sum(r[f"{k}_tokens"] for r in results) for k, _, _ in MODELS}
    totals_rstrip = {k: sum(r[f"{k}_tokens_rstrip"] for r in results) for k, _, _ in MODELS}
    means = {k: totals[k] / len(results) for k in totals}
    total_ok = all(totals[k] == EXPECTED_TOTALS[k] for k in totals)

    # ---- outputs ------------------------------------------------------------
    csv_path = OUT / "results" / "baseline_validation.csv"
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    cols = (["task_id", "code_sha256", "code_characters", "code_lines",
             "ends_with_newline", "rstrip_differs", "rstrip_characters"]
            + [f"{k}_tokens" for k, _, _ in MODELS]
            + [f"{k}_tokens_rstrip" for k, _, _ in MODELS]
            + [f"{k}_tokens_historical" for k, _, _ in MODELS])
    lines_csv = [",".join(cols)]
    for record in results:
        old = historical[record["task_id"]]
        row = [str(record.get(c, "")) for c in cols[:7]]
        row += [str(record[f"{k}_tokens"]) for k, _, _ in MODELS]
        row += [str(record[f"{k}_tokens_rstrip"]) for k, _, _ in MODELS]
        row += [str(old[f"{k}_tokens"]) for k, _, _ in MODELS]
        lines_csv.append(",".join(row))
    write_verified(csv_path, "\n".join(lines_csv) + "\n")

    report = ["=" * 78,
              "STAGE 4 -- BASELINE TOKEN-COUNT REPRODUCTION (309 PROGRAMS)",
              "=" * 78,
              f"run started (UTC) : {started}",
              f"code artifact     : masked.py, read without normalisation",
              f"programs          : {len(results)}",
              f"historical source : {HISTORICAL}",
              "",
              "PINNED MECHANISMS",
              f"  Qwen   {QWEN_TOKENIZER} rev {QWEN_REVISION} local_files_only=True",
              f"  GLM    {GLM_TOKENIZER} rev {GLM_REVISION} local_files_only=True",
              f"  GPT    {GPT_MODEL} responses.input_tokens.count",
              f"  Claude {CLAUDE_MODEL} messages.count_tokens",
              f"  python {sys.version.split()[0]} transformers {transformers.__version__} "
              f"tokenizers {tokenizers.__version__} openai {openai.__version__} "
              f"anthropic {anthropic.__version__}",
              "",
              f"{'model':<26}{'recomputed':>12}{'historical':>12}{'expected':>10}{'match':>7}"]
    for key, label, _ in MODELS:
        match = (totals[key] == historical_total(historical, key) == EXPECTED_TOTALS[key])
        report.append(f"{label:<26}{totals[key]:>12}"
                      f"{historical_total(historical, key):>12}"
                      f"{EXPECTED_TOTALS[key]:>10}{str(match):>7}")
    report += ["",
               f"{'model':<26}{'mean':>10}{'expected mean':>16}",
               ]
    for key, label, _ in MODELS:
        report.append(f"{label:<26}{means[key]:>10.2f}{EXPECTED_MEANS[key]:>16.2f}")

    report += ["",
               "TRAILING-NEWLINE OFFSET (masked.py vs masked.py.rstrip())",
               f"  tasks where the two strings differ : "
               f"{sum(1 for r in results if r['rstrip_differs'])} of {len(results)}",
               f"{'model':<26}{'masked.py':>12}{'rstripped':>12}{'delta':>8}"]
    for key, label, _ in MODELS:
        report.append(f"{label:<26}{totals[key]:>12}{totals_rstrip[key]:>12}"
                      f"{totals[key] - totals_rstrip[key]:>8}")

    report += ["",
               f"per-task mismatches vs historical : {len(per_task_mismatch)}"]
    for item in per_task_mismatch[:20]:
        report.append(f"  {item}")
    report += ["",
               "model generations executed = false",
               "benchmark programs executed = false",
               "tests executed = false",
               "evaluators executed = false",
               f"STAGE 4 RESULT: {'PASS' if total_ok and not per_task_mismatch else 'FAIL'}",
               "=" * 78]

    text = "\n".join(report) + "\n"
    write_verified(OUT / "audits" / "baseline_reproduction_report.txt", text)
    print(text)
    return 0 if (total_ok and not per_task_mismatch) else 1


def historical_total(historical, key):
    return sum(row[f"{key}_tokens"] for row in historical.values())


if __name__ == "__main__":
    sys.exit(main())
