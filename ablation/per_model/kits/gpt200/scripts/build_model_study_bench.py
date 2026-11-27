#!/usr/bin/env python3
"""
Per-model category-ablation study on the 588-problem differential benchmark (benchmark_1212_v1).

For one model family this builds, from the validated bench95 pipeline (common_solved_kit_bench95 /
ablation_dataset_bench95 / rq1_bench95_ablation_execution_v1 / token_counts_v1), a self-contained study over EVERY
problem that model solved on the 588 benchmark (Claude 309, Qwen 205, GPT 200, GLM 161):

  solved_kit_bench_<fam><N>/                         kit: the N tasks (200 differential inputs each), that model's benchmark responses
  ablation_dataset_bench_<fam><N>/                   11 category ablations of all N tasks (N x 11 variants)
  ablation_dataset_bench_<fam><N>/rq1_bench_<fam><N>_ablation_execution_v1/   generation/evaluation for that model only
  ablation_dataset_bench_<fam><N>/token_counts_v1/   token pipeline (ported; run separately)

The 95 common tasks are part of every N; their ablated variants are rebuilt by the same deterministic engine and the
responses that rq1_bench95_ablation_execution_v1 already generated for this model under the identical configuration
are SEEDED into the new generation tree (metadata re-pointed, provenance in `reused_from`) when the variant prompt is
byte-identical, so only the N-95 new tasks are generated. Everything else -- ownership engine, audits, configs,
extractor, evaluator, 200-input rule, no-cache servers -- is the bench95 pipeline with the task count substituted and
MODEL_FAMILIES restricted to the one model.

Usage: build_model_study_bench.py --family qwen --n 205 [--stage kit|port|seed|all]
"""
import argparse, base64, hashlib, json, os, re, shutil, sys
from collections import Counter
from pathlib import Path

CCR = Path("<SERVER_ROOT>")
B = CCR / "benchmark_1212_v1"
KIT95 = CCR / "common_solved_kit_bench95"
A95 = CCR / "ablation_dataset_bench95"
E95 = A95 / "rq1_bench95_ablation_execution_v1"
T95 = A95 / "token_counts_v1"
PROG_PY = str(B / "venv_prog/bin/python")
MODELS = {  # family: title, identifier
    "qwen": ("Qwen3-Coder-Next Q8_0", "qwen3-coder-next:q8_0"),
    "claude": ("Claude Sonnet 4.6", "claude-sonnet-4-6"),
    "gpt": ("GPT-5.4-mini", "gpt-5.4-mini"),
    "glm": ("GLM-4.5-Air Q5_K_M", "MichelRosselli/GLM-4.5-Air:Q5_K_M"),
}
TASK_FILES = ["prompt.txt", "masked.py", "description.json", "tests.json", "ground_truth.py", "original.py", "metadata.json"]
KEYS = {"prompt.txt": "prompt_path", "masked.py": "masked_path", "description.json": "description_path", "tests.json": "tests_path",
        "ground_truth.py": "ground_truth_path", "original.py": "original_path", "metadata.json": "metadata_path"}
POS = {"first_third": "first", "middle_third": "mid", "last_third": "last"}
PROMPT_VERSION = "final454_codenet_statement_only_v3 template on benchmark_1212_v1 (official CodeNet statement, English; no tests shown)"
MARKER, SUFFIX = "Python program:\n```python\n", "\n```\n"
SENT = "\x00HIST13OF616\x00"


def sha_file(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def sha_text(t): return hashlib.sha256(t.encode("utf-8")).hexdigest()
def read_jsonl(p): return [json.loads(l) for l in Path(p).read_text(encoding="utf-8").splitlines() if l.strip()]


def write_verified(path, data):
    if isinstance(data, str):
        data = data.encode("utf-8")
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "wb") as h:
        h.write(data); h.flush(); os.fsync(h.fileno())
    if path.read_bytes() != data:
        raise IOError(f"verified write failed: {path}")


def write_jsonl(path, rows): write_verified(path, "".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in rows))
def write_json(path, obj): write_verified(path, json.dumps(obj, indent=2, ensure_ascii=False) + "\n")


def copy_verified(src, dst):
    dst.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(src, dst)
    if sha_file(src) != sha_file(dst):
        raise RuntimeError(f"copy digest mismatch {src}")
    return sha_file(dst)


