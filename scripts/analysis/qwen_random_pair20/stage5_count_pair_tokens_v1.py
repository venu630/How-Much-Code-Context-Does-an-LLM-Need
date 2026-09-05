#!/usr/bin/env python3
"""
STAGE 5 -- actual Qwen code-token measurement for the 11 sampled pairs.

NEW script. The tokenizer identifier, pinned revision and mechanism are READ
from the frozen token-count config; nothing is chosen here.

    Qwen/Qwen3-Coder-Next AutoTokenizer
    revision a7fbcb5c... (read from the frozen config, not hard-coded)
    add_special_tokens=False, local_files_only=True
    payload: the raw Python source string, nothing else
      -- no chat template, no problem description, no completion instruction,
         no Markdown fence
    nothing is normalised: spaces, tabs, blank lines, comments, line endings,
      the final newline and [MASK] are all counted exactly as materialised.

FOUR MEASUREMENTS, in increasing order of novelty. The first three exist only to
prove the tokenizer here is the same instrument that produced the released
numbers, so the fourth can be trusted.

  1. released baseline basis   tokenize common_solved_kit/dataset/tasks/<t>/masked.py
     -> must reproduce baseline_token_count in the released
        token_counts_v1/results/ablation_token_counts_long.csv for all 56 tasks,
        summing to the released 54976.

  2. released ablated variants tokenize the frozen single-category
     ablation_dataset/datasets/<variant>/<t>/visible_code_ablated.py
     -> must reproduce ablated_token_count for all 11 x 56 = 616 released rows.
        This also yields t_i on the CORRECTED basis independently of Stage 1:
        t_i_corrected = B_corrected - sum_t ablated_tokens(i, t).

  3. corrected baseline basis  tokenize the fenced Python context inside each
     baseline prompt -> must reproduce visible_tokens per task in the previous
     experiment's per-task audit, summing to 54924.

  4. THE NEW MEASUREMENT       tokenize all 616 materialised pair sources
     A_tokens(S) = sum over the 56 tasks
     T_actual(S) = B_corrected - A_tokens(S)
     R_actual(S) = 100 * T_actual(S) / B_corrected

DENOMINATOR. A single verified baseline denominator, B_corrected, is used for
all 11 pairs. It is the PROMPT-VISIBLE basis, because that is the text the model
actually reads; the released masked.py basis inflates every reduction by a
constant 52 tokens. Both are computed and reported.

ADDITIVE DIAGNOSTIC (section 18, diagnostic only)
  T_pred(S) = t_i + t_j        on the corrected basis, from measurement 2
  Delta_T(S) = T_actual(S) - T_pred(S)
  T_pred never substitutes for T_actual anywhere.

No Qwen generation. No benchmark program executed. No test run.
"""
import csv
import json
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
KIT = DA / "common_solved_kit"
AB = DA / "ablation_dataset"
NEW = DA / "qwen_random_pair20"

sys.path.insert(0, str(NEW / "scripts"))
sys.dont_write_bytecode = True

import pair_kit_v1 as pk            # noqa: E402
import pair_ownership_v1 as C       # noqa: E402

TOKCFG = AB / "token_counts_v1/configs/qwen_tokenizer.json"
RELEASED_LONG = AB / "token_counts_v1/results/ablation_token_counts_long.csv"
PERTASK_AUDIT = DA / "qwen_combination_error_calibration/audits/stage5_token_baseline_per_task_v1.csv"

MARKER = "Python program:\n```python\n"
SUFFIX = "\n```\n"
N_TASKS = 56
N_PAIRS = 11


