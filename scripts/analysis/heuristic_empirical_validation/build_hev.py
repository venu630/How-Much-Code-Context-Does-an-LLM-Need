#!/usr/bin/env python3
"""
Heuristic-empirical-validation: materialise the 27 distinct physical combination
datasets for the 40 approved heuristic-table selections (32 model-specific
executions).

Construction logic is REUSED VERBATIM from the validated combination pipeline:
combination_ownership_v1 is imported from its original location and is not
copied, edited or reimplemented. The audits below are the same invariants the
released stage5 builder asserts.

Each variant is built INDEPENDENTLY from the baseline visible program using the
union of the frozen per-category edit plans. Ownership is computed once per task
from the baseline source. Already-ablated files are never re-transformed.

Physical datasets are model-independent (category removal does not depend on the
model); model-specific provenance is carried in selection/ and in Stage 5.

Nothing outside <NEW> is written. No model is called. No benchmark program or
test is executed.
"""
import csv, hashlib, json, os, sys
from datetime import datetime, timezone
from pathlib import Path

DA  = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
KIT = DA / "common_solved_kit"
AB  = DA / "ablation_dataset"
OLD = DA / "qwen_combination_error_calibration"
NEW = DA / "heuristic_empirical_validation_v1"

sys.path.insert(0, str(OLD / "scripts"))
sys.dont_write_bytecode = True
import combination_ownership_v1 as C          # frozen edit-plan / collision logic

MARKER = "Python program:\n```python\n"
SUFFIX = "\n```\n"
VISIBLE_FILENAME = "visible_code_ablated.py"
PROMPT_FILENAME  = "prompt.txt"
N_TASKS = 56

def sha(t): return hashlib.sha256(t.encode("utf-8")).hexdigest()

def write_verified(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text); f.flush(); os.fsync(f.fileno())
    if path.read_text(encoding="utf-8") != text:
        raise RuntimeError("read-back mismatch %s" % path)
    return sha(text)