def patch(text, old, new, label, n=1):
    c = text.count(old)
    if c != n:
        raise RuntimeError(f"{label}: expected {n} of {old[:70]!r}, found {c}")
    return text.replace(old, new)


class Porter:
    """Mechanical substitutions bench95 -> per-model tree, logged."""

    def __init__(self, fam, N, tag, kit, abl, mode):
        self.tag = tag
        lit = [(str(A95), str(abl)), (str(KIT95), str(kit)), ("common_solved_kit_bench95", kit.name),
               ("13 of 616 variants", SENT)]
        if mode == "tokens":
            lit += [("count_tokens_95_programs", f"count_tokens_{N}_programs"), ("bench95", tag), ("4,180", f"{N*44:,}")]
            rx = [(re.compile(r"\b95\b"), str(N)), (re.compile(r"\b1045\b"), str(N * 11)),
                  (re.compile(r"\b4180\b"), str(N * 44)), (re.compile(r"\b380\b"), str(N * 4))]
        else:
            lit += [("bench95", tag), ("5,225", f"{N*55:,}"), ("10,450", f"{N*110:,}"), ("4,180", f"{N*11:,}"),
                    ("4 models x", "1 model x")]
            if mode == "exec":
                lit += [('MODEL_FAMILIES = ["qwen", "claude", "gpt", "glm"]', f'MODEL_FAMILIES = ["{fam}"]  # per-model study'),
                        ('ak.load_config("qwen")', "ak.load_config(ak.MODEL_FAMILIES[0])")]
            rx = [(re.compile(r"\b95\b"), str(N)), (re.compile(r"\b1045\b"), str(N * 11)), (re.compile(r"\b4180\b"), str(N * 11))]
        self.literal, self.regex = lit, rx

    def apply(self, text, extra=()):
        counts = {}
        for old, new in list(self.literal) + list(extra):
            n = text.count(old)
            if n:
                counts[old] = n; text = text.replace(old, new)
        for rx, new in self.regex:
            n = len(rx.findall(text))
            if n:
                counts[rx.pattern] = n; text = rx.sub(new, text)
        return text.replace(SENT, "13 of 616 variants"), counts

    def port_tree(self, src_dir, dst_dir, log, extra_by_name=None, skip=(), note=""):
        dst_dir.mkdir(parents=True, exist_ok=True)
        for src in sorted(src_dir.iterdir()):
            if src.is_dir() or src.suffix not in (".py", ".sh", ".json") or src.name in skip or src.name.startswith("port_") \
                    or src.name.endswith(".port.diff") or src.name == "PORT_LOG.json":
                continue
            original = src.read_text(encoding="utf-8")
            text, counts = self.apply(original, (extra_by_name or {}).get(src.name, ()))
            name = src.name.replace("bench95", self.tag)
            if src.suffix in (".py", ".sh"):
                lines = text.split("\n"); at = 1 if lines[0].startswith("#!") else 0
                lines.insert(at, f"# PER-MODEL STUDY {self.tag}: ported from {src} by build_model_study_bench.py ({note})")
                text = "\n".join(lines)
            else:
                json.loads(text)
            out = dst_dir / name
            write_verified(out, text)
            if src.suffix == ".sh":
                out.chmod(0o755)
            log.append({"source": str(src), "ported": str(out), "substitutions": counts})


