#!/usr/bin/env python3
"""Re-root the validated final91 RQ1 ablation construction scripts (v2 set) onto the 95-task bench95 kit.
Mechanical substitutions (paths, final91 -> bench95, counts 91 -> 95, 1001 -> 1045, 5,005 -> 5,225, 10,010 -> 10,450,
4,004 -> 4,180), logged per file; one explicit adaptation in audit_source_integrity_v2.py (pre-construction digests come
from the kit manifest rows, which carry the per-file SHA-256 computed at kit-build time; the source benchmark_1212_v1
tasks tree is protected by mtime)."""
import difflib, hashlib, json, re, sys
from pathlib import Path
CCR = Path("<SERVER_ROOT>")
SRC = CCR / "ablation_dataset_final91" / "scripts"; DST = CCR / "ablation_dataset_bench95" / "scripts"
FILES = ["final91_ownership_v2.py", "build_baseline_ownership_v2.py", "test_ownership_regression_v2.py", "build_final91_ablation_datasets_v2.py",
         "build_final91_manifests_v2.py", "audit_mutual_exclusivity_v2.py", "audit_cross_category_v2.py", "audit_final91_variants_v2.py",
         "audit_final_all_11_integrity_v2.py", "audit_source_integrity_v2.py"]
SENT = "\x00HIST13OF616\x00"
LITERAL = [("13 of 616 variants", SENT), (str(CCR / "ablation_dataset_final91"), str(CCR / "ablation_dataset_bench95")),
           (str(CCR / "common_solved_kit_final91"), str(CCR / "common_solved_kit_bench95")),
           ('ROOT = BASE / "ablation_dataset_final91"', 'ROOT = BASE / "ablation_dataset_bench95"'), ('KIT = BASE / "common_solved_kit_final91"', 'KIT = BASE / "common_solved_kit_bench95"'),
           ("final91", "bench95"), ("5,005", "5,225"), ("10,010", "10,450"), ("4,004", "4,180")]
REGEX = [(re.compile(r"\b91\b"), "95"), (re.compile(r"\b1001\b"), "1045"), (re.compile(r"\b4004\b"), "4180")]
HEADER = "# PORTED 2026-11-14 from ablation_dataset_final91/scripts/{name} (sha256 {sha}) onto the\n# 95-task bench95 kit by port_construction_bench95.py; mechanical path/count substitutions only\n# (plus the documented pre-construction-digest adaptation in audit_source_integrity_v2.py), see scripts/PORT_LOG.json.\n"
def main():
    if DST.exists(): raise SystemExit(f"refusing to overwrite {DST}")
    DST.mkdir(parents=True); log = {"source": str(SRC), "destination": str(DST), "files": []}
    for name in FILES:
        src = SRC / name; original = src.read_text(encoding="utf-8"); text = original; counts = {}
        for old, new in LITERAL:
            n = text.count(old)
            if n: counts[old] = n; text = text.replace(old, new)
        for rx, new in REGEX:
            n = len(rx.findall(text))
            if n: counts[rx.pattern] = n; text = rx.sub(new, text)
        text = text.replace(SENT, "13 of 616 variants")
        adapt = None
        if name == "audit_source_integrity_v2.py":
            old_fd = 'FD = BASE / "dataset" / "data" / "final_benchmark" / "final_dataset"'
            assert old_fd in text; text = text.replace(old_fd, 'FD = BASE / "benchmark_1212_v1"   # source benchmark (tasks/<task_id>/, no per-file manifest digests)')
            a = text.index("def build_pre_manifest():"); b = text.index("def main():")
            new_fn = '''def build_pre_manifest():
    """bench95 adaptation: the kit manifest rows carry the per-file SHA-256 of every task file, computed by
    build_kit_bench95.py at kit-build time (before any ablation output). Source files that exist in benchmark_1212_v1
    (prompt, masked, ground_truth, original, metadata) are also re-hashed against the same digests."""
    kit_rows = [json.loads(l) for l in (KIT / "dataset" / "manifest.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    files = {}
    disagreements = []
    for row in kit_rows:
        tid = row["task_id"]
        for name in TASK_FILES:
            key = {"prompt.txt": "prompt_sha256", "masked.py": "masked_sha256", "description.json": "description_sha256", "tests.json": "tests_sha256",
                   "ground_truth.py": "ground_truth_sha256", "original.py": "original_sha256", "metadata.json": "metadata_sha256"}[name]
            if row[key] != row["sha256"][name]:
                disagreements.append(f"{tid}/{name}")
            files[str(KIT / "dataset" / "tasks" / tid / name)] = row["sha256"][name]
            if (FD / "tasks" / tid / name).exists():
                files[str(FD / "tasks" / tid / name)] = row["sha256"][name]
        files[str(KIT / "prompts" / tid / "prompt.txt")] = row["sha256"]["prompt.txt"]
    return {
        "stage": "stage4_pre_construction_hashes (assembled from the kit manifest, digests computed at kit build)",
        "sources": [str(KIT / "dataset" / "manifest.jsonl")],
        "kit_row_digest_disagreements": disagreements,
        "files": files,
    }, disagreements


'''
            text = text[:a] + new_fn + text[b:]
            text = text.replace("    FD,\n    KIT / \"dataset\",", "    FD / \"tasks\",\n    KIT / \"dataset\",", 1)
            adapt = "build_pre_manifest rewritten to use kit-row digests; FD -> benchmark_1212_v1 (tasks tree protected)"
        text = text.replace("final91", "bench95")
        lines = text.split("\n"); at = 1 if lines[0].startswith("#!") else 0
        lines.insert(at, HEADER.format(name=name, sha=hashlib.sha256(original.encode()).hexdigest()).rstrip("\n")); text = "\n".join(lines)
        out = DST / name.replace("final91", "bench95"); out.write_text(text, encoding="utf-8")
        (DST / (out.name + ".port.diff")).write_text("\n".join(difflib.unified_diff(original.splitlines(), text.splitlines(), fromfile=str(src), tofile=str(out), lineterm="", n=0)) + "\n", encoding="utf-8")
        log["files"].append({"source": name, "ported": out.name, "substitutions": counts, "adaptation": adapt})
        print(f"{name:<40} -> {out.name:<40} {counts}")
    (DST / "PORT_LOG.json").write_text(json.dumps(log, indent=2) + "\n"); Path(DST / "port_construction_bench95.py").write_bytes(Path(__file__).read_bytes())
if __name__ == "__main__": main()
