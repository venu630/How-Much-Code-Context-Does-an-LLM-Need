#!/usr/bin/env python3
"""
STAGE 4 -- materialise the 11 sampled pairwise ablation datasets.

LINEAGE
  new     : qwen_random_pair20/scripts/stage4_build_pair_datasets_v1.py
  derived : qwen_combination_error_calibration/scripts/stage5_build_combination_datasets_v1.py
  status  : the composition engine is NOT reimplemented. pair_ownership_v1 (a
            byte-identical copy of the validated combination_ownership_v1) is
            imported, and it in turn imports the FROZEN
            ablation_dataset/scripts/final56_ownership_v2.py. compute_ownership,
            apply_edits, normalise, subtract and intersect are the released
            functions, unmodified.

  changes vs stage5_build_combination_datasets_v1:
    1. Input is the FROZEN Stage 3 sample manifest, not a free-form proposal CSV.
       Its SHA-256 is verified against the Stage 3 record before anything is
       built, and every pair is checked for membership. A pair outside the
       sample cannot be constructed.
    2. The three-batch layout is removed; output is flat under the experiment root.
    3. Inline tokenizer counting is REMOVED. Token measurement is Stage 5 and
       operates on the materialised files, so construction and measurement are
       separable and the stage boundary is real. The manifest therefore carries
       no token columns.
    4. New ENGINE FIDELITY preflight (see below).
    5. New per-task verification that the ORIGINAL benchmark files are untouched:
       original.py and ground_truth.py are re-hashed and compared against the
       sha256 values recorded in the frozen 56-task manifest.
    6. Audit counters are per-pair and per-task rather than per-batch.

  unchanged: the construction rule, the Option A composition semantics, the
             prompt splice, the fsync-and-read-back write, and the evaluation
             target rule.

ENGINE FIDELITY PREFLIGHT
  Before any pair is built, the engine is restricted to ONE category at a time
  and its output is required to equal, byte for byte, the RELEASED frozen
  single-category variant at ablation_dataset/datasets/<variant>/<task>/
  visible_code_ablated.py -- for all 11 categories on all 56 tasks (616
  comparisons). If the pairwise engine reproduces every released single-category
  file exactly, then the per-category edit semantics used to build pairs are
  demonstrably the frozen ones, and the pair results sit on the same basis as
  the atomic e_i they will be compared against. This check is the reason the
  builder can claim "frozen edit plans" rather than merely assert it.

CONSTRUCTION. Each variant is generated INDEPENDENTLY from the same baseline
visible program, using the union of the two frozen per-category edit plans
composed in ONE pass. Ownership is computed once per task from the baseline
source and never recomputed after a transformation. Single-category outputs are
never chained.

NO QWEN IS EXECUTED. No benchmark program runs. No test runs. No token is
counted. Nothing outside qwen_random_pair20/ is written.
"""
import argparse
import csv
import hashlib
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
KIT = DA / "common_solved_kit"
AB = DA / "ablation_dataset"
NEW = DA / "qwen_random_pair20"

sys.path.insert(0, str(NEW / "scripts"))
sys.dont_write_bytecode = True

import pair_ownership_v1 as C            # noqa: E402  byte-identical validated engine
import pair_kit_v1 as pk                 # noqa: E402

MARKER = "Python program:\n```python\n"
SUFFIX = "\n```\n"
VISIBLE_FILENAME = "visible_code_ablated.py"
PROMPT_FILENAME = "prompt.txt"
N_TASKS = 56
N_PAIRS = 11

SAMPLE_META = NEW / "manifests/random_11_pairs_seed42_metadata.json"