def build_kit(fam, N, tag, kit, log):
    title, ident = MODELS[fam]
    inputs = {}
    for f in B.glob("inputs/*/summary.json"):
        j = json.loads(f.read_text()); inputs[j["problem_id"]] = j
    bench = sorted(p for p, j in inputs.items() if j.get("status") == "ok" and j.get("kept") == 200)
    if len(bench) != 588:
        raise RuntimeError(f"benchmark size {len(bench)} != 588")
    judge = {r["problem_id"]: r for r in read_jsonl(B / "results" / f"judge_{fam}.jsonl")}
    sel_pids = sorted(p for p in bench if judge.get(p, {}).get("correct"))
    if len(sel_pids) != N:
        raise RuntimeError(f"{fam}: {len(sel_pids)} solved problems on the 588 benchmark, expected {N}")
    bm = {r["problem_id"]: r for r in read_jsonl(B / "manifest.jsonl")}
    selected = sorted((bm[p]["task_id"], p) for p in sel_pids)
    common95 = {r["task_id"] for r in read_jsonl(KIT95 / "dataset/manifest.jsonl")}
    if not common95 <= {t for t, _ in selected}:
        raise RuntimeError("common-95 set is not a subset of this model's solved set")

    (kit / "dataset/tasks").mkdir(parents=True)
    manifest_rows, prompt_rows, verified = [], [], 0
    for tid, pid in selected:
        m = bm[pid]; src_dir = B / "tasks" / tid; dst_dir = kit / "dataset/tasks" / tid; dst_dir.mkdir()
        for name in ["prompt.txt", "masked.py", "ground_truth.py", "original.py", "metadata.json"]:
            copy_verified(src_dir / name, dst_dir / name); verified += 1
        statement = (src_dir / "statement.txt").read_text(encoding="utf-8")
        write_json(dst_dir / "description.json", {"task_id": tid, "problem_id": pid, "description_version": "codenet_statement_1212_en",
            "title": m.get("title"), "title_source": m.get("title_source"), "statement_source": m.get("statement_source"),
            "statement_language_original": m.get("statement_language_original"), "statement_text": statement, "source": str(src_dir / "statement.txt")})
        tests = []
        for i, l in enumerate((B / "inputs" / pid / "inputs.jsonl").open(encoding="utf-8"), start=1):
            r = json.loads(l); eo = r["expected_output"]
            tests.append({"test_id": f"{tid}_t{i}", "stdin": r["input"], "expected_output": eo,
                "expected_output_b64": base64.b64encode(eo.encode("utf-8")).decode("ascii"), "expected_output_sha256": sha_text(eo),
                "expected_output_bytes": len(eo.encode("utf-8")), "mask_covering": True, "mask_body_lines_executed": r.get("mask_lines_hit"),
                "input_id": r["input_id"], "input_origin": r["origin"], "input_sha256": r["input_sha256"]})
        if len(tests) != 200:
            raise RuntimeError(f"{tid}: {len(tests)} inputs")
        write_json(dst_dir / "tests.json", {"task_id": tid, "problem_id": pid, "tests_version": "differential_200_mask_covering_v1",
            "test_count": 200, "mask_covering_test_count": 200,
            "expected_output_source": "normalised stdout of original.py on each input (benchmark_1212_v1 inputs stage, venv_prog interpreter, traced mask coverage)",
            "generator_model": "claude-opus-5-5 (Hypothesis strategy + hand-picked examples; see benchmark_1212_v1/strategies/<pid>)",
            "generation_record": str(B / "inputs" / pid / "summary.json"), "tests": tests})
        prompt_dst = kit / "prompts" / tid / "prompt.txt"; copy_verified(src_dir / "prompt.txt", prompt_dst); verified += 1
        prompt = prompt_dst.read_text(encoding="utf-8"); masked = (dst_dir / "masked.py").read_text(encoding="utf-8")
        if prompt.count(MARKER) != 1 or not prompt.endswith(SUFFIX):
            raise RuntimeError(f"{tid}: prompt wrapper differs from the kit template")
        if prompt[prompt.index(MARKER) + len(MARKER):len(prompt) - len(SUFFIX)] != masked.rstrip():
            raise RuntimeError(f"{tid}: visible code is not masked.py.rstrip()")
        if masked.count("[MASK]") != 1:
            raise RuntimeError(f"{tid}: [MASK] count")
        if tid in common95:  # the kit copy must be byte-identical to the common-95 kit copy
            for name in TASK_FILES:
                if sha_file(dst_dir / name) != sha_file(KIT95 / "dataset/tasks" / tid / name):
                    raise RuntimeError(f"{tid}/{name}: differs from common_solved_kit_bench95")
        sha = {name: sha_file(dst_dir / name) for name in TASK_FILES}
        row = dict(m); row["sha256"] = sha
        for name in TASK_FILES:
            row[KEYS[name]] = f"tasks/{tid}/{name}"; row[KEYS[name].replace("_path", "_sha256")] = sha[name]
        row["tests_version"] = "differential_200_mask_covering_v1"; row["test_count"] = 200; row["mask_covering_test_count"] = 200
        row["source_benchmark"] = str(B); row["source_task_id"] = tid; row["in_common_solved_95"] = tid in common95
        row["selection_rule"] = f"completion by {title} agrees with the original program on all 200 covering inputs (benchmark_1212_v1 judge, 588-problem benchmark); per-model study"
        j = judge[pid]
        row["baseline_evidence"] = {fam: {"model_identifier": ident, "run": "benchmark_1212_v1 judge", "experiment_dir": str(B),
            "agree": j["agree"], "n_inputs": j["n_inputs"], "correct": j["correct"], "best_variant": j["best_variant"],
            "raw_completion_path": str(B / "generation" / fam / tid / "raw_completion.txt")}}
        manifest_rows.append(row)
        prompt_rows.append({"task_id": tid, "problem_id": pid, "node_type": m["node_type"], "parent_node_type": m["parent_node_type"],
            "mask_position_bin": POS[m["mask_position_bin"]], "mask_position_bin_original": m["mask_position_bin"], "mask_line_count": m["mask_line_count"],
            "final_prompt_path": str(prompt_dst), "prompt_sha256": sha_text(prompt), "prompt_char_count": len(prompt),
            "prompt_estimated_tokens_chars_div_4": len(prompt) // 4, "prompt_version": PROMPT_VERSION,
            "prompt_source": f"{src_dir}/prompt.txt (byte-identical copy)", "masked_path": str(dst_dir / "masked.py"), "masked_code_sha256": sha["masked.py"],
            "tests_path": str(dst_dir / "tests.json"), "tests_version": "differential_200_mask_covering_v1", "final_test_count": 200,
            "mask_covering_test_count": 200, "description_path": str(dst_dir / "description.json"), "in_common_solved_95": tid in common95,
            "evaluated_model_input_files": [str(prompt_dst)], "evaluated_model_sees_tests": False, "evaluated_model_sees_ground_truth": False,
            "evaluated_model_sees_original": False, "evaluated_model_sees_metadata": False})
    write_jsonl(kit / "dataset/manifest.jsonl", manifest_rows); write_jsonl(kit / "manifest_with_prompts.jsonl", prompt_rows)
    pilot = []
    for node in ["If", "For", "While"]:
        for pos in ["first", "mid", "last"]:
            c = sorted([r for r in prompt_rows if r["node_type"] == node and r["mask_position_bin"] == pos and r not in pilot],
                       key=lambda r: (r["prompt_char_count"], r["task_id"]))
            if c and sum(1 for r in pilot if r["node_type"] == node) < 2:
                pilot.append(c[len(c) // 2])
    write_jsonl(kit / "manifest_pilot6.jsonl", sorted(pilot, key=lambda r: r["task_id"]))
    copied = 0
    for tid, pid in selected:
        src = B / "generation" / fam / tid; dst = kit / "baseline_generations" / fam / tid
        copy_verified(src / "raw_completion.txt", dst / "raw_completion.txt"); copy_verified(src / "generation_metadata.json", dst / "generation_metadata.json"); copied += 2
    for f in MODELS:
        cfg = json.loads((KIT95 / "configs" / f"{f}.json").read_text(encoding="utf-8"))
        cfg["experiment"] = kit.name; cfg["dataset"]["task_count"] = N
        cfg["dataset"]["selection_rule"] = f"correct on all 200 covering inputs by {title} (benchmark_1212_v1 judge, 588-problem benchmark); kit used only for the {fam} study"
        cfg["derived_from_config"] = str(KIT95 / "configs" / f"{f}.json"); cfg["derived_from_config_sha256"] = sha_file(KIT95 / "configs" / f"{f}.json")
        cfg["changes_from_common_solved_kit_bench95"] = ["experiment tag", f"task_count 95 -> {N}", "selection rule: single-model solved set"]
        write_verified(kit / "configs" / f"{f}.json", json.dumps(cfg, indent=2, ensure_ascii=False) + "\n")
    (kit / "scripts").mkdir(); patched = {}
    for src in sorted((KIT95 / "scripts").glob("*.py")):
        text = src.read_text(encoding="utf-8"); name = src.name
        if name == "build_kit_bench95.py":
            continue
        if name == "common_kit.py":
            text = patch(text, "EXPECTED_TASK_COUNT = 95", f"EXPECTED_TASK_COUNT = {N}", name)
            text = patch(text, '!= "common_solved_kit_bench95":', f'!= "{kit.name}":', name); patched[name] = f"task count {N}; experiment tag"
        elif name == "self_check.py":
            text = patch(text, 'for key in ["qwen", "claude", "gpt", "glm"]:', f'for key in ["{fam}"]:  # per-model kit', name)
            text = patch(text, "reproduce 95/95", f"reproduce {N}/{N}", name); patched[name] = "single family"
        elif name == "count_tokens_95_programs.py":
            text = patch(text, str(KIT95), str(kit), name, n=text.count(str(KIT95)))
            text = patch(text, "EXPECTED_PROGRAMS = 95", f"EXPECTED_PROGRAMS = {N}", name)
            text = re.sub(r"\b95\b", str(N), text); name = f"count_tokens_{N}_programs.py"; patched[name] = "re-rooted copy"
        else:
            text = text.replace(str(KIT95), str(kit))
        write_verified(kit / "scripts" / name, text)
    shutil.copy2(__file__, kit / "scripts" / "build_model_study_bench.py")
    node = Counter(r["node_type"] for r in manifest_rows); pos = Counter(r["mask_position_bin"] for r in manifest_rows)
    write_json(kit / "dataset/provenance.json", {"dataset": kit.name, "derived_from": str(B), "source_benchmark_size": 588, "task_count": N,
        "model_family": fam, "model_title": title, "model_identifier": ident, "selection_evidence": str(B / "results" / f"judge_{fam}.jsonl"),
        "selection_rule": f"all problems of the 588-problem benchmark whose {title} completion agrees with the original program on all 200 covering inputs",
        "tasks_in_common_solved_95": len(common95), "files_digest_verified": verified, "baseline_generation_files_copied": copied,
        "node_type_distribution": dict(sorted(node.items())), "mask_position_distribution": dict(sorted(pos.items())),
        "prompt_version": PROMPT_VERSION, "tests": "200 differential inputs per task (benchmark_1212_v1), all mask-covering; expected output = original program",
        "derived_from_kit": str(KIT95), "kit_scripts_patched": patched, "program_interpreter": PROG_PY,
        "models_executed": False, "task_programs_executed": False, "tests_executed": False})
    write_verified(kit / "README.md", f"# {kit.name}\n\nThe {N} problems of the 588-problem differential benchmark (benchmark_1212_v1) that {title} solved "
                   f"(200/200 agreement with the original program), with its benchmark responses. Same layout and scripts as ../common_solved_kit_bench95 "
                   f"(the 95 common tasks are included). Composition: If {node.get('If',0)}, For {node.get('For',0)}, While {node.get('While',0)}; "
                   f"first {pos.get('first_third',0)}, middle {pos.get('middle_third',0)}, last {pos.get('last_third',0)}.\n"
                   f"`python scripts/self_check.py` must report {N}/{N} for {fam} (200/200 inputs). Program execution uses {PROG_PY} with PYTHONHASHSEED=0.\n")
    log.append({"kit": str(kit), "tasks": N, "node": dict(node), "pos": dict(pos), "common95": len(common95)})
    print(f"kit built: {kit} ({N} tasks; node {dict(node)}; pos {dict(pos)})")


def port_all(fam, N, tag, kit, abl, exec_root, tok, log):
    title, _ = MODELS[fam]
    # construction scripts
    P = Porter(fam, N, tag, kit, abl, "construction")
    P.port_tree(A95 / "scripts", abl / "scripts", log, note="construction")
    v = abl / "scripts" / f"audit_{tag}_variants_v2.py"; t = v.read_text()
    old = '''            if written_visible == baseline_visible:
                fail("independence: variant identical to baseline")
'''
    new = '''            if written_visible == baseline_visible:
                # per-model study: a category the detector finds present but that owns no
                # character under Option B (e.g. horizontal whitespace only inside protected
                # tokens) yields a variant identical to the baseline. Declared, not failed.
                if ownership[number]["owned_byte_count"] == 0:
                    counters["declared_zero_effect"] += 1
                    zero_effect.append({"task_id": task_id, "variant": variant})
                else:
                    fail("independence: variant identical to baseline")
'''
    t = patch(t, old, new, v.name)
    t = patch(t, "    task_rows, prompt_rows, mutation_rows, failures = [], [], [], []\n",
              "    task_rows, prompt_rows, mutation_rows, failures = [], [], [], []\n    zero_effect = []\n", v.name)
    o3 = '''             f"zero unexplained changes    = {counters['zero_unexplained']}",\n'''
    t = patch(t, o3, o3 + '''             f"declared zero-effect variants (category present, nothing ownable) = {counters['declared_zero_effect']} {zero_effect}",\n''', v.name)
    write_verified(v, t)
    f = abl / "scripts" / "audit_final_all_11_integrity_v2.py"; t = f.read_text()
    old = '''            if transform(baseline, ownership, number) == written_visible \\
                    and written_visible != baseline:
                counters["independent"] += 1
            else:
                bad("independence")
'''
    new = '''            if transform(baseline, ownership, number) == written_visible \\
                    and (written_visible != baseline
                         or ownership[number]["owned_byte_count"] == 0):
                # per-model study: a declared zero-effect variant (nothing ownable in the
                # category) replays identically and is counted as independent.
                counters["independent"] += 1
                if written_visible == baseline:
                    counters["declared_zero_effect"] += 1
            else:
                bad("independence")
'''
    write_verified(f, patch(t, old, new, f.name)); log.append({"patched": "zero-effect declarations in two construction audits"})
    # execution scripts
    X = Porter(fam, N, tag, kit, abl, "exec")
    X.port_tree(E95 / "scripts", exec_root / "scripts", log, note="execution",
                extra_by_name={"audit_evaluation_integrity_v1.py": [('check("model-category cells", len(cells), 44)', 'check("model-category cells", len(cells), 11)'), (", 44)", ", 11)")]})
    g = exec_root / "scripts" / "audit_generation_integrity_v1.py"; s = g.read_text()
    old_hdr = """    lines.append(f"  {'category':<42} {'qwen':>6} {'claude':>7} {'gpt':>6} "
                 f"{'glm':>6} {'all':>6}")
"""
    new_hdr = """    lines.append(f"  {'category':<42} "
                 + " ".join(f"{f:>7}" for f in ak.MODEL_FAMILIES) + f" {'all':>6}")
"""
    old_row = """        lines.append(f"  {category:<42} {cells[0]:>6} {cells[1]:>7} "
                     f"{cells[2]:>6} {cells[3]:>6} {sum(cells):>6}")

    lines.append(f"  {'TOTAL':<42} {'':>6} {'':>7} {'':>6} {'':>6} "
                 f"{total_truncated:>6}")
"""
    new_row = """        lines.append(f"  {category:<42} "
                     + " ".join(f"{c:>7}" for c in cells) + f" {sum(cells):>6}")

    lines.append(f"  {'TOTAL':<42} "
                 + " ".join(f"{'':>7}" for _ in ak.MODEL_FAMILIES) + f" {total_truncated:>6}")
"""
    s = patch(s, old_hdr, new_hdr, g.name); s = patch(s, old_row, new_row, g.name); write_verified(g, s)
    d = (exec_root / "scripts" / "det_check_v2.py").read_text()
    write_verified(exec_root / "scripts" / "det_check_glm_v2.py", d.replace("llamaserver_client_v2", "llamaserver_client_glm_v2").replace("11600", "11601"))
    for sub in ["generation", "evaluation", "results", "audits", "reports", "logs", "configs"]:
        (exec_root / sub).mkdir(parents=True, exist_ok=True)
    for src in sorted((E95 / "configs").glob("*.json")):
        f = src.name.split("_")[0]
        text, counts = X.apply(src.read_text(encoding="utf-8")); cfg = json.loads(text)
        cfg["experiment"] = exec_root.name
        cfg["experiment_kind"] = (f"single-category context ablation, one model ({title}), the {N} problems of the 588-problem differential benchmark it solved; "
                                  f"{'direct llama-server with prompt cache disabled' if f in ('qwen', 'glm') else 'vendor API'}; verdict = agreement with the original program on all 200 covering inputs")
        cfg["dataset"]["task_count"] = N
        cfg["dataset"]["selection_rule"] = f"correct on all 200 covering inputs by {title} (benchmark_1212_v1 judge, 588-problem benchmark); per-model study"
        ab = cfg["ablation"]; ab["tasks_per_category"] = N; ab["expected_variants"] = N * 11; ab["expected_generations_this_model"] = N * 11
        ab["baseline_accuracy_on_this_subset"] = f"{N}/{N} = 100% for {title} on the 588-problem benchmark (reused, not regenerated)"
        cfg["baseline_experiment"] = kit.name; cfg["baseline_config_source"] = str(kit / "configs" / f"{f}.json"); cfg["baseline_config_sha256"] = sha_file(kit / "configs" / f"{f}.json")
        cfg["reuse_of_common_95"] = "responses for the 95 common-solved tasks are seeded from rq1_bench95_ablation_execution_v1 (identical configuration, byte-identical prompts)"
        cfg["derived_from_config"] = str(src); cfg["derived_from_config_sha256"] = sha_file(src)
        out = exec_root / "configs" / src.name.replace("bench95", tag)
        write_verified(out, json.dumps(cfg, indent=2, ensure_ascii=False) + "\n"); log.append({"config": str(out), "substitutions": counts})
    # token pipeline
    T = Porter(fam, N, tag, kit, abl, "tokens")
    T.port_tree(T95 / "scripts", tok / "scripts", log, note="token counts")
    T.port_tree(T95 / "configs", tok / "configs", log, note="token configs")
    for sub in ["logs", "results", "audits", "reports"]:
        (tok / sub).mkdir(parents=True, exist_ok=True)
    print(f"ported: {abl}")


def seed(fam, N, tag, kit, abl, exec_root, log):
    rows = read_jsonl(kit / "dataset/manifest.jsonl"); selected = {r["task_id"] for r in rows}
    common95 = sorted(r["task_id"] for r in read_jsonl(KIT95 / "dataset/manifest.jsonl"))
    cfg_path = exec_root / "configs" / f"{fam}_{tag}_ablation.json"
    cats = sorted(p.name for p in (A95 / "datasets").iterdir() if p.is_dir())
    n = mism = 0
    for cat in cats:
        for tid in common95:
            if tid not in selected:
                raise RuntimeError(f"{tid} common but not in the solved set")
            new_prompt = abl / "datasets" / cat / tid / "prompt.txt"; old_prompt = A95 / "datasets" / cat / tid / "prompt.txt"
            if sha_file(new_prompt) != sha_file(old_prompt):
                mism += 1; continue
            src = E95 / "generation" / fam / cat / tid; dst = exec_root / "generation" / fam / cat / tid
            copy_verified(src / "raw_completion.txt", dst / "raw_completion.txt")
            meta = json.loads((src / "generation_metadata.json").read_text(encoding="utf-8"))
            meta["reused_from"] = {"experiment": meta["experiment"], "metadata_path": str(src / "generation_metadata.json"),
                                   "raw_completion_path": str(src / "raw_completion.txt"),
                                   "note": "response generated by rq1_bench95_ablation_execution_v1 under the identical configuration for a byte-identical prompt; not regenerated"}
            meta["experiment"] = exec_root.name; meta["prompt_path"] = str(new_prompt); meta["raw_completion_path"] = str(dst / "raw_completion.txt")
            meta["metadata_path"] = str(dst / "generation_metadata.json"); meta["config_path"] = str(cfg_path)
            meta["evaluation_target_path"] = str(kit / "dataset/tasks" / tid / "masked.py")
            write_verified(dst / "generation_metadata.json", json.dumps(meta, indent=2, ensure_ascii=False)); n += 1
    log.append({"seeded_units": n, "prompt_mismatches": mism})
    if mism:
        raise RuntimeError(f"{mism} common variants differ from bench95; not seeded")
    print(f"seeded {n} common units into {exec_root / 'generation' / fam}")


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--family", required=True, choices=list(MODELS)); ap.add_argument("--n", type=int, required=True)
    ap.add_argument("--stage", default="all", choices=["all", "kit", "port", "seed"]); a = ap.parse_args()
    fam, N = a.family, a.n; tag = f"bench_{fam}{N}"
    kit = CCR / f"solved_kit_{tag}"; abl = CCR / f"ablation_dataset_{tag}"; exec_root = abl / f"rq1_{tag}_ablation_execution_v1"; tok = abl / "token_counts_v1"
    log = []
    if a.stage in ("all", "kit"):
        if kit.exists():
            raise SystemExit(f"exists: {kit}")
        build_kit(fam, N, tag, kit, log)
    if a.stage in ("all", "port"):
        if abl.exists():
            raise SystemExit(f"exists: {abl}")
        port_all(fam, N, tag, kit, abl, exec_root, tok, log)
    if a.stage in ("all", "seed"):
        if not (abl / "datasets").exists():
            raise SystemExit("construct the datasets before seeding")
        seed(fam, N, tag, kit, abl, exec_root, log)
    logp = abl / "BUILD_LOG.json" if abl.exists() else kit / "BUILD_LOG.json"
    prev = json.loads(logp.read_text()) if logp.exists() else []
    write_verified(logp, json.dumps(prev + log, indent=2) + "\n")


if __name__ == "__main__":
    main()
