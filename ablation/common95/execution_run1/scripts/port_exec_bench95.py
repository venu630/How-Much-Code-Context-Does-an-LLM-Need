#!/usr/bin/env python3
"""Re-root rq1_final91_ablation_execution_v1 (4-family scripts + configs) onto ablation_dataset_bench95 as
rq1_bench95_ablation_execution_v1. Mechanical substitutions (paths, final91 -> bench95, 91 -> 95, 1001 -> 1045,
4004 -> 4180), then the documented adaptations:
  * generate_common_v1: _qwen_adapter from rq1_final91_ablation_execution_v2_nocache and _glm_adapter from
    rq1_final91_ablation_execution_v2_nocache_glm (direct llama-servers, prompt cache off); clients copied verbatim.
  * test-count assumptions (5) in audit_evaluation_integrity_v1 / preflight / analyse -> ak.EXPECTED_TESTS_PER_TASK (200).
  * configs: qwen/glm from the v2_nocache roots, claude/gpt from v1, with dataset/evaluation/ablation/baseline blocks
    pointed at the bench95 kit and the 200-input criterion."""
import difflib, hashlib, json, re, shutil, sys
from pathlib import Path
CCR = Path("<SERVER_ROOT>")
A91 = CCR / "ablation_dataset_final91"; V1 = A91 / "rq1_final91_ablation_execution_v1"; V2 = A91 / "rq1_final91_ablation_execution_v2_nocache"; G2 = A91 / "rq1_final91_ablation_execution_v2_nocache_glm"
A95 = CCR / "ablation_dataset_bench95"; DST = A95 / "rq1_bench95_ablation_execution_v1"
OLD_KIT = CCR / "common_solved_kit_final91"; NEW_KIT = CCR / "common_solved_kit_bench95"; B = CCR / "benchmark_1212_v1"
LITERAL = [(str(A91), str(A95)), (str(OLD_KIT), str(NEW_KIT)), ("rq1_final91_ablation_execution_v2_nocache_glm", "rq1_bench95_ablation_execution_v1"),
           ("rq1_final91_ablation_execution_v2_nocache", "rq1_bench95_ablation_execution_v1"), ("final91", "bench95"), ("4,004", "4,180"), ("5,005", "5,225"), ("10,010", "10,450")]
REGEX = [(re.compile(r"\b91\b"), "95"), (re.compile(r"\b1001\b"), "1045"), (re.compile(r"\b4004\b"), "4180")]
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
def substitute(text):
    counts = {}
    for old, new in LITERAL:
        n = text.count(old)
        if n: counts[old] = n; text = text.replace(old, new)
    for rx, new in REGEX:
        n = len(rx.findall(text))
        if n: counts[rx.pattern] = n; text = rx.sub(new, text)
    return text, counts
def must(text, old, new, label, n=1):
    c = text.count(old)
    if c != n: raise RuntimeError(f"{label}: expected {n} of {old[:70]!r}, found {c}")
    return text.replace(old, new)
