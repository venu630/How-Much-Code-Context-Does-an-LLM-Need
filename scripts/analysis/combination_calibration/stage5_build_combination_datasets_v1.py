#!/usr/bin/env python3
"""
STAGE 5 -- materialise approved combination datasets.

Builds, for every approved subset and all 56 tasks:
    <root>/<batch>/datasets/<subset_id>/<task_id>/visible_code_ablated.py
    <root>/<batch>/prompts/<subset_id>/<task_id>/prompt.txt
    <root>/<batch>/manifests/<subset_id>_manifest_final56.jsonl

NO QWEN IS EXECUTED. No benchmark program runs. No test runs. Nothing outside
qwen_combination_error_calibration/ is written.

CONSTRUCTION. Each variant is generated INDEPENDENTLY from the same baseline
visible program, using the union of the frozen per-category edit plans composed
by combination_ownership_v1 (Option A). Ownership is computed once per task from
the baseline source and never recomputed after a transformation. Single-category
outputs are never chained.

PROMPT. The baseline prompt is split at the literal marker and suffix used by
the released single-category builder; only the fenced Python context is
replaced. The wrapper is therefore preserved by construction, and the preflight
below asserts it byte for byte rather than trusting the construction.

EVALUATION TARGET. Manifest rows carry the ORIGINAL benchmark masked.py and
tests.json as absolute paths. visible_code_ablated.py is model-facing context
only and is asserted never to be the evaluation target.

TOKENS. Every materialised variant is counted with the same pinned Qwen
tokenizer used by the released token-count experiment, so the actual combination
reduction can be compared against the additive prediction sum_i t_i.

Writes are fsynced and read back, because /ourdisk has silently dropped buffered
blocks on this project before.
"""
import argparse, csv, hashlib, json, os, sys
from datetime import datetime, timezone
from pathlib import Path

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
KIT = DA / "common_solved_kit"
AB = DA / "ablation_dataset"
TC = AB / "token_counts_v1"
NEW = DA / "qwen_combination_error_calibration"
sys.path.insert(0, str(NEW / "scripts"))
sys.dont_write_bytecode = True

import combination_ownership_v1 as C

MARKER = "Python program:\n```python\n"
SUFFIX = "\n```\n"
VISIBLE_FILENAME = "visible_code_ablated.py"
PROMPT_FILENAME = "prompt.txt"
N_TASKS = 56


def sha256_text(t):
    return hashlib.sha256(t.encode("utf-8")).hexdigest()


