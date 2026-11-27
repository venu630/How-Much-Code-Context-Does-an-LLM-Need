#!/usr/bin/env python3
# PER-MODEL STUDY bench_claude309: ported from <SERVER_ROOT>/ablation_dataset_bench95/token_counts_v1/scripts/count_bench95_ablation_tokens_v1.py by build_model_study_bench.py (token counts)
# PORTED 2026-11-14 from ablation_dataset_final91/token_counts_v1/scripts/count_final91_ablation_tokens_v1.py onto the 309-task bench_claude309 ablation by port_tokens_bench_claude309.py; mechanical substitutions only.
# PORTED 2026-10-28 from ablation_dataset/token_counts_v1/scripts/count_final56_ablation_tokens_v1.py onto the
# 309-task final_dataset ablation by port_token_scripts_bench_claude309.py; see PORT_LOG.json.
"""
Stages 6-10 -- model-specific code-only token counting for the 3399 ablated
task-category variants of the final-309 RQ1 category ablation.

Counts the exact contents of each variant's visible_code_ablated.py and nothing
else: no title, description, input/output format, instruction, prompt prefix or
suffix, no markdown fence, no chat template, no tests, no ground truth.

Derived from common_solved_kit/scripts/count_tokens_309_programs.py, which is
NOT modified.  The four counting mechanisms are byte-for-byte the ones that
reproduced the 309-task baseline totals at Stage 4:

    Qwen    Qwen/Qwen3-Coder-Next  AutoTokenizer.encode(add_special_tokens=False)
    GLM     zai-org/GLM-4.5-Air    AutoTokenizer.encode(add_special_tokens=False)
    GPT     gpt-5.4-mini           OpenAI responses.input_tokens.count
    Claude  claude-sonnet-4-6      Anthropic messages.count_tokens

Differences from the baseline script, all forced by the new input or by §17:

  1. Input is the 3399 ablated variants rather than 309 masked programs.
  2. Tokenizers are pinned with revision=<hash>, local_files_only=True (§9).
  3. --model selects one mechanism so Stages 7-10 can run independently.
  4. The checkpoint is keyed on (task_id, ablation_variant, model) AND the
     ablated file's SHA-256, so a rerun skips valid work, retries failures, and
     silently re-counts anything whose source changed.
  5. A failed measurement is recorded as a failure row rather than dropped, and
     the run reports itself incomplete instead of summarising as if complete.

Token-count API calls only.  No generation, no benchmark program, no test and
no evaluator is executed.
"""

import argparse
import hashlib
import json
import os
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ABLATION = Path("<SERVER_ROOT>/ablation_dataset_bench_claude309")
KIT = Path("<SERVER_ROOT>/solved_kit_bench_claude309")
OUT = ABLATION / "token_counts_v1"

CHECKPOINT = OUT / "logs" / "ablation_token_counts_checkpoint.jsonl"
FAILURES = OUT / "logs" / "ablation_token_count_failures.jsonl"
CONFIGS = OUT / "configs"

CODE_FILE = "visible_code_ablated.py"
EXPECTED_TASKS = 309
EXPECTED_VARIANTS = 3399

CATEGORIES = [
    (1, "import_statements", "01_no_import_statements"),
    (2, "global_declarations", "02_no_global_declarations"),
    (3, "function_class_signatures", "03_no_function_class_signatures"),
    (4, "conditional_headers", "04_no_conditional_headers"),
    (5, "loop_headers", "05_no_loop_headers"),
    (6, "io_statements", "06_no_io_statements"),
    (7, "return_control_transfer", "07_no_return_control_transfer"),
    (8, "assignment_expression_operations", "08_no_assignment_expression_operations"),
    (9, "comments", "09_no_comments"),
    (10, "blank_lines", "10_no_blank_lines"),
    (11, "whitespace_formatting", "11_no_whitespace_formatting"),
]

MODELS = ["qwen", "glm", "gpt", "claude"]

API_MODELS = {"gpt", "claude"}
MAX_ATTEMPTS = 5
BACKOFF_SECONDS = [2, 5, 15, 45]


def load_config(name):
    return json.loads((CONFIGS / name).read_text(encoding="utf-8"))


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


def append_verified(path, row):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(row, ensure_ascii=False) + "\n")
        handle.flush()
        os.fsync(handle.fileno())


