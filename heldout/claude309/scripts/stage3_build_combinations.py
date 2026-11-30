#!/usr/bin/env python3
# PORTED 2026-11-29 for heldout_claude309_v1 (held-out validation, claude: H=214 problems of the own solved set outside the common 95) from <SERVER_ROOT>/empirical_bench_claude309_v1/scripts/stage3_build_combinations.py; substitutions in PORT_LOG.json.
# PORTED 2026-11-21 for heldout_claude309_v1 (per-model empirical validation, claude N=309) from <SERVER_ROOT>/empirical_bench95_v1/scripts/stage3_build_combinations.py; substitutions in PORT_LOG.json.
"""STAGE 3 -- materialise the distinct combined-category datasets selected by the 240 configurations of
Section 3 (all four models) on the 214 held-out tasks of the 309-task per-model kit.
LINEAGE  derived: empirical_qwen_final91_grid3_v1/scripts/stage3_build_combinations.py (91-task, Qwen only);
changes: kit solved_kit_bench_claude309, single-category reference ablation_dataset_bench_claude309, N_TASKS = 309,
subsets = union over the four models, manifest names <subset>_manifest_heldout_claude309.jsonl, subset ids 'sub-04-07-09'
(hyphens, so category selectors never match a prefix of another subset). Construction logic =
combination_ownership_bench95 (Option A composition on the frozen bench95 ownership engine), unchanged.
Each variant is built INDEPENDENTLY from the ORIGINAL baseline visible program. Nothing outside NEW is written.
No model is called, no program executed. The baseline is not regenerated."""
import csv, hashlib, json, os, sys
from datetime import datetime, timezone
from pathlib import Path
C = Path("<SERVER_ROOT>")
COMMON95 = {json.loads(l)["task_id"] for l in (C / "common_solved_kit_bench95/dataset/manifest.jsonl").read_text().splitlines() if l.strip()}  # excluded: held-out tasks only
KIT = C / "solved_kit_bench_claude309"; AB = C / "ablation_dataset_bench_claude309"; NEW = C / "heldout_claude309_v1"
sys.path.insert(0, str(NEW / "scripts")); sys.dont_write_bytecode = True
import combination_ownership_bench95 as CO
MARKER = "Python program:\n```python\n"; SUFFIX = "\n```\n"
VISIBLE_FILENAME = "visible_code_ablated.py"; PROMPT_FILENAME = "prompt.txt"
N_TASKS = 214; EXPERIMENT = "heldout_claude309_v1"; EVALUATION_TARGET = "original benchmark masked.py"
VARIANT_DIR = {1: "no_import_statements", 2: "no_global_declarations", 3: "no_function_class_signatures", 4: "no_conditional_headers", 5: "no_loop_headers",
               6: "no_io_statements", 7: "no_return_control_transfer", 8: "no_assignment_expression_operations", 9: "no_comments", 10: "no_blank_lines", 11: "no_whitespace_formatting"}