def write_verified(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
        f.flush()
        os.fsync(f.fileno())
    back = path.read_text(encoding="utf-8")
    if back != text:
        raise RuntimeError("read-back mismatch for %s" % path)
    return sha256_text(text)


def load_qwen_tokenizer():
    cfg = json.loads((TC / "configs/qwen_tokenizer.json").read_text())
    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained(
        cfg["identifier"], revision=cfg["revision"], local_files_only=True)
    counter = lambda text: len(tok.encode(text, add_special_tokens=False))
    meta = dict(tokenizer_or_counting_mechanism=cfg["mechanism"],
                tokenizer_identifier=cfg["identifier"],
                tokenizer_revision=cfg["revision"])
    return counter, meta, cfg


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--batch", required=True,
                    choices=["calibration", "validation", "empirical_verification"])
    ap.add_argument("--proposal", required=True)
    ap.add_argument("--limit-subsets", type=int, default=None)
    ap.add_argument("--tag", default="", help="suffix for the summary/audit filenames so a "
                                              "later batch never overwrites an earlier one")
    args = ap.parse_args()

    root = NEW / args.batch
    proposal = Path(args.proposal)
    rows = list(csv.DictReader(proposal.open()))
    if args.limit_subsets:
        rows = rows[:args.limit_subsets]
    subsets = [(r["subset_id"], [int(x) for x in r["categories"].split("+")], r) for r in rows]
    print("batch %s | %d subsets | proposal %s" % (args.batch, len(subsets), proposal))

    atomic = {r["category_number"]: r for r in json.loads(
        (NEW / "atomic/qwen_atomic_metrics.json").read_text())}
    t_i = {int(k): v["tokens_removed"] for k, v in
           {r["category_number"]: r for r in json.loads(
               (NEW / "atomic/qwen_atomic_metrics.json").read_text())}.items()}

    counter, tokmeta, tokcfg = load_qwen_tokenizer()
    print("tokenizer: %s rev %s" % (tokmeta["tokenizer_identifier"], tokmeta["tokenizer_revision"]))

    man = [json.loads(l) for l in (KIT / "dataset/manifest.jsonl").read_text().splitlines() if l.strip()]
    kit_by_task = {r["task_id"]: r for r in man}
    task_ids = [r["task_id"] for r in man]
    assert len(task_ids) == N_TASKS

    kitp = [json.loads(l) for l in (KIT / "manifest_with_prompts.jsonl").read_text().splitlines() if l.strip()]
    kitp_by_task = {r["task_id"]: r for r in kitp}

    # ---- baseline material, read once -------------------------------------
    base = {}
    for tid in task_ids:
        ppath = KIT / "prompts" / tid / "prompt.txt"
        prompt = ppath.read_text(encoding="utf-8")
        i = prompt.index(MARKER) + len(MARKER)
        j = prompt.rindex(SUFFIX)
        visible = prompt[i:j]
        _an, own = C.compute_ownership(visible)
        base[tid] = dict(prompt=prompt, prefix=prompt[:i], suffix=prompt[j:], visible=visible,
                         own=own, prompt_path=ppath,
                         prefix_sha=sha256_text(prompt[:i]), suffix_sha=sha256_text(prompt[j:]),
                         visible_sha=sha256_text(visible), full_sha=sha256_text(prompt),
                         baseline_tokens=counter(visible))
    print("baseline visible token total: %d" % sum(b["baseline_tokens"] for b in base.values()))

    fail = []
    def require(c, m):
        if not c:
            fail.append(m)
            if len(fail) <= 25:
                print("  [FAIL]", m)

    per_subset = []
    for subset_id, cats, prow in subsets:
        ds_dir = root / "datasets" / subset_id
        pr_dir = root / "prompts" / subset_id
        man_rows = []
        tot_base = tot_abl = 0
        stats_sum = dict(top_level_edits=0, nested_edits=0,
                         nested_into_preserved=0, nested_into_destroyed=0)

        for tid in task_ids:
            b = base[tid]
            out, composed, st = C.transform_combination(b["visible"], b["own"], cats)
            out2, _c2, _s2 = C.transform_combination(b["visible"], b["own"], list(reversed(cats)))
            require(out == out2, "%s %s: order dependence" % (subset_id, tid))

            ok, removed, expected = C.audit_removed_spans(b["visible"], b["own"], cats, composed)
            require(ok, "%s %s: removed-span invariant violated" % (subset_id, tid))
            require(out.count("[MASK]") == 1, "%s %s: mask count" % (subset_id, tid))

            new_prompt = b["prefix"] + out + b["suffix"]
            require(new_prompt.startswith(b["prefix"]), "%s %s: prompt prefix" % (subset_id, tid))
            require(new_prompt.endswith(b["suffix"]), "%s %s: prompt suffix" % (subset_id, tid))
            require(sha256_text(new_prompt[:len(b["prefix"])]) == b["prefix_sha"],
                    "%s %s: prompt prefix digest" % (subset_id, tid))
            require(sha256_text(new_prompt[len(new_prompt) - len(b["suffix"]):]) == b["suffix_sha"],
                    "%s %s: prompt suffix digest" % (subset_id, tid))

            code_sha = write_verified(ds_dir / tid / VISIBLE_FILENAME, out)
            prompt_sha = write_verified(pr_dir / tid / PROMPT_FILENAME, new_prompt)

            abl_tokens = counter(out)
            tot_base += b["baseline_tokens"]
            tot_abl += abl_tokens
            for k in stats_sum:
                stats_sum[k] += st[k]

            kt = kit_by_task[tid]
            task_root = KIT / "dataset" / "tasks" / tid
            masked_abs = task_root / "masked.py"
            tests_abs = task_root / "tests.json"
            require(masked_abs.exists(), "%s %s: missing evaluation target" % (subset_id, tid))
            require(NEW not in masked_abs.parents,
                    "%s %s: evaluation target inside the new experiment root" % (subset_id, tid))

            man_rows.append(dict(
                task_id=tid, problem_id=kt["problem_id"], node_type=kt["node_type"],
                mask_position_bin=kt["mask_position_bin"],
                subset_id=subset_id,
                ablation_variant=subset_id,
                combination_categories=[int(c) for c in cats],
                combination_category_names=[C.CATEGORY_NAME[c] for c in cats],
                combination_size=len(cats),
                ablation_dataset_size=N_TASKS,
                experiment="qwen_combination_error_calibration",
                batch=args.batch,
                source_manifest=str(KIT / "dataset/manifest.jsonl"),
                original_prompt_path=str(b["prompt_path"]),
                final_prompt_path=str(pr_dir / tid / PROMPT_FILENAME),
                baseline_visible_code_path=str(masked_abs),
                ablated_visible_code_path=str(ds_dir / tid / VISIBLE_FILENAME),
                baseline_full_prompt_sha256=b["full_sha"],
                baseline_prompt_prefix_sha256=b["prefix_sha"],
                baseline_prompt_suffix_sha256=b["suffix_sha"],
                baseline_visible_code_sha256=b["visible_sha"],
                ablated_visible_code_sha256=code_sha,
                ablated_full_prompt_sha256=prompt_sha,
                prompt_version="common_solved_kit_v1",
                composition_rule="option_a_inner_reapplied_into_preserved",
                bytes_before=len(b["visible"]), bytes_after=len(out),
                bytes_removed=len(b["visible"]) - len(out),
                removed_source_char_count=sum(e - s for s, e in removed),
                top_level_edit_count=st["top_level_edits"],
                nested_edit_count=st["nested_edits"],
                mask_count=out.count("[MASK]"),
                baseline_token_count=b["baseline_tokens"],
                ablated_token_count=abl_tokens,
                tokens_removed=b["baseline_tokens"] - abl_tokens,
                tokenizer_identifier=tokmeta["tokenizer_identifier"],
                tokenizer_revision=tokmeta["tokenizer_revision"],
                tokenizer_or_counting_mechanism=tokmeta["tokenizer_or_counting_mechanism"],
                source_task_root=str(task_root),
                masked_path_absolute=str(masked_abs),
                ground_truth_path_absolute=str(task_root / "ground_truth.py"),
                tests_path_absolute=str(tests_abs),
                description_path_absolute=str(task_root / "description.json"),
                metadata_path_absolute=str(task_root / "metadata.json"),
                original_path_absolute=str(task_root / "original.py"),
                evaluation_target="original benchmark masked.py",
                ablated_code_is_model_facing_context_only=True,
                task_program_executed_during_construction=False,
                tests_executed_during_construction=False,
                model_generation_executed_during_construction=False,
            ))

        mpath = root / "manifests" / ("%s_manifest_final56.jsonl" % subset_id)
        mpath.parent.mkdir(parents=True, exist_ok=True)
        write_verified(mpath, "\n".join(json.dumps(r) for r in man_rows) + "\n")

        t_pred = sum(t_i[c] for c in cats)
        t_act = tot_base - tot_abl
        per_subset.append(dict(
            subset_id=subset_id, batch=args.batch,
            categories="+".join("%02d" % c for c in cats),
            category_names="+".join(C.CATEGORY_NAME[c] for c in cats),
            size=len(cats), tasks=N_TASKS,
            baseline_tokens=tot_base, ablated_tokens=tot_abl,
            T_actual_tokens=t_act,
            T_actual_percent=round(100.0 * t_act / tot_base, 6),
            T_pred_tokens=t_pred,
            T_pred_percent=round(100.0 * t_pred / tot_base, 6),
            delta_T_tokens=t_act - t_pred,
            delta_T_percent_of_baseline=round(100.0 * (t_act - t_pred) / tot_base, 6),
            delta_T_relative_to_pred=round(100.0 * (t_act - t_pred) / t_pred, 6) if t_pred else "",
            m_S=float(prow["m_S"]), sum_error_pp=float(prow["sum_error_pp"]), d_S=float(prow["d_S"]),
            manifest_path=str(mpath),
            dataset_dir=str(ds_dir), prompt_dir=str(pr_dir),
            top_level_edits=stats_sum["top_level_edits"],
            nested_edits=stats_sum["nested_edits"],
            nested_into_preserved=stats_sum["nested_into_preserved"],
            nested_into_destroyed=stats_sum["nested_into_destroyed"],
        ))
        print("  %-7s |S|=%-2d  T_act %6d (%6.3f%%)  T_pred %6d (%6.3f%%)  dT %+6d (%+.3f%% of pred)"
              % (subset_id, len(cats), t_act, 100.0 * t_act / tot_base, t_pred,
                 100.0 * t_pred / tot_base, t_act - t_pred,
                 (100.0 * (t_act - t_pred) / t_pred) if t_pred else 0.0))

    cols = list(per_subset[0].keys())
    tag = ("_" + args.tag) if args.tag else ""
    summ = NEW / args.batch / ("qwen_%s_combination_build_summary%s.csv" % (args.batch, tag))
    with summ.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(per_subset)

    meta = dict(experiment="qwen_combination_error_calibration",
                stage="STAGE 5 -- materialise combination datasets",
                batch=args.batch, generated_at=datetime.now(timezone.utc).isoformat(),
                proposal=str(proposal), subsets=len(subsets), tasks=N_TASKS,
                variants=len(subsets) * N_TASKS,
                composition_rule="Option A (inner edits re-applied into preserved replacement text)",
                ownership_implementation=str(AB / "scripts/final56_ownership_v2.py"),
                combination_module=str(NEW / "scripts/combination_ownership_v1.py"),
                tokenizer=tokmeta, tokenizer_config=tokcfg,
                evaluation_target="original benchmark masked.py",
                qwen_executed=False, tests_executed=False, benchmark_programs_executed=False,
                validation_failures=fail[:200], n_failures=len(fail),
                result="PASS" if not fail else "FAIL")
    (NEW / "audits" / ("stage5_build_%s%s_v1.json" % (args.batch, tag))).write_text(json.dumps(meta, indent=2))

    print()
    print("variants written : %d" % (len(subsets) * N_TASKS))
    print("summary          : %s" % summ)
    print("STAGE 5 BUILD (%s): %s  failures: %d" % (args.batch, meta["result"], len(fail)))
    sys.exit(0 if not fail else 1)


if __name__ == "__main__":
    main()