def load_units():
    """Every (task, category) unit, in canonical manifest order, with its source."""
    canonical = [json.loads(l)["task_id"]
                 for l in (KIT / "dataset" / "manifest.jsonl").read_text().splitlines()
                 if l.strip()]
    if len(canonical) != EXPECTED_TASKS or len(set(canonical)) != EXPECTED_TASKS:
        raise RuntimeError(f"source manifest is not {EXPECTED_TASKS} unique tasks")

    manifest_rows = {}
    for number, name, variant in CATEGORIES:
        path = ABLATION / "manifests" / f"{variant}_manifest_bench_claude309.jsonl"
        rows = [json.loads(l) for l in path.read_text().splitlines() if l.strip()]
        if [r["task_id"] for r in rows] != canonical:
            raise RuntimeError(f"{variant}: manifest order is not canonical")
        for row in rows:
            manifest_rows[(variant, row["task_id"])] = row

    units = []
    for number, name, variant in CATEGORIES:
        for task_id in canonical:
            row = manifest_rows[(variant, task_id)]
            path = ABLATION / "datasets" / variant / task_id / CODE_FILE
            text = path.read_text(encoding="utf-8")
            digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
            if digest != row["ablated_visible_code_sha256"]:
                raise RuntimeError(f"{variant}/{task_id}: digest differs from the manifest")
            if text.count("[MASK]") != 1:
                raise RuntimeError(f"{variant}/{task_id}: [MASK] count is not one")
            units.append({
                "task_id": task_id,
                "problem_id": row["problem_id"],
                "category_number": number,
                "category_name": name,
                "ablation_variant": variant,
                "ablated_code_path": str(path),
                "ablated_sha256": digest,
                "ablated_character_count": len(text),
                "ablated_line_count": len(text.splitlines()),
                "text": text,
            })
    if len(units) != EXPECTED_VARIANTS:
        raise RuntimeError(f"expected {EXPECTED_VARIANTS} units, built {len(units)}")
    return units


def build_counter(model, args):
    """Return (callable, metadata) for one mechanism."""
    if model == "qwen":
        cfg = load_config("qwen_tokenizer.json")
        from transformers import AutoTokenizer
        import transformers
        tok = AutoTokenizer.from_pretrained(
            cfg["identifier"], revision=cfg["revision"], local_files_only=True)
        meta = {"tokenizer_or_counting_mechanism": cfg["mechanism"],
                "model_identifier": cfg["model_identifier"],
                "tokenizer_revision": cfg["revision"],
                "library_or_api_version": f"transformers {transformers.__version__}"}
        return (lambda text: len(tok.encode(text, add_special_tokens=False))), meta

    if model == "glm":
        cfg = load_config("glm_tokenizer.json")
        from transformers import AutoTokenizer
        import transformers
        tok = AutoTokenizer.from_pretrained(
            cfg["identifier"], revision=cfg["revision"], local_files_only=True)
        meta = {"tokenizer_or_counting_mechanism": cfg["mechanism"],
                "model_identifier": cfg["model_identifier"],
                "tokenizer_revision": cfg["revision"],
                "library_or_api_version": f"transformers {transformers.__version__}"}
        return (lambda text: len(tok.encode(text, add_special_tokens=False))), meta

    if model == "gpt":
        cfg = load_config("gpt_token_counter.json")
        load_secret(args.openai_env, "OPENAI_API_KEY")
        import openai
        client = openai.OpenAI()
        meta = {"tokenizer_or_counting_mechanism": cfg["mechanism"],
                "model_identifier": cfg["model_identifier"],
                "tokenizer_revision": cfg["revision"],
                "library_or_api_version": f"openai {openai.__version__}"}
        return (lambda text: client.responses.input_tokens.count(
            model=cfg["model_identifier"], input=text).input_tokens), meta

    if model == "claude":
        cfg = load_config("claude_token_counter.json")
        load_secret(args.anthropic_env, "ANTHROPIC_API_KEY")
        import anthropic
        client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
        meta = {"tokenizer_or_counting_mechanism": cfg["mechanism"],
                "model_identifier": cfg["model_identifier"],
                "tokenizer_revision": cfg["revision"],
                "library_or_api_version": f"anthropic {anthropic.__version__}"}
        return (lambda text: client.messages.count_tokens(
            model=cfg["model_identifier"],
            messages=[{"role": "user", "content": text}]).input_tokens), meta

    raise ValueError(model)


