#!/usr/bin/env python3
"""STAGE 3b (held-out) -- one run manifest per frozen LongCodeZip configuration of this family, in the schema of the stage-3 TMEB manifests,
so the ported drivers run unchanged (final_prompt_path -> datasets/<config>/<tid>/prompt.txt; masked_path_absolute / tests_path_absolute ->
the ORIGINAL kit files). Also selection/lcz_configurations.csv. usage: stage3_lcz_manifests_heldout.py <fam>. Nothing outside the root is written."""
import csv, hashlib, json, os, sys
from pathlib import Path
fam = sys.argv[1]; DS = {"qwen": "qwen205", "claude": "claude309", "gpt": "gpt200", "glm": "glm161"}[fam]
C = Path("<SERVER_ROOT>"); KIT = C / f"solved_kit_bench_{DS}"; NEW = C / f"heldout_{DS}_v1"
MARKER = "Python program:\n```python\n"; SUFFIX = "\n```\n"; VISIBLE_FILENAME = "visible_code_compressed.py"; PROMPT_FILENAME = "prompt.txt"
EXPERIMENT = f"heldout_{DS}_v1"; EVALUATION_TARGET = "original benchmark masked.py"
def sha(t): return hashlib.sha256(t.encode("utf-8")).hexdigest()
def write_verified(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f: f.write(text); f.flush(); os.fsync(f.fileno())
    if path.read_text(encoding="utf-8") != text: raise RuntimeError("read-back mismatch %s" % path)
held = [l.strip() for l in (NEW / "selection/heldout_task_ids.txt").read_text().splitlines() if l.strip()]; N_TASKS = len(held)
cfgs = list(csv.DictReader((NEW / "compression" / f"configurations_{fam}.csv").open())); assert len(cfgs) == 6, cfgs
log = {}
for l in open(NEW / "compression" / f"compression_log_{fam}.jsonl"):
    if l.strip(): d = json.loads(l); log[(d["config"], d["task_id"])] = d
kit = {json.loads(l)["task_id"]: json.loads(l) for l in (KIT / "manifest_with_prompts.jsonl").read_text().splitlines() if l.strip()}
fails = []
def require(c, m):
    if not c:
        fails.append(m)
        if len(fails) <= 30: print("  [FAIL]", m)
per_cfg = []
for cfg in cfgs:
    name = cfg["config"]; ds_dir = NEW / "datasets" / name; rows = []; mask_ok = 0; bb = ba = 0
    for tid in held:
        k = (name, tid); require(k in log, "%s %s: not compressed" % k)
        if k not in log: continue
        d = log[k]; kt = kit[tid]; tr = KIT / "dataset/tasks" / tid
        prompt_path = ds_dir / tid / PROMPT_FILENAME; code_path = ds_dir / tid / VISIBLE_FILENAME
        base_prompt = Path(kt["final_prompt_path"]).read_text(encoding="utf-8")
        i = base_prompt.index(MARKER) + len(MARKER); j = base_prompt.rindex(SUFFIX); prefix, suffix, visible = base_prompt[:i], base_prompt[j:], base_prompt[i:j]
        new_prompt = prompt_path.read_text(encoding="utf-8"); code = code_path.read_text(encoding="utf-8")
        require(sha(new_prompt) == d["compressed_full_prompt_sha256"], "%s %s: prompt sha vs log" % k); require(sha(code) == d["compressed_visible_code_sha256"], "%s %s: code sha vs log" % k)
        require(new_prompt == prefix + code + suffix, "%s %s: prompt != prefix+code+suffix" % k); require(sha(base_prompt) == d["baseline_full_prompt_sha256"], "%s %s: baseline prompt sha" % k)
        n_mask = code.count("[MASK]"); require(n_mask == 1, "%s %s: mask count %d" % (name, tid, n_mask)); mask_ok += (n_mask == 1)
        masked_abs = tr / "masked.py"; tests_abs = tr / "tests.json"
        require(masked_abs.exists() and tests_abs.exists(), "%s %s: missing kit files" % k); require(NEW not in masked_abs.parents, "%s %s: eval target inside experiment root" % k)
        bb += len(visible); ba += len(code)
        rows.append(dict(task_id=tid, problem_id=kt["problem_id"], node_type=kt["node_type"], parent_node_type=kt.get("parent_node_type"), mask_position_bin=kt["mask_position_bin"],
            mask_position_bin_original=kt.get("mask_position_bin_original"), subset_id=name, ablation_variant=name, ablation_category_number=None,
            ablation_category_removed="LongCodeZip rate=%.4f (frozen from the common-95 calibration)" % float(cfg["rate"]), combination_categories=[], combination_category_names=["longcodezip"],
            combination_size=0, ablation_dataset_size=N_TASKS, experiment=EXPERIMENT,
            compressor="LongCodeZip (Shi et al., ASE 2025) compress_code_file, force_keep_pattern=[MASK] patch", lcz_kind="frozen", lcz_requested_rate=float(cfg["rate"]),
            lcz_matched_model=fam, lcz_matched_budget_pp=int(cfg["budget_pp"]), lcz_tmeb_set=cfg["tmeb_set"] or None, lcz_tmeb_measured_reduction=float(cfg["tmeb_measured_reduction"]), lcz_tmeb_beta=cfg["tmeb_beta"],
            lcz_measured_keep_scorer=d["measured_keep_scorer"], lcz_mask_present=d["mask_present"], lcz_mask_reinserted=d["mask_reinserted"],
            lcz_enclosing_headers_kept="%d/%d" % (d["enc_kept"], d["enc_total"]), lcz_compression_seconds=d["compression_seconds"],
            source_manifest=str(KIT / "dataset/manifest.jsonl"), original_prompt_path=kt["final_prompt_path"], final_prompt_path=str(prompt_path),
            baseline_visible_code_path=str(masked_abs), ablated_visible_code_path=str(code_path), baseline_full_prompt_sha256=sha(base_prompt),
            baseline_prompt_prefix_sha256=sha(prefix), baseline_prompt_suffix_sha256=sha(suffix), baseline_visible_code_sha256=sha(visible),
            ablated_visible_code_sha256=sha(code), ablated_full_prompt_sha256=sha(new_prompt), prompt_version=kt.get("prompt_version"),
            composition_rule="longcodezip_compress_code_file(query=task instruction, frozen rate, importance_beta=0.5, knapsack, force_keep_pattern=[MASK]); prompt = kit prefix + compressed code + kit suffix",
            bytes_before=len(visible), bytes_after=len(code), bytes_removed=len(visible) - len(code), mask_count=n_mask, source_task_root=str(tr),
            masked_path_absolute=str(masked_abs), ground_truth_path_absolute=str(tr / "ground_truth.py"), tests_path_absolute=str(tests_abs),
            description_path_absolute=str(tr / "description.json"), metadata_path_absolute=str(tr / "metadata.json"), original_path_absolute=str(tr / "original.py"),
            evaluation_target=EVALUATION_TARGET, ablated_code_is_model_facing_context_only=True, task_program_executed_during_construction=False,
            tests_executed_during_construction=False, model_generation_executed_during_construction=False, baseline_regenerated=False))
    require(len(rows) == N_TASKS, "%s: rows %d" % (name, len(rows)))
    mpath = NEW / "manifests" / ("%s_manifest_heldout_%s.jsonl" % (name, DS)); write_verified(mpath, "\n".join(json.dumps(r) for r in rows) + "\n")
    per_cfg.append(dict(config=name, kind="frozen", rate=float(cfg["rate"]), model=fam, budget_pp=cfg["budget_pp"], tasks=len(rows), mask_ok=mask_ok, bytes_before=bb, bytes_after=ba, manifest_path=str(mpath), dataset_dir=str(ds_dir)))
    print("  %-18s rate=%.4f tasks=%d mask_ok=%d bytes %7d -> %7d" % (name, float(cfg["rate"]), len(rows), mask_ok, bb, ba), flush=True)
with (NEW / "selection/lcz_configurations.csv").open("w", newline="") as f:
    w = csv.writer(f); w.writerow(["family", "config", "kind", "requested_rate", "budget_pp", "tmeb_set", "tmeb_measured_reduction", "tmeb_beta"])
    for c in cfgs: w.writerow([fam, c["config"], "frozen", c["rate"], c["budget_pp"], c["tmeb_set"], c["tmeb_measured_reduction"], c["tmeb_beta"]])
(NEW / "audits/stage3_lcz_manifests.json").write_text(json.dumps(dict(stage="STAGE 3b -- frozen LongCodeZip manifests (held-out)", configurations=per_cfg, n_failures=len(fails), failures=fails[:200], result="PASS" if not fails else "FAIL"), indent=2) + "\n")
print("STAGE3-LCZ", "PASS" if not fails else "FAIL (%d)" % len(fails)); sys.exit(0 if not fails else 1)
