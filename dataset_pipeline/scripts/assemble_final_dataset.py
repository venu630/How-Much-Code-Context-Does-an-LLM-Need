#!/usr/bin/env python3
"""Assemble final_dataset/ (the 588-problem FIM benchmark) from the pipeline outputs.

Written for the release package; it copies files and changes none of them. Run from the repository root:

    python dataset_pipeline/scripts/assemble_final_dataset.py            # build and verify
    python dataset_pipeline/scripts/assemble_final_dataset.py --verify   # verify an existing copy only

For every problem id in dataset_pipeline/results/bench588_pids.txt it copies

    dataset_pipeline/tasks/<task>/{original,masked,ground_truth}.py, statement.txt, metadata.json, prompt.txt
    dataset_pipeline/strategies/<pid>/strategy.py      -> input_generator.py
    dataset_pipeline/inputs/<pid>/inputs.jsonl[.gz]    -> inputs.jsonl[.gz]      (200 inputs with expected outputs)
    dataset_pipeline/inputs/<pid>/summary.json         -> inputs_summary.json
    dataset_pipeline/mutation/<pid>/                   -> mutation/              (mutants, results.json, summary.json)

into final_dataset/problems/<task>/ and writes final_dataset/manifest.jsonl and problem_ids.txt.
The verification checks, per problem: byte-exact reconstruction of original.py from masked.py and
ground_truth.py, exactly one [MASK] line, 200 kept inputs, and that every copy equals its source.
"""
import filecmp
import gzip
import json
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "dataset_pipeline")
DST = os.path.join(ROOT, "final_dataset")
TASK_FILES = ["original.py", "masked.py", "ground_truth.py", "statement.txt", "metadata.json", "prompt.txt"]


def read_ids():
    text = open(os.path.join(SRC, "results", "bench588_pids.txt")).read()
    return [p for p in text.replace("\n", ",").split(",") if p.strip()]


def pool_manifest():
    recs = {}
    with open(os.path.join(SRC, "manifest.jsonl")) as f:
        for line in f:
            r = json.loads(line)
            recs[r["problem_id"]] = r
    return recs


def task_dirs():
    out = {}
    for name in os.listdir(os.path.join(SRC, "tasks")):
        out[name.rsplit("_", 1)[1]] = name
    return out


def pairs(pid, task):
    """(source, destination) of every file of one problem."""
    d = os.path.join(DST, "problems", task)
    out = [(os.path.join(SRC, "tasks", task, n), os.path.join(d, n)) for n in TASK_FILES]
    out.append((os.path.join(SRC, "strategies", pid, "strategy.py"), os.path.join(d, "input_generator.py")))
    inp = os.path.join(SRC, "inputs", pid, "inputs.jsonl")
    if os.path.exists(inp):
        out.append((inp, os.path.join(d, "inputs.jsonl")))
    else:
        out.append((inp + ".gz", os.path.join(d, "inputs.jsonl.gz")))
    out.append((os.path.join(SRC, "inputs", pid, "summary.json"), os.path.join(d, "inputs_summary.json")))
    mdir = os.path.join(SRC, "mutation", pid)
    for dp, _, fn in os.walk(mdir):
        for n in sorted(fn):
            s = os.path.join(dp, n)
            out.append((s, os.path.join(d, "mutation", os.path.relpath(s, mdir))))
    return out


def count_lines(path):
    op = gzip.open if path.endswith(".gz") else open
    with op(path, "rb") as f:
        return sum(1 for _ in f)


def verify(pid, task):
    d = os.path.join(DST, "problems", task)
    problems = []
    for s, t in pairs(pid, task):
        if not os.path.exists(t) or not filecmp.cmp(s, t, shallow=False):
            problems.append("copy differs: " + os.path.relpath(t, DST))
    original = open(os.path.join(d, "original.py"), "rb").read()
    masked = open(os.path.join(d, "masked.py"), "rb").read()
    truth = open(os.path.join(d, "ground_truth.py"), "rb").read()
    lines = masked.splitlines(keepends=True)
    hits = [i for i, ln in enumerate(lines) if ln.strip() == b"[MASK]"]
    if len(hits) != 1:
        problems.append("mask lines: %d" % len(hits))
    else:
        rebuilt = b"".join(lines[: hits[0]]) + truth + b"".join(lines[hits[0] + 1:])
        if rebuilt != original:
            problems.append("reconstruction differs")
    inp = os.path.join(d, "inputs.jsonl")
    inp = inp if os.path.exists(inp) else inp + ".gz"
    n = count_lines(inp)
    if n != 200:
        problems.append("inputs: %d" % n)
    return problems


def main():
    verify_only = "--verify" in sys.argv
    ids, recs, tasks = read_ids(), pool_manifest(), task_dirs()
    assert len(ids) == 588 and len(set(ids)) == 588, len(ids)
    bad, files = [], 0
    if not verify_only:
        os.makedirs(os.path.join(DST, "problems"), exist_ok=True)
    for pid in ids:
        task = tasks[pid]
        if not verify_only:
            for s, t in pairs(pid, task):
                os.makedirs(os.path.dirname(t), exist_ok=True)
                shutil.copy2(s, t)
        files += len(pairs(pid, task))
        p = verify(pid, task)
        if p:
            bad.append((pid, p))
    if not verify_only:
        with open(os.path.join(DST, "manifest.jsonl"), "w") as f:
            for pid in ids:
                r = dict(recs[pid])
                r.setdefault("task_id", tasks[pid])
                f.write(json.dumps(r) + "\n")
        with open(os.path.join(DST, "problem_ids.txt"), "w") as f:
            f.write("\n".join(ids) + "\n")
    types, bins = {}, {}
    for pid in ids:
        types[recs[pid]["node_type"]] = types.get(recs[pid]["node_type"], 0) + 1
        bins[recs[pid]["mask_position_bin"]] = bins.get(recs[pid]["mask_position_bin"], 0) + 1
    print("problems:", len(ids), "files:", files)
    print("mask types:", dict(sorted(types.items())))
    print("mask positions:", dict(sorted(bins.items())))
    print("problems failing verification:", len(bad))
    for pid, p in bad[:20]:
        print("  ", pid, p)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