def main():
    rows = list(csv.DictReader((NEW / "selection/physical_subsets.csv").open()))
    subsets = [(r["subset_id"], [int(x) for x in r["categories"].split("+")], r) for r in rows]
    print("physical subsets: %d" % len(subsets))

    man = [json.loads(l) for l in (KIT/"dataset/manifest.jsonl").read_text().splitlines() if l.strip()]
    kit_by_task = {r["task_id"]: r for r in man}
    task_ids = [r["task_id"] for r in man]
    assert len(task_ids) == N_TASKS, len(task_ids)

    # ---- baseline material, read once; ownership computed from BASELINE only ----
    base = {}
    for tid in task_ids:
        ppath = KIT / "prompts" / tid / "prompt.txt"
        prompt = ppath.read_text(encoding="utf-8")
        i = prompt.index(MARKER) + len(MARKER); j = prompt.rindex(SUFFIX)
        visible = prompt[i:j]
        _an, own = C.compute_ownership(visible)
        base[tid] = dict(prompt=prompt, prefix=prompt[:i], suffix=prompt[j:], visible=visible,
                         own=own, prompt_path=ppath, prefix_sha=sha(prompt[:i]),
                         suffix_sha=sha(prompt[j:]), visible_sha=sha(visible), full_sha=sha(prompt))
    print("baseline tasks loaded: %d" % len(base))

    # source-integrity fingerprint BEFORE building
    def src_fingerprint():
        h = hashlib.sha256()
        for tid in task_ids:
            tr = KIT/"dataset"/"tasks"/tid
            for fn in ("masked.py","tests.json","description.json","ground_truth.py","metadata.json"):
                p = tr/fn
                h.update(fn.encode()); h.update(p.read_bytes() if p.exists() else b"<absent>")
            h.update((KIT/"prompts"/tid/"prompt.txt").read_bytes())
        return h.hexdigest()
    fp_before = src_fingerprint()

    fail = []
    def require(c, m):
        if not c:
            fail.append(m)
            if len(fail) <= 30: print("  [FAIL]", m)

    ALL = list(range(1, 12))
    unsel_total, unsel_collateral = {}, {}
    per_subset = []
    for subset_id, cats, prow in subsets:
        ds_dir = NEW/"datasets"/subset_id
        pr_dir = NEW/"prompts"/subset_id
        man_rows = []
        stats_sum = dict(top_level_edits=0, nested_edits=0,
                         nested_into_preserved=0, nested_into_destroyed=0)
        bytes_before = bytes_after = 0

        for tid in task_ids:
            b = base[tid]
            out, composed, st = C.transform_combination(b["visible"], b["own"], cats)

            # --- order independence: reversed, and a rotation ---
            out_rev,_,_  = C.transform_combination(b["visible"], b["own"], list(reversed(cats)))
            rot = cats[1:]+cats[:1]
            out_rot,_,_  = C.transform_combination(b["visible"], b["own"], rot)
            require(out == out_rev, "%s %s: order dependence (reversed)" % (subset_id, tid))
            require(out == out_rot, "%s %s: order dependence (rotated)" % (subset_id, tid))

            # --- exactly the requested categories removed ---
            ok, removed, expected = C.audit_removed_spans(b["visible"], b["own"], cats, composed)
            require(ok, "%s %s: removed-span invariant" % (subset_id, tid))

            # --- unselected categories: authoritative check is audit_removed_spans
            # above (removed set == exactly the selected plans). Any unselected
            # content lost lies INSIDE a legitimately removed span, which the
            # frozen Option-A rule implies; count it rather than fail on it. ---
            sel = set(cats)
            rem_iv = sorted(removed)
            def _covered(s0, e0):
                return any(rs <= s0 and e0 <= re for rs, re in rem_iv)
            for c in ALL:
                if c in sel: continue
                for (s0, e0, _r) in b["own"][c]["edits"]:
                    if e0 <= s0: continue
                    unsel_total[c] = unsel_total.get(c, 0) + 1
                    if _covered(s0, e0):
                        unsel_collateral[c] = unsel_collateral.get(c, 0) + 1

            require(out.count("[MASK]") == 1, "%s %s: mask count %d" % (subset_id, tid, out.count("[MASK]")))

            new_prompt = b["prefix"] + out + b["suffix"]
            require(sha(new_prompt[:len(b["prefix"])]) == b["prefix_sha"], "%s %s: prompt prefix" % (subset_id, tid))
            require(sha(new_prompt[len(new_prompt)-len(b["suffix"]):]) == b["suffix_sha"], "%s %s: prompt suffix" % (subset_id, tid))

            code_sha   = write_verified(ds_dir/tid/VISIBLE_FILENAME, out)
            prompt_sha = write_verified(pr_dir/tid/PROMPT_FILENAME, new_prompt)

            bytes_before += len(b["visible"]); bytes_after += len(out)
            for k in stats_sum: stats_sum[k] += st[k]

            kt = kit_by_task[tid]; tr = KIT/"dataset"/"tasks"/tid
            masked_abs = tr/"masked.py"; tests_abs = tr/"tests.json"
            require(masked_abs.exists(), "%s %s: missing evaluation target" % (subset_id, tid))
            require(NEW not in masked_abs.parents, "%s %s: eval target inside experiment root" % (subset_id, tid))

            man_rows.append(dict(
                task_id=tid, problem_id=kt["problem_id"], node_type=kt["node_type"],
                mask_position_bin=kt["mask_position_bin"],
                subset_id=subset_id, ablation_variant=subset_id,
                combination_categories=[int(c) for c in cats],
                combination_category_names=[C.CATEGORY_NAME[c] for c in cats],
                combination_size=len(cats), ablation_dataset_size=N_TASKS,
                experiment="heuristic_empirical_validation_v1",
                source_manifest=str(KIT/"dataset/manifest.jsonl"),
                original_prompt_path=str(b["prompt_path"]),
                final_prompt_path=str(pr_dir/tid/PROMPT_FILENAME),
                baseline_visible_code_path=str(masked_abs),
                ablated_visible_code_path=str(ds_dir/tid/VISIBLE_FILENAME),
                baseline_full_prompt_sha256=b["full_sha"],
                baseline_prompt_prefix_sha256=b["prefix_sha"],
                baseline_prompt_suffix_sha256=b["suffix_sha"],
                baseline_visible_code_sha256=b["visible_sha"],
                ablated_visible_code_sha256=code_sha,
                ablated_full_prompt_sha256=prompt_sha,
                prompt_version="common_solved_kit_v1",
                composition_rule="option_a_inner_reapplied_into_preserved",
                bytes_before=len(b["visible"]), bytes_after=len(out),
                bytes_removed=len(b["visible"])-len(out),
                removed_source_char_count=sum(e-s for s,e in removed),
                top_level_edit_count=st["top_level_edits"], nested_edit_count=st["nested_edits"],
                mask_count=out.count("[MASK]"),
                source_task_root=str(tr), masked_path_absolute=str(masked_abs),
                ground_truth_path_absolute=str(tr/"ground_truth.py"),
                tests_path_absolute=str(tests_abs),
                description_path_absolute=str(tr/"description.json"),
                metadata_path_absolute=str(tr/"metadata.json"),
                original_path_absolute=str(tr/"original.py"),
                evaluation_target="original benchmark masked.py",
                ablated_code_is_model_facing_context_only=True,
                task_program_executed_during_construction=False,
                tests_executed_during_construction=False,
                model_generation_executed_during_construction=False,
            ))

        require(len(man_rows)==N_TASKS, "%s: task count %d" % (subset_id, len(man_rows)))
        require(len({r["task_id"] for r in man_rows})==N_TASKS, "%s: duplicate task ids" % subset_id)
        mpath = NEW/"manifests"/("%s_manifest_final56.jsonl" % subset_id)
        write_verified(mpath, "\n".join(json.dumps(r) for r in man_rows)+"\n")

        per_subset.append(dict(
            subset_id=subset_id, categories=prow["categories"], category_names=prow["category_names"],
            size=len(cats), tasks=N_TASKS, owning_models=prow["owning_models"],
            bytes_before=bytes_before, bytes_after=bytes_after,
            bytes_removed=bytes_before-bytes_after,
            manifest_path=str(mpath), dataset_dir=str(ds_dir), prompt_dir=str(pr_dir),
            **stats_sum))
        print("  %-26s |S|=%-2d bytes %7d -> %7d (-%6d)  [%s]" % (
            subset_id, len(cats), bytes_before, bytes_after, bytes_before-bytes_after,
            prow["owning_models"]))

    fp_after = src_fingerprint()
    require(fp_before == fp_after, "SOURCE BENCHMARK MUTATED during build")

    # n=1 sanity: composing a single category must equal the released single-category output
    n1_checked = n1_ok = 0
    for c in range(1, 12):
        vdir = AB/"datasets"/("%02d_%s" % (c, {1:"no_import_statements",2:"no_global_declarations",
            3:"no_function_class_signatures",4:"no_conditional_headers",5:"no_loop_headers",
            6:"no_io_statements",7:"no_return_control_transfer",
            8:"no_assignment_expression_operations",9:"no_comments",10:"no_blank_lines",
            11:"no_whitespace_formatting"}[c]))
        for tid in task_ids[:8]:
            p = vdir/tid/VISIBLE_FILENAME
            if not p.exists(): continue
            b = base[tid]
            got,_,_ = C.transform_combination(b["visible"], b["own"], [c])
            n1_checked += 1
            if got == p.read_text(encoding="utf-8"): n1_ok += 1
            else: fail.append("n=1 mismatch cat %02d %s" % (c, tid))
    print("\nn=1 parity vs released single-category datasets: %d/%d" % (n1_ok, n1_checked))

    cols = list(per_subset[0].keys())
    with (NEW/"selection/physical_build_summary.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(per_subset)

    meta = dict(experiment="heuristic_empirical_validation_v1",
                stage="STAGE 4 -- materialise combination datasets",
                generated_at=datetime.now(timezone.utc).isoformat(),
                physical_subsets=len(subsets), tasks=N_TASKS, variants=len(subsets)*N_TASKS,
                composition_rule="Option A (inner edits re-applied into preserved replacement text)",
                combination_module=str(OLD/"scripts/combination_ownership_v1.py"),
                ownership_implementation=str(AB/"scripts/final56_ownership_v2.py"),
                source_benchmark=str(KIT/"dataset"),
                source_fingerprint_before=fp_before, source_fingerprint_after=fp_after,
                source_benchmark_unchanged=(fp_before==fp_after),
                n1_parity_checked=n1_checked, n1_parity_ok=n1_ok,
                unselected_category_spans_total=unsel_total,
                unselected_category_spans_inside_removed=unsel_collateral,
                evaluation_target="original benchmark masked.py",
                models_executed=False, tests_executed=False, benchmark_programs_executed=False,
                validation_failures=fail[:200], n_failures=len(fail),
                result="PASS" if not fail else "FAIL")
    (NEW/"audits/stage4_build_v1.json").write_text(json.dumps(meta, indent=2))
    print("\nunselected-category spans lying inside removed regions (collateral, by construction):")
    for c in sorted(unsel_total):
        print("   cat %02d: %6d of %6d" % (c, unsel_collateral.get(c,0), unsel_total[c]))
    print("\nvariants written : %d" % (len(subsets)*N_TASKS))
    print("source benchmark unchanged: %s" % (fp_before==fp_after))
    print("STAGE 4 BUILD: %s  failures: %d" % (meta["result"], len(fail)))
    sys.exit(0 if not fail else 1)

main()
