#!/usr/bin/env python3
"""
Build common_solved_kit_bench95_reps: the kit of the 95 problems of the 588-problem differential-testing benchmark
(benchmark_1212_v1, problems with 200 mask-covering inputs) that ALL FOUR models solved (completion agrees with
the original program on all 200 inputs). Layout mirrors common_solved_kit_final91 so the RQ1 category-ablation
pipeline can be re-rooted onto it.

LINEAGE
  derived : ~/port_final91/build_kit_final91.py
  changes :
    1. Source is benchmark_1212_v1 (tasks/, inputs/, generation/, results/judge_<fam>.jsonl), read-only.
    2. tests.json holds the 200 differential inputs of the problem (stdin + expected output of the ORIGINAL
       program, every input executes the masked lines) in the tests-v2 object layout, so the kit evaluator
       (evaluate_variant, normalisation, 8 s limit, best variant) runs unchanged with EXPECTED_TESTS_PER_TASK = 200.
    3. description.json is built from the task's statement.txt (official CodeNet statement, English).
    4. Program execution in the kit scripts uses the benchmark's dedicated interpreter (venv_prog) with
       PYTHONHASHSEED=0 and single-threaded numerical libraries, exactly as the benchmark judge did.
    5. configs/<family>.json: final91 kit configs patched to the benchmark_1212_v1 settings (direct no-cache
       llama-servers on 11600/11601 for Qwen/GLM; 2048 output tokens; 200-input pass criterion).
No model is executed. No benchmark program or test is run.
"""
import base64, hashlib, json, os, re, shutil, sys
from collections import Counter
from pathlib import Path

CCR = Path("<SERVER_ROOT>")
B = CCR / "benchmark_1212_v1"
OLD_KIT = CCR / "common_solved_kit_final91"
NEW_KIT = CCR / "common_solved_kit_bench95_reps"
SECRETS = CCR / "dataset/configs/secrets"
EXPECTED = 95
PROG_PY = str(B / "venv_prog/bin/python")

MODELS = [  # family, title, identifier
    ("qwen", "Qwen3-Coder-Next Q8_0", "qwen3-coder-next:q8_0"),
    ("claude", "Claude Sonnet 4.6", "claude-sonnet-4-6"),
    ("gpt", "GPT-5.4-mini", "gpt-5.4-mini"),
    ("glm", "GLM-4.5-Air Q5_K_M", "MichelRosselli/GLM-4.5-Air:Q5_K_M"),
]
TASK_FILES = ["prompt.txt", "masked.py", "description.json", "tests.json", "ground_truth.py", "original.py", "metadata.json"]
POS = {"first_third": "first", "middle_third": "mid", "last_third": "last"}
PROMPT_VERSION = "final454_codenet_statement_only_v3 template on benchmark_1212_v1 (official CodeNet statement, English; no tests shown)"
MARKER, SUFFIX = "Python program:\n```python\n", "\n```\n"

def sha_file(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def sha_text(t): return hashlib.sha256(t.encode("utf-8")).hexdigest()
def read_jsonl(p): return [json.loads(l) for l in Path(p).read_text(encoding="utf-8").splitlines() if l.strip()]
def write_verified(path, data):
    if isinstance(data, str): data = data.encode("utf-8")
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "wb") as h: h.write(data); h.flush(); os.fsync(h.fileno())
    if path.read_bytes() != data: raise IOError(f"verified write failed: {path}")
    return hashlib.sha256(data).hexdigest()
def write_jsonl(path, rows): return write_verified(path, "".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in rows))
def write_json(path, obj): return write_verified(path, json.dumps(obj, indent=2, ensure_ascii=False) + "\n")
def copy_verified(src, dst):
    dst.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(src, dst)
    if sha_file(src) != sha_file(dst): raise RuntimeError(f"copy digest mismatch {src}")
    return sha_file(dst)