def sha(t): return hashlib.sha256(t.encode("utf-8")).hexdigest()
def write_verified(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f: f.write(text); f.flush(); os.fsync(f.fileno())
    if path.read_text(encoding="utf-8") != text: raise RuntimeError("read-back mismatch %s" % path)
    return sha(text)
def main():
    rows = list(csv.DictReader((NEW / "selection/unique_combinations.csv").open()))
    subsets = [(r["subset_id"], [int(x) for x in r["categories"].split("+")], r) for r in rows]
    assert all(r["subset_id"] == "sub-" + r["categories"].replace("+", "-") for r in rows)
    print("unique combinations to build: %d" % len(subsets))
    man = [json.loads(l) for l in (KIT / "dataset/manifest.jsonl").read_text().splitlines() if l.strip()]
    kit_by_task = {r["task_id"]: r for r in man}; task_ids = [r["task_id"] for r in man if r["task_id"] not in COMMON95]; assert len(task_ids) == N_TASKS and len(COMMON95) == 95
    base = {}
    for tid in task_ids:
        ppath = KIT / "prompts" / tid / "prompt.txt"; prompt = ppath.read_text(encoding="utf-8")
        assert prompt.count(MARKER) == 1 and prompt.endswith(SUFFIX), tid
        i = prompt.index(MARKER) + len(MARKER); j = prompt.rindex(SUFFIX); visible = prompt[i:j]
        _an, own = CO.compute_ownership(visible)
        base[tid] = dict(prompt=prompt, prefix=prompt[:i], suffix=prompt[j:], visible=visible, own=own, prompt_path=ppath,
                         prefix_sha=sha(prompt[:i]), suffix_sha=sha(prompt[j:]), visible_sha=sha(visible), full_sha=sha(prompt))
    print("baseline tasks loaded: %d" % len(base))
    classes = ["masked.py", "tests.json", "description.json", "ground_truth.py", "original.py", "metadata.json"]
    def class_fp(fn):
        h = hashlib.sha256()
        for tid in task_ids:
            p = KIT / "dataset/tasks" / tid / fn; h.update(p.read_bytes() if p.exists() else b"<absent>")
        return h.hexdigest()
    def src_fingerprint():
        h = hashlib.sha256()
        for fn in classes: h.update(class_fp(fn).encode())
        for tid in task_ids: h.update((KIT / "prompts" / tid / "prompt.txt").read_bytes())
        return h.hexdigest()
    fp_before = src_fingerprint(); cfp_before = {fn: class_fp(fn) for fn in classes}
    fail = []
    def require(c, m):
        if not c:
            fail.append(m)
            if len(fail) <= 30: print("  [FAIL]", m)
    ALL = list(range(1, 12)); per_subset = []
    for subset_id, cats, prow in subsets:
        ds_dir = NEW / "datasets" / subset_id; man_rows = []
        stats_sum = dict(top_level_edits=0, nested_edits=0, nested_into_preserved=0, nested_into_destroyed=0)
        bytes_before = bytes_after = 0; unsel_total, unsel_collateral = {}, {}; masks_ok = 0
        for tid in task_ids:
            b = base[tid]
            out, composed, st = CO.transform_combination(b["visible"], b["own"], cats)
            out_rev, _, _ = CO.transform_combination(b["visible"], b["own"], list(reversed(cats)))
            rot = cats[1:] + cats[:1]; out_rot, _, _ = CO.transform_combination(b["visible"], b["own"], rot)
            require(out == out_rev, "%s %s: order dependence (reversed)" % (subset_id, tid)); require(out == out_rot, "%s %s: order dependence (rotated)" % (subset_id, tid))
            ok, removed, expected = CO.audit_removed_spans(b["visible"], b["own"], cats, composed)
            require(ok, "%s %s: removed-span invariant" % (subset_id, tid))
            sel = set(cats); rem_iv = sorted(removed)
            def _covered(s0, e0): return any(rs <= s0 and e0 <= re for rs, re in rem_iv)
            for c in ALL:
                if c in sel: continue
                for (s0, e0, _r) in b["own"][c]["edits"]:
                    if e0 <= s0: continue
                    unsel_total[c] = unsel_total.get(c, 0) + 1
                    if _covered(s0, e0): unsel_collateral[c] = unsel_collateral.get(c, 0) + 1
            n_mask = out.count("[MASK]"); require(n_mask == 1, "%s %s: mask count %d" % (subset_id, tid, n_mask))
            if n_mask == 1: masks_ok += 1
            new_prompt = b["prefix"] + out + b["suffix"]
            require(sha(new_prompt[:len(b["prefix"])]) == b["prefix_sha"], "%s %s: prompt prefix" % (subset_id, tid))
            require(sha(new_prompt[len(new_prompt) - len(b["suffix"]):]) == b["suffix_sha"], "%s %s: prompt suffix" % (subset_id, tid))
            code_sha = write_verified(ds_dir / tid / VISIBLE_FILENAME, out); prompt_sha = write_verified(ds_dir / tid / PROMPT_FILENAME, new_prompt)
            bytes_before += len(b["visible"]); bytes_after += len(out)
            for k in stats_sum: stats_sum[k] += st[k]
            kt = kit_by_task[tid]; tr = KIT / "dataset/tasks" / tid; masked_abs = tr / "masked.py"; tests_abs = tr / "tests.json"
            require(masked_abs.exists(), "%s %s: missing evaluation target" % (subset_id, tid))
            require(NEW not in masked_abs.parents, "%s %s: eval target inside experiment root" % (subset_id, tid))
            man_rows.append(dict(task_id=tid, problem_id=kt["problem_id"], node_type=kt["node_type"], parent_node_type=kt.get("parent_node_type"),
                mask_position_bin=kt["mask_position_bin"], subset_id=subset_id, ablation_variant=subset_id, ablation_category_number=None,
                ablation_category_removed="+".join(CO.CATEGORY_NAME[c] for c in cats), combination_categories=[int(c) for c in cats],
                combination_category_names=[CO.CATEGORY_NAME[c] for c in cats], combination_size=len(cats), ablation_dataset_size=N_TASKS, experiment=EXPERIMENT,
                source_manifest=str(KIT / "dataset/manifest.jsonl"), original_prompt_path=str(b["prompt_path"]), final_prompt_path=str(ds_dir / tid / PROMPT_FILENAME),
                baseline_visible_code_path=str(masked_abs), ablated_visible_code_path=str(ds_dir / tid / VISIBLE_FILENAME),
                baseline_full_prompt_sha256=b["full_sha"], baseline_prompt_prefix_sha256=b["prefix_sha"], baseline_prompt_suffix_sha256=b["suffix_sha"],
                baseline_visible_code_sha256=b["visible_sha"], ablated_visible_code_sha256=code_sha, ablated_full_prompt_sha256=prompt_sha,
                prompt_version=kt.get("prompt_version"), composition_rule="option_a_inner_reapplied_into_preserved",
                bytes_before=len(b["visible"]), bytes_after=len(out), bytes_removed=len(b["visible"]) - len(out),
                removed_source_char_count=sum(e - s for s, e in removed), top_level_edit_count=st["top_level_edits"], nested_edit_count=st["nested_edits"], mask_count=n_mask,
                source_task_root=str(tr), masked_path_absolute=str(masked_abs), ground_truth_path_absolute=str(tr / "ground_truth.py"), tests_path_absolute=str(tests_abs),
                description_path_absolute=str(tr / "description.json"), metadata_path_absolute=str(tr / "metadata.json"), original_path_absolute=str(tr / "original.py"),
                evaluation_target=EVALUATION_TARGET, ablated_code_is_model_facing_context_only=True, task_program_executed_during_construction=False,
                tests_executed_during_construction=False, model_generation_executed_during_construction=False, baseline_regenerated=False))
        require(len(man_rows) == N_TASKS and {r["task_id"] for r in man_rows} == set(task_ids), "%s: task set" % subset_id)
        mpath = NEW / "manifests" / ("%s_manifest_heldout_claude309.jsonl" % subset_id)
        write_verified(mpath, "\n".join(json.dumps(r) for r in man_rows) + "\n")
        per_subset.append(dict(subset_id=subset_id, categories=prow["categories"], category_names=prow["category_names"], size=len(cats), tasks=N_TASKS, models=prow["models"],
            n_configs=prow["n_configs"], tasks_with_exactly_one_mask=masks_ok, bytes_before=bytes_before, bytes_after=bytes_after, bytes_removed=bytes_before - bytes_after,
            unselected_spans_total=sum(unsel_total.values()), unselected_spans_inside_removed=sum(unsel_collateral.values()), manifest_path=str(mpath), dataset_dir=str(ds_dir), **stats_sum))
        print("  %-26s |S|=%-2d models=%-20s mask_ok=%d bytes %7d -> %7d (-%6d)" % (subset_id, len(cats), prow["models"], masks_ok, bytes_before, bytes_after, bytes_before - bytes_after), flush=True)
    fp_after = src_fingerprint(); cfp_after = {fn: class_fp(fn) for fn in classes}
    require(fp_before == fp_after, "SOURCE BENCHMARK MUTATED during build")
    n1_checked = n1_ok = 0; n1_fail = []
    for c in ALL:
        vdir = AB / "datasets" / ("%02d_%s" % (c, VARIANT_DIR[c]))
        for tid in task_ids:
            p = vdir / tid / VISIBLE_FILENAME; require(p.exists(), "n=1 reference missing %02d %s" % (c, tid))
            if not p.exists(): continue
            got, _, _ = CO.transform_combination(base[tid]["visible"], base[tid]["own"], [c]); n1_checked += 1
            if got == p.read_text(encoding="utf-8"): n1_ok += 1
            else: n1_fail.append("n=1 mismatch cat %02d %s" % (c, tid))
    fail.extend(n1_fail)
    print("\nn=1 parity vs released bench95 single-category datasets: %d/%d" % (n1_ok, n1_checked))
    with (NEW / "selection/physical_build_summary.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(per_subset[0].keys())); w.writeheader(); w.writerows(per_subset)
    meta = dict(experiment=EXPERIMENT, stage="STAGE 3 -- build the selected combination datasets", generated_at=datetime.now(timezone.utc).isoformat(),
                unique_combinations=len(subsets), tasks=N_TASKS, variants=len(subsets) * N_TASKS, composition_rule="Option A (inner edits re-applied into preserved replacement text)",
                combination_module=str(NEW / "scripts/combination_ownership_bench95.py"), ownership_implementation=str(AB / "scripts/bench_claude309_ownership_v2.py"),
                source_benchmark=str(KIT / "dataset"), source_fingerprint_before=fp_before, source_fingerprint_after=fp_after, source_benchmark_unchanged=(fp_before == fp_after),
                benchmark_artefact_class_fingerprints_before=cfp_before, benchmark_artefact_class_fingerprints_after=cfp_after,
                n1_parity_checked=n1_checked, n1_parity_ok=n1_ok, per_subset=per_subset, evaluation_target=EVALUATION_TARGET,
                models_executed=False, tests_executed=False, benchmark_programs_executed=False, baseline_regenerated=False,
                validation_failures=fail[:200], n_failures=len(fail), result="PASS" if not fail else "FAIL")
    (NEW / "audits/stage3_build.json").write_text(json.dumps(meta, indent=2))
    print("variants written : %d" % (len(subsets) * N_TASKS)); print("source benchmark unchanged : %s" % (fp_before == fp_after))
    print("STAGE 3 BUILD: %s  failures: %d" % (meta["result"], len(fail))); sys.exit(0 if not fail else 1)
main()