def main():
    problems = []

    def require(cond, msg):
        if not cond:
            problems.append(msg)
            if len(problems) <= 25:
                print("  [FAIL] %s" % msg)

    cfg = json.loads(TOKCFG.read_text())
    from transformers import AutoTokenizer
    import transformers
    tok = AutoTokenizer.from_pretrained(
        cfg["identifier"], revision=cfg["revision"], local_files_only=True)

    def count(text):
        return len(tok.encode(text, add_special_tokens=False))

    print("tokenizer  : %s" % cfg["identifier"])
    print("revision   : %s" % cfg["revision"])
    print("mechanism  : %s" % cfg["mechanism"])
    print("library    : transformers %s" % transformers.__version__)
    print()

    man = [json.loads(l) for l in (KIT / "dataset/manifest.jsonl").read_text().splitlines() if l.strip()]
    task_ids = [r["task_id"] for r in man]
    assert len(task_ids) == N_TASKS

    # ---- 1. released baseline basis (masked.py) ---------------------------
    released_base = {}
    released_abl = defaultdict(dict)
    for r in csv.DictReader(RELEASED_LONG.open()):
        if r["model_family"] != "qwen":
            continue
        released_base[r["task_id"]] = int(r["baseline_token_count"])
        released_abl[int(r["category_number"])][r["task_id"]] = int(r["ablated_token_count"])

    masked_tokens = {t: count((KIT / "dataset/tasks" / t / "masked.py").read_text(encoding="utf-8"))
                     for t in task_ids}
    mismatch1 = [t for t in task_ids if masked_tokens[t] != released_base.get(t)]
    require(not mismatch1, "masked.py token counts differ from released for %d tasks: %s"
            % (len(mismatch1), mismatch1[:5]))
    B_released = sum(masked_tokens.values())
    print("1. released basis (masked.py)        : %d tokens, %d/%d tasks reproduce released counts"
          % (B_released, N_TASKS - len(mismatch1), N_TASKS))

    # ---- 2. released single-category ablated variants ---------------------
    abl_tokens = defaultdict(dict)
    mismatch2 = []
    for num in C.CATEGORY_NUMBERS:
        variant = C.VARIANT_NAME[num]
        for t in task_ids:
            p = AB / "datasets" / variant / t / "visible_code_ablated.py"
            n = count(p.read_text(encoding="utf-8"))
            abl_tokens[num][t] = n
            if n != released_abl[num].get(t):
                mismatch2.append("%s/%s" % (variant, t))
    require(not mismatch2, "released single-category ablated token counts differ for %d files: %s"
            % (len(mismatch2), mismatch2[:5]))
    print("2. released single-category variants : %d/%d files reproduce released counts"
          % (11 * N_TASKS - len(mismatch2), 11 * N_TASKS))

    # ---- 3. corrected baseline basis (prompt-visible) ---------------------
    visible_tokens, visible_text = {}, {}
    for t in task_ids:
        prompt = (KIT / "prompts" / t / "prompt.txt").read_text(encoding="utf-8")
        i = prompt.index(MARKER) + len(MARKER)
        j = prompt.rindex(SUFFIX)
        visible_text[t] = prompt[i:j]
        visible_tokens[t] = count(prompt[i:j])
    B_corrected = sum(visible_tokens.values())

    audit_visible = {r["task_id"]: int(r["visible_tokens"]) for r in csv.DictReader(PERTASK_AUDIT.open())}
    mismatch3 = [t for t in task_ids if visible_tokens[t] != audit_visible.get(t)]
    require(not mismatch3, "prompt-visible token counts differ from the prior audit for %s"
            % mismatch3[:5])
    print("3. corrected basis (prompt-visible)  : %d tokens, %d/%d tasks reproduce the prior audit"
          % (B_corrected, N_TASKS - len(mismatch3), N_TASKS))
    print("   offset released - corrected       : %d (over %d tasks with a non-zero offset)"
          % (B_released - B_corrected,
             sum(1 for t in task_ids if masked_tokens[t] != visible_tokens[t])))

    require(B_corrected == 54924, "corrected baseline is %d, the expected value is 54924" % B_corrected)
    require(B_released == 54976, "released baseline is %d, the expected value is 54976" % B_released)

    # atomic t_i on the corrected basis, measured here rather than inherited
    t_i = {num: B_corrected - sum(abl_tokens[num][t] for t in task_ids) for num in C.CATEGORY_NUMBERS}
    stage1 = {int(r["category_number"]): int(r["t_i_corrected"])
              for r in csv.DictReader((NEW / "source_provenance/qwen_atomic_errors.csv").open())}
    mismatch_ti = [n for n in C.CATEGORY_NUMBERS if t_i[n] != stage1.get(n)]
    require(not mismatch_ti, "recomputed t_i_corrected differs from Stage 1 for categories %s"
            % mismatch_ti)
    print("   t_i (corrected) recomputed        : matches Stage 1 for %d/11 categories"
          % (11 - len(mismatch_ti)))
    print()

    # ---- 4. THE NEW MEASUREMENT: 616 pair sources -------------------------
    sample = pk.sampled_pairs()
    require(len(sample) == N_PAIRS, "sample holds %d pairs" % len(sample))

    long_rows, pair_rows = [], []
    for srow in sample:
        pair_id = srow["pair_id"]
        pk.require_sampled(pair_id)
        key = pk.pair_key(pair_id)
        i, j = pk.pair_categories(pair_id)

        A = 0
        for t in task_ids:
            p = NEW / "datasets" / key / t / "visible_code_ablated.py"
            require(p.exists(), "%s %s: missing materialised source" % (pair_id, t))
            text = p.read_text(encoding="utf-8")
            n = count(text)
            A += n
            b = visible_tokens[t]
            long_rows.append(dict(
                sample_order=int(srow["sample_order"]), pair_id=pair_id, pair_key=key,
                category_i="%02d" % i, category_j="%02d" % j,
                task_id=t,
                baseline_visible_token_count=b,
                pair_ablated_token_count=n,
                tokens_removed=b - n,
                token_reduction_percent=100.0 * (b - n) / b if b else 0.0,
                negative_token_reduction=(n > b),
                baseline_char_count=len(visible_text[t]),
                ablated_char_count=len(text),
                ablated_code_path=str(p),
                tokenizer_identifier=cfg["identifier"],
                tokenizer_revision=cfg["revision"],
                tokenizer_or_counting_mechanism=cfg["mechanism"],
                count_success=True,
            ))

        T_actual = B_corrected - A
        T_pred = t_i[i] + t_i[j]
        pair_rows.append(dict(
            sample_order=int(srow["sample_order"]),
            population_index=int(srow["population_index"]),
            pair_id=pair_id, pair_key=key,
            category_i="%02d" % i, category_j="%02d" % j,
            category_i_name=C.CATEGORY_NAME[i], category_j_name=C.CATEGORY_NAME[j],
            tasks=N_TASKS,
            baseline_qwen_tokens=B_corrected,
            ablated_pair_tokens=A,
            actual_tokens_removed=T_actual,
            actual_token_reduction_pct=100.0 * T_actual / B_corrected,
            t_i_corrected=t_i[i], t_j_corrected=t_i[j],
            predicted_additive_tokens_removed=T_pred,
            predicted_additive_reduction_pct=100.0 * T_pred / B_corrected,
            token_additivity_residual=T_actual - T_pred,
            token_additivity_residual_pct_of_pred=(100.0 * (T_actual - T_pred) / T_pred) if T_pred else "",
            token_additivity_residual_pct_of_baseline=100.0 * (T_actual - T_pred) / B_corrected,
            baseline_tokens_released_basis=B_released,
            tokenizer_identifier=cfg["identifier"],
            tokenizer_revision=cfg["revision"],
        ))
        require(A > 0, "%s: zero ablated tokens" % pair_id)
        require(T_actual >= 0, "%s: negative actual reduction" % pair_id)

    require(len(long_rows) == N_PAIRS * N_TASKS,
            "produced %d per-task rows, expected %d" % (len(long_rows), N_PAIRS * N_TASKS))
    keys = {(r["pair_id"], r["task_id"]) for r in long_rows}
    require(len(keys) == N_PAIRS * N_TASKS, "duplicate (pair_id, task_id) in per-task token rows")

    # ---- write -------------------------------------------------------------
    out_dir = NEW / "token_counts"
    out_dir.mkdir(parents=True, exist_ok=True)
    with (out_dir / "pair_token_counts_long.csv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(long_rows[0].keys()))
        w.writeheader(); w.writerows(long_rows)
    with (out_dir / "pair_token_summary.csv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(pair_rows[0].keys()))
        w.writeheader(); w.writerows(pair_rows)

    atomic_rows = [dict(category_number=n, category_id="%02d" % n, category_name=C.CATEGORY_NAME[n],
                        ablation_variant=C.VARIANT_NAME[n],
                        ablated_tokens=sum(abl_tokens[n][t] for t in task_ids),
                        baseline_tokens_corrected=B_corrected, t_i_corrected=t_i[n],
                        token_reduction_percent_corrected=100.0 * t_i[n] / B_corrected)
                   for n in C.CATEGORY_NUMBERS]
    with (out_dir / "atomic_token_reductions_corrected.csv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(atomic_rows[0].keys()))
        w.writeheader(); w.writerows(atomic_rows)

    with (out_dir / "baseline_token_denominator.csv").open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["task_id", "masked_py_tokens", "prompt_visible_tokens", "offset_tokens",
                    "text_identical"])
        for t in task_ids:
            w.writerow([t, masked_tokens[t], visible_tokens[t],
                        masked_tokens[t] - visible_tokens[t],
                        (KIT / "dataset/tasks" / t / "masked.py").read_text(encoding="utf-8")
                        == visible_text[t]])

    meta = dict(
        experiment="qwen_random_pair20",
        stage="STAGE 5 -- actual Qwen code-token measurement",
        generated_at=datetime.now(timezone.utc).isoformat(),
        tokenizer=dict(cfg, library="transformers %s" % transformers.__version__),
        tokenization_payload="raw Python source string only; no chat template, no description, "
                             "no completion instruction, no Markdown fence",
        normalisation="none; spaces, tabs, blank lines, comments, line endings, final newline "
                      "and [MASK] are all counted as materialised",
        baseline_denominator=dict(
            released_basis="common_solved_kit/dataset/tasks/<task>/masked.py",
            released_total=B_released,
            corrected_basis="fenced Python context inside the baseline prompt",
            corrected_total=B_corrected,
            offset_tokens=B_released - B_corrected,
            tasks_with_nonzero_offset=sum(1 for t in task_ids
                                          if masked_tokens[t] != visible_tokens[t]),
            basis_used_for_all_11_pairs="corrected",
            single_denominator_used_consistently=True),
        instrument_validation=dict(
            released_baseline_counts_reproduced=len(mismatch1) == 0,
            released_single_category_counts_reproduced=len(mismatch2) == 0,
            prior_prompt_visible_audit_reproduced=len(mismatch3) == 0,
            t_i_corrected_matches_stage1=len(mismatch_ti) == 0,
            files_tokenised=N_TASKS + 11 * N_TASKS + N_TASKS + N_PAIRS * N_TASKS),
        atomic_t_i_corrected={("%02d" % n): t_i[n] for n in C.CATEGORY_NUMBERS},
        pairs=N_PAIRS, tasks=N_TASKS, per_task_rows=len(long_rows),
        qwen_executed=False, benchmark_programs_executed=False, tests_executed=False,
        problems=problems, n_problems=len(problems),
        result="PASS" if not problems else "FAIL")
    (NEW / "audits/stage5_token_counts_v1.json").write_text(json.dumps(meta, indent=2) + "\n")

    # ---- report ------------------------------------------------------------
    print("4. NEW MEASUREMENT -- 616 materialised pair sources")
    print()
    hdr = ("ord  pair_id  categories                                          B_tokens  A_tokens"
           "  T_actual  R_actual%   T_pred  delta_T")
    print(hdr); print("-" * len(hdr))
    for r in pair_rows:
        print("%3d  %-7s  %-48s  %8d  %8d  %8d  %9.4f %8d  %+7d"
              % (r["sample_order"], r["pair_id"],
                 "%s+%s" % (r["category_i_name"], r["category_j_name"]),
                 r["baseline_qwen_tokens"], r["ablated_pair_tokens"],
                 r["actual_tokens_removed"], r["actual_token_reduction_pct"],
                 r["predicted_additive_tokens_removed"], r["token_additivity_residual"]))
    print()
    rem = [r["actual_tokens_removed"] for r in pair_rows]
    pct = [r["actual_token_reduction_pct"] for r in pair_rows]
    res = [r["token_additivity_residual"] for r in pair_rows]
    print("actual tokens removed   mean %.4f  min %d  max %d" % (sum(rem) / len(rem), min(rem), max(rem)))
    print("actual reduction %%      mean %.4f  min %.4f  max %.4f" % (sum(pct) / len(pct), min(pct), max(pct)))
    print("additivity residual     mean %.4f  min %d  max %d" % (sum(res) / len(res), min(res), max(res)))
    print()
    print("problems: %d" % len(problems))
    print("STAGE 5: %s" % meta["result"])
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