def patch_text(text, replacements, label):
    for old, new, count in replacements:
        n = text.count(old)
        if count is not None and n != count: raise RuntimeError(f"{label}: expected {count} of {old!r}, found {n}")
        text = text.replace(old, new)
    return text

def main():
    if NEW_KIT.exists(): raise SystemExit(f"refusing to overwrite existing kit: {NEW_KIT}")
    # ---- 1. selection: 588-problem benchmark (200 inputs) and correct for all four models
    inputs = {}
    for f in B.glob("inputs/*/summary.json"):
        j = json.loads(f.read_text()); inputs[j["problem_id"]] = j
    bench = sorted(p for p, j in inputs.items() if j.get("status") == "ok" and j.get("kept") == 200)
    if len(bench) != 588: raise RuntimeError(f"benchmark size {len(bench)} != 588")
    judge = {fam: {r["problem_id"]: r for r in read_jsonl(B / "results" / f"judge_{fam}.jsonl")} for fam, _, _ in MODELS}
    solved = {fam: {p for p in bench if judge[fam].get(p, {}).get("correct")} for fam, _, _ in MODELS}
    for fam, title, _ in MODELS: print(f"{title:<24} solved {len(solved[fam])}/588")
    sel_pids = sorted(set.intersection(*solved.values()))
    print(f"\nsolved by all four: {len(sel_pids)}")
    if len(sel_pids) != EXPECTED: raise RuntimeError(f"expected {EXPECTED}, got {len(sel_pids)}")
    bm = {r["problem_id"]: r for r in read_jsonl(B / "manifest.jsonl")}
    selected = [(bm[p]["task_id"], p) for p in sel_pids]
    selected.sort()

    # ---- 2. tasks, tests, descriptions, prompts
    (NEW_KIT / "dataset/tasks").mkdir(parents=True)
    manifest_rows, prompt_rows, verified = [], [], 0
    for tid, pid in selected:
        m = bm[pid]; src_dir = B / "tasks" / tid; dst_dir = NEW_KIT / "dataset/tasks" / tid; dst_dir.mkdir()
        for name in ["prompt.txt", "masked.py", "ground_truth.py", "original.py", "metadata.json"]:
            copy_verified(src_dir / name, dst_dir / name); verified += 1
        statement = (src_dir / "statement.txt").read_text(encoding="utf-8")
        write_json(dst_dir / "description.json", {"task_id": tid, "problem_id": pid, "description_version": "codenet_statement_1212_en",
            "title": m.get("title"), "title_source": m.get("title_source"), "statement_source": m.get("statement_source"),
            "statement_language_original": m.get("statement_language_original"), "statement_text": statement,
            "source": str(src_dir / "statement.txt")})
        tests = []
        for i, l in enumerate((B / "inputs" / pid / "inputs.jsonl").open(encoding="utf-8"), start=1):
            r = json.loads(l); eo = r["expected_output"]
            tests.append({"test_id": f"{tid}_t{i}", "stdin": r["input"], "expected_output": eo,
                "expected_output_b64": base64.b64encode(eo.encode("utf-8")).decode("ascii"), "expected_output_sha256": sha_text(eo),
                "expected_output_bytes": len(eo.encode("utf-8")), "mask_covering": True, "mask_body_lines_executed": r.get("mask_lines_hit"),
                "input_id": r["input_id"], "input_origin": r["origin"], "input_sha256": r["input_sha256"]})
        if len(tests) != 200: raise RuntimeError(f"{tid}: {len(tests)} inputs")
        write_json(dst_dir / "tests.json", {"task_id": tid, "problem_id": pid, "tests_version": "differential_200_mask_covering_v1",
            "test_count": 200, "mask_covering_test_count": 200,
            "expected_output_source": "normalised stdout of original.py on each input (benchmark_1212_v1 inputs stage, venv_prog interpreter, traced mask coverage)",
            "generator_model": "claude-opus-5-5 (Hypothesis strategy + hand-picked examples; see benchmark_1212_v1/strategies/<pid>)",
            "generation_record": str(B / "inputs" / pid / "summary.json"), "tests": tests})
        prompt_dst = NEW_KIT / "prompts" / tid / "prompt.txt"; copy_verified(src_dir / "prompt.txt", prompt_dst); verified += 1
        prompt = prompt_dst.read_text(encoding="utf-8"); masked = (dst_dir / "masked.py").read_text(encoding="utf-8")
        if prompt.count(MARKER) != 1 or not prompt.endswith(SUFFIX): raise RuntimeError(f"{tid}: prompt wrapper differs from the kit template")
        if prompt[prompt.index(MARKER) + len(MARKER):len(prompt) - len(SUFFIX)] != masked.rstrip(): raise RuntimeError(f"{tid}: visible code is not masked.py.rstrip()")
        if masked.count("[MASK]") != 1: raise RuntimeError(f"{tid}: [MASK] count")
        sha = {name: sha_file(dst_dir / name) for name in TASK_FILES}
        row = dict(m); row["sha256"] = sha
        for name in TASK_FILES:
            key = {"prompt.txt": "prompt_path", "masked.py": "masked_path", "description.json": "description_path", "tests.json": "tests_path",
                   "ground_truth.py": "ground_truth_path", "original.py": "original_path", "metadata.json": "metadata_path"}[name]
            row[key] = f"tasks/{tid}/{name}"; row[key.replace("_path", "_sha256")] = sha[name]
        row["tests_version"] = "differential_200_mask_covering_v1"; row["test_count"] = 200; row["mask_covering_test_count"] = 200
        row["source_benchmark"] = str(B); row["source_task_id"] = tid
        row["selection_rule"] = "completion agrees with the original program on all 200 covering inputs, for all four models (benchmark_1212_v1, 588-problem benchmark)"
        row["baseline_evidence"] = {fam: {"model_identifier": ident, "run": "benchmark_1212_v1 judge", "experiment_dir": str(B),
            "agree": judge[fam][pid]["agree"], "n_inputs": judge[fam][pid]["n_inputs"], "correct": judge[fam][pid]["correct"],
            "best_variant": judge[fam][pid]["best_variant"], "raw_completion_path": str(B / "generation" / fam / tid / "raw_completion.txt")}
            for fam, _, ident in MODELS}
        manifest_rows.append(row)
        prompt_rows.append({"task_id": tid, "problem_id": pid, "node_type": m["node_type"], "parent_node_type": m["parent_node_type"],
            "mask_position_bin": POS[m["mask_position_bin"]], "mask_position_bin_original": m["mask_position_bin"], "mask_line_count": m["mask_line_count"],
            "final_prompt_path": str(prompt_dst), "prompt_sha256": sha_text(prompt), "prompt_char_count": len(prompt),
            "prompt_estimated_tokens_chars_div_4": len(prompt) // 4, "prompt_version": PROMPT_VERSION,
            "prompt_source": f"{src_dir}/prompt.txt (byte-identical copy)", "masked_path": str(dst_dir / "masked.py"), "masked_code_sha256": sha["masked.py"],
            "tests_path": str(dst_dir / "tests.json"), "tests_version": "differential_200_mask_covering_v1", "final_test_count": 200,
            "mask_covering_test_count": 200, "description_path": str(dst_dir / "description.json"), "evaluated_model_input_files": [str(prompt_dst)],
            "evaluated_model_sees_tests": False, "evaluated_model_sees_ground_truth": False, "evaluated_model_sees_original": False, "evaluated_model_sees_metadata": False})
    write_jsonl(NEW_KIT / "dataset/manifest.jsonl", manifest_rows); write_jsonl(NEW_KIT / "manifest_with_prompts.jsonl", prompt_rows)
    pilot = []
    for node in ["If", "For", "While"]:
        chosen = set()
        for pos in ["first", "mid", "last"]:
            cands = sorted([r for r in prompt_rows if r["node_type"] == node and r["mask_position_bin"] == pos and r["task_id"] not in chosen], key=lambda r: (r["prompt_char_count"], r["task_id"]))
            if cands and sum(1 for r in pilot if r["node_type"] == node) < 2:
                c = cands[len(cands) // 2]; pilot.append(c); chosen.add(c["task_id"])
    pilot.sort(key=lambda r: r["task_id"]); write_jsonl(NEW_KIT / "manifest_pilot6.jsonl", pilot)

    # ---- 3. baseline generations
    copied_raw = 0
    for fam, _, _ in MODELS:
        for tid, pid in selected:
            src = B / "generation" / fam / tid; dst = NEW_KIT / "baseline_generations" / fam / tid
            copy_verified(src / "raw_completion.txt", dst / "raw_completion.txt"); copy_verified(src / "generation_metadata.json", dst / "generation_metadata.json"); copied_raw += 2

    # ---- 4. configs
    config_changes = {}
    for fam, title, ident in MODELS:
        cfg = json.loads((OLD_KIT / "configs" / f"{fam}.json").read_text(encoding="utf-8")); b12 = json.loads((B / "configs" / f"{fam}_1212.json").read_text(encoding="utf-8"))
        if cfg["model_identifier"] != ident or b12["model_identifier"] != ident: raise RuntimeError(f"{fam}: identifier mismatch")
        changes = ["experiment tag -> common_solved_kit_bench95_reps"]; cfg["experiment"] = "common_solved_kit_bench95_reps"
        if fam in ("qwen", "glm"):
            cfg["api_provider"] = b12["api_provider"]; cfg["api_endpoint"] = b12["api_endpoint"]; cfg["server_environment"] = b12["server_environment"]
            cfg["sampler_settings_transmitted"] = b12.get("sampler_settings_transmitted"); cfg["prompt"]["rendering"] = b12["prompt"].get("rendering")
            changes.append(f"api_endpoint -> {b12['api_endpoint']} (direct llama-server, prompt cache disabled), server_environment/rendering/sampler blocks copied from benchmark_1212_v1/configs/{fam}_1212.json")
        cfg["prompt"]["prompt_version"] = PROMPT_VERSION
        cfg["prompt"]["model_facing_inputs"] = ["prompt.txt (= official CodeNet statement + masked.py), copied from benchmark_1212_v1/tasks"]
        cfg["prompt"]["prompt_source"] = f"{B}/tasks/<task_id>/prompt.txt, copied byte for byte into prompts/<task_id>/prompt.txt"
        changes.append("prompt: benchmark_1212_v1 prompt.txt (same wrapper as final_dataset v3)")
        ev = cfg["evaluation"]; ev["tests_per_task"] = 200; ev["task_pass_criterion"] = "200 of 200 inputs: normalised stdout equals the original program's output on every input"
        ev["execution"] = f"subprocess.run([{PROG_PY}, solution_path]) with stdin piped, PYTHONHASHSEED=0, single-threaded numerical libraries (OMP/OPENBLAS/MKL/NUMBA_NUM_THREADS=1), cwd = task output directory"
        ev["test_source"] = "benchmark_1212_v1 differential inputs: 200 generated inputs per problem that execute the masked lines; expected output = original program"
        changes.append("evaluation: 200 differential inputs per task instead of 5 tests; interpreter venv_prog with fixed hash seed")
        d = cfg["dataset"]; d["task_count"] = EXPECTED; d["derived_from"] = str(B)
        d["selection_rule"] = "correct on all 200 covering inputs for all four models (benchmark_1212_v1 judge, 588-problem benchmark)"
        d["tests"] = "200 differential inputs per task, all mask-covering (benchmark_1212_v1 inputs/<pid>/inputs.jsonl)"
        d["run1_experiments"] = {f: str(B / "generation" / f) for f, _, _ in MODELS}
        changes.append("dataset: 95 tasks from the 588-problem benchmark")
        cfg["derived_from_config"] = str(OLD_KIT / "configs" / f"{fam}.json"); cfg["derived_from_config_sha256"] = sha_file(OLD_KIT / "configs" / f"{fam}.json")
        cfg["benchmark_1212_config"] = str(B / "configs" / f"{fam}_1212.json"); cfg["benchmark_1212_config_sha256"] = sha_file(B / "configs" / f"{fam}_1212.json")
        cfg["changes_from_common_solved_kit_final91"] = changes + ["everything else unchanged (decoding parameters: temperature 0, seed 42, top_k 1, top_p 1, 32768 ctx, 2048 output tokens; timeout, retry policy, concurrency, extractor)"]
        write_verified(NEW_KIT / "configs" / f"{fam}.json", json.dumps(cfg, indent=2, ensure_ascii=False) + "\n"); config_changes[fam] = changes

    # ---- 5. scripts
    (NEW_KIT / "scripts").mkdir()
    omitted = ["build_kit_final91.py", "count_tokens_91_programs.py"]
    patched = {}
    for src in sorted((OLD_KIT / "scripts").glob("*.py")):
        if src.name in omitted: continue
        text = src.read_text(encoding="utf-8")
        if src.name == "common_kit.py":
            text = patch_text(text, [("EXPECTED_TASK_COUNT = 91", "EXPECTED_TASK_COUNT = 95", 1), ("EXPECTED_TESTS_PER_TASK = 5", "EXPECTED_TESTS_PER_TASK = 200", 1),
                ('if config.get("experiment") != "common_solved_kit_final91":', 'if config.get("experiment") != "common_solved_kit_bench95_reps":', 1)], src.name)
            patched[src.name] = "EXPECTED_TASK_COUNT 91->95; EXPECTED_TESTS_PER_TASK 5->200; experiment tag"
        elif src.name == "self_check.py":
            text = patch_text(text, [("reproduce 91/91", "reproduce 95/95", 1), ("five += len(t) == 5", "five += len(t) == cf.EXPECTED_TESTS_PER_TASK", 1),
                ('distinct += len(set(x["input"] for x in t)) == 5', 'distinct += len(set(x["input"] for x in t)) == cf.EXPECTED_TESTS_PER_TASK', 1),
                ("gt += p == 5", "gt += p == cf.EXPECTED_TESTS_PER_TASK", 1), ("if best == 5:", "if best == cf.EXPECTED_TESTS_PER_TASK:", 1),
                ("good += best == 5", "good += best == cf.EXPECTED_TESTS_PER_TASK", 1)], src.name)
            patched[src.name] = "test count 5 -> cf.EXPECTED_TESTS_PER_TASK (200); docstring"
        elif src.name == "52a_extract_gpt54mini_final454.py":
            text = patch_text(text, [('            ["python", str(solution_path)],\n            input=stdin_text,\n            text=True,\n            capture_output=True,\n            timeout=timeout_seconds,\n            cwd=str(solution_path.parent),\n',
                f'            [PROG_PY, str(solution_path)],  # bench95 kit: benchmark interpreter + fixed hash seed (as the benchmark judge)\n            input=stdin_text,\n            text=True,\n            capture_output=True,\n            timeout=timeout_seconds,\n            cwd=str(solution_path.parent),\n            env=PROG_ENV,\n', 1)], src.name)
            text = text.replace("import subprocess\n", 'import os\nimport subprocess\nPROG_PY = os.environ.get("PROG_PYTHON", "' + PROG_PY + '")\nPROG_ENV = {**os.environ, "PYTHONHASHSEED": "0", "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1", "MKL_NUM_THREADS": "1", "NUMBA_NUM_THREADS": "1"}\n', 1)
            if "PROG_ENV" not in text.split("def run_solution")[0]: raise RuntimeError("52a: PROG_ENV not inserted")
            patched[src.name] = "run_solution: interpreter venv_prog (PROG_PYTHON) + PYTHONHASHSEED=0 + single-thread env"
        write_verified(NEW_KIT / "scripts" / src.name, text)
    text = (OLD_KIT / "scripts/count_tokens_91_programs.py").read_text(encoding="utf-8")
    text = patch_text(text, [(str(OLD_KIT), str(NEW_KIT), None), ("EXPECTED_PROGRAMS = 91", f"EXPECTED_PROGRAMS = {EXPECTED}", 1)], "count_tokens")
    text = re.sub(r"\b91\b", "95", text)
    write_verified(NEW_KIT / "scripts/count_tokens_95_programs.py", text); patched["count_tokens_95_programs.py"] = "re-rooted copy of count_tokens_91_programs.py (91->95)"
    shutil.copy2(__file__, NEW_KIT / "scripts/build_kit_bench95.py")

    # ---- 6. provenance + README
    node = Counter(r["node_type"] for r in manifest_rows); pos = Counter(r["mask_position_bin"] for r in manifest_rows)
    k_solved = Counter(sum(1 for f in solved if p in solved[f]) for p in bench)
    write_json(NEW_KIT / "dataset/provenance.json", {"dataset": "common_solved_kit_bench95_reps", "derived_from": str(B), "source_benchmark_size": 588, "task_count": EXPECTED,
        "selection_rule": "a problem is included only if all four models' completions agree with the original program on all 200 covering inputs (benchmark_1212_v1 judge)",
        "selection_evidence": {f: str(B / "results" / f"judge_{f}.jsonl") for f, _, _ in MODELS}, "solved_by_k_models_in_source": {str(k): k_solved.get(k, 0) for k in range(5)},
        "models": [{"family": f, "title": t, "model_identifier": i, "solved_in_source_benchmark": len(solved[f])} for f, t, i in MODELS],
        "prompt_version": PROMPT_VERSION, "tests": "200 differential inputs per task (benchmark_1212_v1), all mask-covering; expected output = original program",
        "files_per_task": TASK_FILES, "files_digest_verified": verified, "baseline_generation_files_copied": copied_raw,
        "node_type_distribution": dict(sorted(node.items())), "mask_position_distribution": dict(sorted(pos.items())), "config_changes_from_final91_kit": config_changes,
        "kit_scripts_omitted": omitted, "kit_scripts_patched": patched, "program_interpreter": PROG_PY,
        "models_executed": False, "task_programs_executed": False, "tests_executed": False})
    write_verified(NEW_KIT / "README.md", f"""# Common-Solved Kit, benchmark_1212_v1 / 588-problem differential benchmark ({EXPECTED} tasks)

Same layout and semantics as ../common_solved_kit_final91, rebuilt on the 588-problem differential-testing benchmark
(benchmark_1212_v1): official CodeNet statement prompts (no tests shown) and 200 generated mask-covering inputs per
task whose expected output is the original program's output. Contains the {EXPECTED} tasks that **all four models solved
(200/200 agreement)**.

Composition: If {node.get('If',0)}, For {node.get('For',0)}, While {node.get('While',0)} ·
first third {pos.get('first_third',0)}, middle {pos.get('middle_third',0)}, last {pos.get('last_third',0)}.

`python scripts/self_check.py` must report {EXPECTED}/{EXPECTED} for every model on baseline_generations/ (200/200 inputs).
Program execution uses {PROG_PY} with PYTHONHASHSEED=0 (kit scripts/52a run_solution).
Model-facing: prompt.txt only. Withheld: ground_truth.py, original.py, tests.json, metadata.json.
""")
    print(f"\nbuilt: {NEW_KIT}\ntasks: {len(selected)}  files verified: {verified}  baseline files: {copied_raw}\nnode: {dict(sorted(node.items()))}  pos: {dict(sorted(pos.items()))}\nsolved-by-k in 588: {dict(sorted(k_solved.items()))}\npilot6: {[r['task_id'] for r in pilot]}")

if __name__ == "__main__":
    main()