def block(text, start, end): return text[text.index(start):text.index(end)]
def main():
    if DST.exists(): raise SystemExit(f"refusing to overwrite {DST}")
    for d in ("scripts", "configs", "generation", "evaluation", "results", "audits", "reports", "logs"): (DST / d).mkdir(parents=True)
    log = {"source": str(V1), "adapters_from": [str(V2), str(G2)], "scripts": [], "configs": [], "adaptations": []}
    header = "# PORTED 2026-11-14 from rq1_final91_ablation_execution_v1/scripts/{name} onto the 95-task bench95 ablation\n# by port_exec_bench95.py; mechanical path/count substitutions plus the adaptations listed in PORT_LOG.json.\n"
    skip = {"port_exec_scripts_final91.py", "patch_preflight_final91.py", "patch_report_writer_final91.py", "run_eval_when_ready_v2.sh"}
    for src in sorted((V1 / "scripts").iterdir()):
        if src.is_dir() or src.suffix not in (".py", ".sh") or src.name in skip: continue
        original = src.read_text(encoding="utf-8"); text, counts = substitute(original); name = src.name.replace("final91", "bench95"); adapt = []
        if src.name == "generate_common_v1.py":
            v2 = (V2 / "scripts/generate_common_v1.py").read_text(encoding="utf-8"); g2 = (G2 / "scripts/generate_common_v1.py").read_text(encoding="utf-8")
            text = text.replace(block(text, "def _qwen_adapter(config, opts):", "def _glm_adapter(config, opts):"), block(v2, "def _qwen_adapter(config, opts):", "def _glm_adapter(config, opts):"))
            text = text.replace(block(text, "def _glm_adapter(config, opts):", "def _claude_adapter(config, opts):"), block(g2, "def _glm_adapter(config, opts):", "def _claude_adapter(config, opts):"))
            assert "llamaserver_client_v2" in text and "llamaserver_client_glm_v2" in text
            adapt.append("_qwen_adapter <- v2_nocache (llamaserver_client_v2, port 11600, cache off); _glm_adapter <- v2_nocache_glm (llamaserver_client_glm_v2, port 11601, cache off)")
        if src.name == "audit_evaluation_integrity_v1.py":
            text = must(text, "if len(details) == 5:", "if len(details) == ak.EXPECTED_TESTS_PER_TASK:", name)
            text = must(text, 'result.get("passed_tests") == result.get("total_tests") == 5', 'result.get("passed_tests") == result.get("total_tests") == ak.EXPECTED_TESTS_PER_TASK', name)
            text = must(text, 'if r.get("passed_tests") == 5\n                          and r.get("total_tests") == 5)', 'if r.get("passed_tests") == ak.EXPECTED_TESTS_PER_TASK\n                          and r.get("total_tests") == ak.EXPECTED_TESTS_PER_TASK)', name)
            text = must(text, 'if not (r.get("passed_tests") == 5 == r.get("total_tests"))', 'if not (r.get("passed_tests") == ak.EXPECTED_TESTS_PER_TASK == r.get("total_tests"))', name)
            adapt.append("test-count 5 -> ak.EXPECTED_TESTS_PER_TASK (200) in four comparisons")
        if src.name == "preflight_final91_ablation_v1.py":
            text = must(text, "if len(tests) == 5:", "if len(tests) == ak.EXPECTED_TESTS_PER_TASK:", name)
            text = text.replace('"exactly five tests"', '"exactly EXPECTED_TESTS_PER_TASK tests"')
            adapt.append("test-count 5 -> ak.EXPECTED_TESTS_PER_TASK (200)")
        if src.name == "analyse_final91_ablation_v1.py":
            text = must(text, "range(1, 6)", "range(1, ak.EXPECTED_TESTS_PER_TASK + 1)", name, n=2)
            text = must(text, "range(6)", "range(ak.EXPECTED_TESTS_PER_TASK + 1)", name)
            adapt.append("per-test outcome columns and pass-count buckets sized by ak.EXPECTED_TESTS_PER_TASK (200)")
        lines = text.split("\n"); at = 1 if lines[0].startswith("#!") else 0; lines.insert(at, header.format(name=src.name).rstrip("\n")); text = "\n".join(lines)
        (DST / "scripts" / name).write_text(text, encoding="utf-8")
        if src.suffix == ".sh": (DST / "scripts" / name).chmod(0o755)
        (DST / "scripts" / f"{name}.port.diff").write_text("\n".join(difflib.unified_diff(original.splitlines(), text.splitlines(), fromfile=str(src), tofile=str(DST / "scripts" / name), lineterm="", n=0)) + "\n", encoding="utf-8")
        log["scripts"].append({"source": src.name, "ported": name, "substitutions": counts, "adaptations": adapt, "source_sha256": sha(src)})
        print(f"{src.name:<44} -> {name:<44} {adapt}")
    for f, root in (("llamaserver_client_v2.py", V2), ("llamaserver_client_glm_v2.py", G2), ("det_check_v2.py", V2)):
        t = (root / "scripts" / f).read_text(encoding="utf-8"); t2, c = substitute(t)
        if f == "det_check_v2.py": t2 = t2.replace("send the 95 whitespace prompts", "send the 95 whitespace prompts")
        (DST / "scripts" / f).write_text(t2, encoding="utf-8"); log["scripts"].append({"source": f"{root.name}/scripts/{f}", "ported": f, "substitutions": c, "verbatim": f.startswith("llamaserver")})
    # configs
    SRC_CFG = {"qwen": V2 / "configs/qwen_final91_ablation.json", "glm": G2 / "configs/glm_final91_ablation.json", "claude": V1 / "configs/claude_final91_ablation.json", "gpt": V1 / "configs/gpt_final91_ablation.json"}
    for fam, src in SRC_CFG.items():
        original = src.read_text(encoding="utf-8"); text, counts = substitute(original); cfg = json.loads(text); changes = [f"text substitutions: {counts}"]
        cfg["experiment"] = "rq1_bench95_ablation_execution_v1"
        cfg["experiment_kind"] = f"single-category context ablation, four models, the 95 problems of the 588-problem differential benchmark that all four models solved; {'direct llama-server with prompt cache disabled' if fam in ('qwen','glm') else 'vendor API'}; verdict = agreement with the original program on all 200 covering inputs"
        d = cfg["dataset"]; d["task_count"] = 95; d["derived_from"] = str(B); d["selection_rule"] = "correct on all 200 covering inputs for all four models (benchmark_1212_v1 judge, 588-problem benchmark)"
        d["tests"] = "200 differential inputs per task, all mask-covering (benchmark_1212_v1 inputs/<pid>/inputs.jsonl), stored as the kit's tests.json"; changes.append("dataset: 95 common-solved tasks of the 588-problem benchmark; 200 differential inputs per task")
        ev = cfg["evaluation"]; ev["tests_per_task"] = 200; ev["task_pass_criterion"] = "200 of 200 inputs: normalised stdout equals the original program's output on every input"
        ev["execution"] = f"subprocess.run(['{B}/venv_prog/bin/python', solution_path]) with stdin piped, PYTHONHASHSEED=0, single-threaded numerical libraries, cwd set to the task output directory (kit scripts/52a run_solution)"
        changes.append("evaluation: 200 differential inputs instead of 5 tests; interpreter venv_prog with fixed hash seed")
        ab = cfg["ablation"]; ab["tasks_per_category"] = 95; ab["expected_variants"] = 1045; ab["expected_generations_this_model"] = 1045
        ab["evaluation_target_rule"] = ab["evaluation_target_rule"].replace("ORIGINAL five tests", "ORIGINAL 200 differential inputs").replace("95-task masked.py", "95-task masked.py")
        ab["baseline_accuracy_on_this_subset"] = "95/95 = 100% for every model on the 588-problem benchmark (reused, not regenerated)"
        kit_cfg = NEW_KIT / "configs" / f"{fam}.json"; cfg["baseline_experiment"] = "common_solved_kit_bench95"; cfg["baseline_config_source"] = str(kit_cfg); cfg["baseline_config_sha256"] = sha(kit_cfg)
        cfg["benchmark_1212_config"] = str(B / "configs" / f"{fam}_1212.json")
        cfg["derived_from_config"] = str(src); cfg["derived_from_config_sha256"] = sha(src)
        cfg["changes_from_final91_execution"] = changes + ["everything else unchanged (decoding parameters, timeout, retry policy, concurrency, extractor, best-variant rule; Qwen/GLM protocol = direct llama-server with prompt cache off as in the no-cache final91 runs and the benchmark_1212_v1 run)"]
        out = DST / "configs" / f"{fam}_bench95_ablation.json"; out.write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        left = [json.dumps(cfg)[max(0, m.start()-40):m.end()+20] for m in re.finditer(r"\b(91|1001|4004|five tests|5 of 5)\b", json.dumps(cfg))]
        log["configs"].append({"source": str(src), "ported": out.name, "changes": changes, "leftovers": left}); print(f"config {fam}: leftovers {len(left)}")
        for l in left[:6]: print("   ", l.replace("\n", " "))
    (DST / "PORT_LOG.json").write_text(json.dumps(log, indent=2) + "\n"); shutil.copy(__file__, DST / "scripts/port_exec_bench95.py")
if __name__ == "__main__": main()