def measure(counter, text, model):
    """Count with bounded retry.  Local tokenizers are not retried."""
    attempts = MAX_ATTEMPTS if model in API_MODELS else 1
    last = None
    for attempt in range(attempts):
        try:
            value = counter(text)
            if not isinstance(value, int) or value <= 0:
                raise RuntimeError(f"non-positive count {value!r}")
            return value, None
        except Exception as exc:                              # noqa: BLE001
            last = f"{type(exc).__name__}: {exc}"
            if attempt < attempts - 1:
                time.sleep(BACKOFF_SECONDS[min(attempt, len(BACKOFF_SECONDS) - 1)])
    return None, last


def load_checkpoint(units_by_key):
    """Reuse a measurement only if its key exists AND the source digest still matches."""
    done = {}
    if not CHECKPOINT.exists():
        return done
    for line in CHECKPOINT.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        key = (row["task_id"], row["ablation_variant"], row["model_family"])
        unit = units_by_key.get((row["task_id"], row["ablation_variant"]))
        if unit is None:
            continue
        if row.get("ablated_sha256") != unit["ablated_sha256"]:
            continue
        if not row.get("count_success") or not row.get("ablated_token_count"):
            continue
        done[key] = row
    return done


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", choices=MODELS + ["all"], required=True)
    parser.add_argument("--pilot", type=int, default=0,
                        help="measure only N units spread across categories")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--anthropic-env", default=(
        "<SERVER_ROOT>/dataset/configs/secrets/claude.env"))
    parser.add_argument("--openai-env", default=(
        "<SERVER_ROOT>/dataset/configs/secrets/gpt.env"))
    args = parser.parse_args()

    started = datetime.now(timezone.utc).isoformat()
    units = load_units()
    units_by_key = {(u["task_id"], u["ablation_variant"]): u for u in units}
    print(f"input verified: {len(units)} variants, digests match the manifests", flush=True)

    if args.pilot:
        # Round-robin across categories so a small pilot still touches all 11,
        # rather than filling the first categories and never reaching the last.
        by_variant = {}
        for unit in units:
            by_variant.setdefault(unit["ablation_variant"], []).append(unit)
        picked, depth = [], 0
        while len(picked) < args.pilot and depth < EXPECTED_TASKS:
            for _, _, variant in CATEGORIES:
                if len(picked) >= args.pilot:
                    break
                bucket = by_variant[variant]
                if depth < len(bucket):
                    picked.append(bucket[depth])
            depth += 1
        units = picked
        print(f"pilot: {len(units)} units across "
              f"{len({u['ablation_variant'] for u in units})} categories", flush=True)

    targets = MODELS if args.model == "all" else [args.model]
    done = {} if args.force else load_checkpoint(units_by_key)
    print(f"checkpoint: {len(done)} valid measurements reusable", flush=True)

    measured = skipped = failed = 0
    for model in targets:
        counter, meta = build_counter(model, args)
        print(f"--- {model}: {meta['tokenizer_or_counting_mechanism']}", flush=True)
        for index, unit in enumerate(units, 1):
            key = (unit["task_id"], unit["ablation_variant"], model)
            if key in done:
                skipped += 1
                continue
            value, error = measure(counter, unit["text"], model)
            row = {k: v for k, v in unit.items() if k != "text"}
            row.update({
                "model_family": model,
                **meta,
                "ablated_token_count": value,
                "count_success": value is not None,
                "count_error": error,
                "measured_at": datetime.now(timezone.utc).isoformat(),
            })
            append_verified(CHECKPOINT, row)
            if value is None:
                append_verified(FAILURES, row)
                failed += 1
                print(f"    FAIL {unit['ablation_variant']}/{unit['task_id']}: {error}",
                      flush=True)
            else:
                measured += 1
                if index % 100 == 0 or index == len(units):
                    print(f"    [{index}/{len(units)}] {model} ok", flush=True)

    expected = len(units) * len(targets)
    complete = measured + skipped
    print()
    print("=" * 70)
    print(f"run started (UTC) : {started}")
    print(f"models            : {', '.join(targets)}")
    print(f"units             : {len(units)}")
    print(f"expected          : {expected}")
    print(f"measured now      : {measured}")
    print(f"reused checkpoint : {skipped}")
    print(f"failed            : {failed}")
    print(f"complete          : {complete} / {expected}")
    print("model generations executed = false | benchmark programs executed = false")
    print("tests executed = false | evaluators executed = false")
    print("RESULT:", "COMPLETE" if complete == expected and failed == 0 else "INCOMPLETE")
    print("=" * 70)
    return 0 if (complete == expected and failed == 0) else 1


if __name__ == "__main__":
    sys.exit(main())