def sha256_text(t):
    return hashlib.sha256(t.encode("utf-8")).hexdigest()


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def write_verified(path, text):
    """fsync and read back -- /ourdisk has silently dropped buffered blocks before."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
        f.flush()
        os.fsync(f.fileno())
    back = path.read_text(encoding="utf-8")
    if back != text:
        raise RuntimeError("read-back mismatch for %s" % path)
    return sha256_text(text)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-fidelity", action="store_true",
                    help="skip the 616-file single-category fidelity preflight (not recommended)")
    args = ap.parse_args()

    config = pk.load_config()
    print("experiment : %s" % config["experiment"])
    print("model      : %s (%s)  -- NOT executed in this stage"
          % (config["model"]["model_identifier"], config["model"]["quantization"]))

    fail = []

    def require(c, m):
        if not c:
            fail.append(m)
            if len(fail) <= 30:
                print("  [FAIL]", m)

    # ---- the frozen sample -------------------------------------------------
    sample_rows = pk.sampled_pairs()
    recorded = json.load(SAMPLE_META.open())["outputs"]["sample_manifest"]["sha256"]
    actual = sha256_file(pk.SAMPLE_MANIFEST)
    if recorded != actual:
        print("STOP: sample manifest changed since Stage 3 (recorded %s, actual %s)"
              % (recorded, actual))
        return 2
    print("sample     : %d pairs, manifest sha256 %s VERIFIED" % (len(sample_rows), actual))
    if len(sample_rows) != N_PAIRS:
        print("STOP: expected %d sampled pairs" % N_PAIRS)
        return 2

    # ---- baseline material, read once --------------------------------------
    man = [json.loads(l) for l in (KIT / "dataset/manifest.jsonl").read_text().splitlines() if l.strip()]
    kit_by_task = {r["task_id"]: r for r in man}
    task_ids = [r["task_id"] for r in man]
    assert len(task_ids) == N_TASKS, "manifest must carry exactly %d tasks" % N_TASKS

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
                         visible_sha=sha256_text(visible), full_sha=sha256_text(prompt))
    print("baseline   : %d tasks, ownership computed from the prompt-visible source" % len(base))

    # ---- ENGINE FIDELITY PREFLIGHT ----------------------------------------
    fidelity = {"compared": 0, "identical": 0, "mismatched": [], "missing": []}
    if not args.skip_fidelity:
        for num, name, variant in [(n, C.CATEGORY_NAME[n], C.VARIANT_NAME[n])
                                   for n in C.CATEGORY_NUMBERS]:
            for tid in task_ids:
                released = AB / "datasets" / variant / tid / VISIBLE_FILENAME
                if not released.exists():
                    fidelity["missing"].append(str(released))
                    continue
                out, _c, _s = C.transform_combination(base[tid]["visible"], base[tid]["own"], [num])
                fidelity["compared"] += 1
                if out == released.read_text(encoding="utf-8"):
                    fidelity["identical"] += 1
                else:
                    fidelity["mismatched"].append("%s/%s" % (variant, tid))
        require(not fidelity["missing"], "released single-category files missing: %d"
                % len(fidelity["missing"]))
        require(not fidelity["mismatched"],
                "engine does not reproduce released single-category output for: %s"
                % fidelity["mismatched"][:5])
        print("fidelity   : %d/%d released single-category variants reproduced byte-for-byte"
              % (fidelity["identical"], fidelity["compared"]))
        if fail:
            print("STOP: engine fidelity preflight failed; refusing to build pairs.")
            return 1

    # ---- build -------------------------------------------------------------
    per_pair = []
    for srow in sample_rows:
        pair_id = srow["pair_id"]
        pk.require_sampled(pair_id)
        cats = pk.pair_categories(pair_id)
        key = pk.pair_key(pair_id)
        require(len(cats) == 2 and cats[0] < cats[1],
                "%s: categories must be two, lower first" % pair_id)

        ds_dir = pk.dataset_dir(pair_id)
        pr_dir = pk.prompt_dir(pair_id)
        man_rows = []
        stats_sum = dict(top_level_edits=0, nested_edits=0,
                         nested_into_preserved=0, nested_into_destroyed=0)
        bytes_before = bytes_after = 0

        for tid in task_ids:
            b = base[tid]

            # composition, built directly from the baseline in one pass
            out, composed, st = C.transform_combination(b["visible"], b["own"], cats)
            out_rev, _c2, _s2 = C.transform_combination(b["visible"], b["own"], list(reversed(cats)))
            require(out == out_rev, "%s %s: order dependence" % (pair_id, tid))

            # exactly the two requested edit plans, nothing more, nothing less
            ok, removed, expected = C.audit_removed_spans(b["visible"], b["own"], cats, composed)
            require(ok, "%s %s: removed-span invariant violated" % (pair_id, tid))

            # no unrequested third category may have been applied: removing any
            # other category's destroyed spans from the expectation must change it
            for other in C.CATEGORY_NUMBERS:
                if other in cats:
                    continue
                other_dest = C.normalise(b["own"][other]["destroyed_spans"])
                if other_dest:
                    overlap = C.intersect(removed, other_dest)
                    require(not overlap,
                            "%s %s: removed text overlaps category %02d, which was not requested"
                            % (pair_id, tid, other))

            require(out.count("[MASK]") == 1, "%s %s: mask count is %d"
                    % (pair_id, tid, out.count("[MASK]")))

            # prompt splice: only the fenced context changes
            new_prompt = b["prefix"] + out + b["suffix"]
            require(new_prompt.startswith(b["prefix"]), "%s %s: prompt prefix" % (pair_id, tid))
            require(new_prompt.endswith(b["suffix"]), "%s %s: prompt suffix" % (pair_id, tid))
            require(sha256_text(new_prompt[:len(b["prefix"])]) == b["prefix_sha"],
                    "%s %s: prompt prefix digest" % (pair_id, tid))
            require(sha256_text(new_prompt[len(new_prompt) - len(b["suffix"]):]) == b["suffix_sha"],
                    "%s %s: prompt suffix digest" % (pair_id, tid))

            code_sha = write_verified(ds_dir / tid / VISIBLE_FILENAME, out)
            prompt_sha = write_verified(pr_dir / tid / PROMPT_FILENAME, new_prompt)

            bytes_before += len(b["visible"])
            bytes_after += len(out)
            for k in stats_sum:
                stats_sum[k] += st[k]

            # ---- the ORIGINAL benchmark files must be untouched -------------
            kt = kit_by_task[tid]
            task_root = KIT / "dataset" / "tasks" / tid
            masked_abs = task_root / "masked.py"
            tests_abs = task_root / "tests.json"
            require(masked_abs.exists(), "%s %s: missing evaluation target" % (pair_id, tid))
            require(NEW not in masked_abs.parents,
                    "%s %s: evaluation target inside the new experiment root" % (pair_id, tid))
            require(sha256_file(task_root / "original.py") == kt["original_sha256"],
                    "%s %s: original.py digest changed" % (pair_id, tid))
            require(sha256_file(task_root / "ground_truth.py") == kt["ground_truth_sha256"],
                    "%s %s: ground_truth.py digest changed" % (pair_id, tid))
            require(masked_abs.read_text(encoding="utf-8").count("[MASK]") == 1,
                    "%s %s: original masked.py mask count" % (pair_id, tid))
            # count the tests through the FROZEN kit loader, not by guessing the schema
            require(len(pk.load_tests(tests_abs)) == pk.EXPECTED_TESTS_PER_TASK,
                    "%s %s: tests.json does not hold %d tests"
                    % (pair_id, tid, pk.EXPECTED_TESTS_PER_TASK))

            man_rows.append(dict(
                task_id=tid, problem_id=kt["problem_id"], node_type=kt["node_type"],
                mask_position_bin=kt["mask_position_bin"],
                pair_id=pair_id, pair_key=key,
                ablation_variant=pair_id,
                sample_order=int(srow["sample_order"]),
                population_index=int(srow["population_index"]),
                pair_categories=[int(c) for c in cats],
                pair_category_names=[C.CATEGORY_NAME[c] for c in cats],
                combination_size=len(cats),
                ablation_dataset_size=N_TASKS,
                experiment="qwen_random_pair20",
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
                built_directly_from_baseline=True,
                sequential_composition_used=False,
                bytes_before=len(b["visible"]), bytes_after=len(out),
                bytes_removed=len(b["visible"]) - len(out),
                removed_source_char_count=sum(e - s for s, e in removed),
                top_level_edit_count=st["top_level_edits"],
                nested_edit_count=st["nested_edits"],
                mask_count=out.count("[MASK]"),
                source_task_root=str(task_root),
                masked_path_absolute=str(masked_abs),
                ground_truth_path_absolute=str(task_root / "ground_truth.py"),
                tests_path_absolute=str(tests_abs),
                description_path_absolute=str(task_root / "description.json"),
                metadata_path_absolute=str(task_root / "metadata.json"),
                original_path_absolute=str(task_root / "original.py"),
                original_sha256=kt["original_sha256"],
                ground_truth_sha256=kt["ground_truth_sha256"],
                evaluation_target="original benchmark masked.py",
                ablated_code_is_model_facing_context_only=True,
                task_program_executed_during_construction=False,
                tests_executed_during_construction=False,
                model_generation_executed_during_construction=False,
                tokens_counted_during_construction=False,
            ))

        mpath = pk.manifest_path(pair_id)
        mpath.parent.mkdir(parents=True, exist_ok=True)
        write_verified(mpath, "\n".join(json.dumps(r) for r in man_rows) + "\n")

        per_pair.append(dict(
            sample_order=int(srow["sample_order"]),
            population_index=int(srow["population_index"]),
            pair_id=pair_id, pair_key=key,
            categories="+".join("%02d" % c for c in cats),
            category_names="+".join(C.CATEGORY_NAME[c] for c in cats),
            size=len(cats), tasks=N_TASKS,
            e_i=float(srow["e_i"]), e_j=float(srow["e_j"]),
            m_S=float(srow["m_S"]), d_S=float(srow["d_S"]),
            bytes_before=bytes_before, bytes_after=bytes_after,
            bytes_removed=bytes_before - bytes_after,
            manifest_path=str(mpath), dataset_dir=str(ds_dir), prompt_dir=str(pr_dir),
            top_level_edits=stats_sum["top_level_edits"],
            nested_edits=stats_sum["nested_edits"],
            nested_into_preserved=stats_sum["nested_into_preserved"],
            nested_into_destroyed=stats_sum["nested_into_destroyed"],
        ))
        print("  %-7s (%s)  variants %2d  bytes %7d -> %7d  (-%6d)  nested %d"
              % (pair_id, key, N_TASKS, bytes_before, bytes_after,
                 bytes_before - bytes_after, stats_sum["nested_edits"]))

    # ---- summary -----------------------------------------------------------
    summ = NEW / "sampled_pairs/qwen_pair_build_summary_v1.csv"
    summ.parent.mkdir(parents=True, exist_ok=True)
    with summ.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(per_pair[0].keys()))
        w.writeheader()
        w.writerows(per_pair)

    meta = dict(
        experiment="qwen_random_pair20",
        stage="STAGE 4 -- materialise the 11 sampled pairwise ablation datasets",
        generated_at=datetime.now(timezone.utc).isoformat(),
        sample_manifest=str(pk.SAMPLE_MANIFEST), sample_manifest_sha256=actual,
        pairs=len(sample_rows), tasks=N_TASKS, variants=len(sample_rows) * N_TASKS,
        expected_variants=N_PAIRS * N_TASKS,
        composition_rule="Option A (inner edits re-applied into preserved replacement text)",
        built_directly_from_baseline=True, sequential_composition_used=False,
        ownership_implementation=str(AB / "scripts/final56_ownership_v2.py"),
        pair_engine=str(NEW / "scripts/pair_ownership_v1.py"),
        engine_fidelity=dict(
            description=("engine restricted to one category must reproduce the released "
                         "frozen single-category variant byte for byte"),
            compared=fidelity["compared"], identical=fidelity["identical"],
            mismatched=fidelity["mismatched"], missing=len(fidelity["missing"]),
            skipped=bool(args.skip_fidelity)),
        evaluation_target="original benchmark masked.py",
        qwen_executed=False, tests_executed=False, benchmark_programs_executed=False,
        tokens_counted=False,
        validation_failures=fail[:200], n_failures=len(fail),
        result="PASS" if not fail else "FAIL")
    (NEW / "audits/stage4_build_pairs_v1.json").write_text(json.dumps(meta, indent=2) + "\n")

    print()
    print("pairs constructed : %d (expected %d)" % (len(sample_rows), N_PAIRS))
    print("variants written  : %d (expected %d)" % (len(sample_rows) * N_TASKS, N_PAIRS * N_TASKS))
    print("summary           : %s" % summ)
    print("STAGE 4 BUILD: %s  failures: %d" % (meta["result"], len(fail)))
    return 0 if not fail else 1


if __name__ == "__main__":
    sys.exit(main())
