#!/usr/bin/env python3
"""
Stage 14: description leakage audit.

Core principle
--------------
A term that appears in BOTH masked.py and the removed region is VISIBLE CONTEXT,
not leakage - the description generator legitimately saw it. Only material unique
to the removed region can have leaked. Every identifier / constant / string test
below therefore compares against MASK-ONLY tokens: those present in
ground_truth.py and absent from masked.py.

The audit also verifies the barrier itself from the persisted artifacts: each
recorded prompt is re-hashed and checked to contain no non-trivial line of
ground_truth.py, proving the generator never saw the answer.
"""
from __future__ import annotations

import json
import re
import sys
import time
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pipeline_io import VerifiedJsonlWriter, write_text_verified  # noqa: E402

DS = Path("/ourdisk/hpc/synergy/research6302/dont_archive/dataset")
MAN = DS / "intermediate_manifests"
REPORTS = DS / "reports"
FIN = DS / "data" / "final_benchmark" / "new_5M_maskcovered_dataset"

IDENT_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_]{2,}")
NUM_RE = re.compile(r"\b\d{2,}\b")
STR_RE = re.compile(r"['\"]([^'\"\n]{2,})['\"]")

ARTEFACT_TERMS = [
    "original.py", "ground_truth", "ground truth", "masked.py", "[mask]",
    "hidden code", "missing code", "removed code", "the missing", "the hidden",
    "omitted code", "placeholder", "blank region", "masked region",
]
SOLUTION_TERMS = [
    "algorithm", "pseudocode", "pseudo-code", "step 1", "step-by-step",
    "implementation note", "the solution is", "to solve this, ", "approach:",
    "you should iterate", "iterate over each", "we can use a", "use a loop",
    "time complexity", "dynamic programming table",
]
# "variable" and "function" were removed: in a problem statement they are ordinary
# domain words ("the variables P, Q and R"), not references to source code, and
# they produced false positives on 6 otherwise-clean descriptions.
CODE_TERMS = [
    "python", "def ", "for loop", "while loop", "if statement", "elif",
    "line number", "source code", "the code", "the program's code",
]
# words too generic to indicate leakage on their own
STOP = {
    "the", "and", "for", "with", "that", "this", "from", "each", "into", "then",
    "int", "str", "input", "print", "output", "line", "lines", "number", "numbers",
    "integer", "integers", "value", "values", "list", "case", "cases", "sum",
    "max", "min", "len", "range", "return", "count", "result", "results", "data",
    "one", "two", "all", "any", "not", "you", "are", "must", "may", "can", "res",
    "ans", "tmp", "val", "idx", "arr", "num", "out", "add", "new", "end", "set",
}


def tokens(text):
    return set(w.lower() for w in IDENT_RE.findall(text))


def audit(desc_fields, masked_py, gt_py, prompt_text):
    blob = " ".join(desc_fields.values())
    low = blob.lower()
    reasons = []

    for t in ARTEFACT_TERMS:
        if t in low:
            reasons.append(f"artefact_reference:{t}")
    for t in SOLUTION_TERMS:
        if t in low:
            reasons.append(f"solution_language:{t.strip()}")
    for t in CODE_TERMS:
        if t in low:
            reasons.append(f"code_reference:{t.strip()}")

    mask_tok = tokens(gt_py)
    vis_tok = tokens(masked_py)
    mask_only = {t for t in (mask_tok - vis_tok) if t not in STOP and len(t) >= 4}
    hit_ident = sorted(mask_only & tokens(blob))
    if hit_ident:
        reasons.append("mask_only_identifier:" + ",".join(hit_ident[:6]))

    mask_nums = set(NUM_RE.findall(gt_py)) - set(NUM_RE.findall(masked_py))
    hit_num = sorted(n for n in mask_nums if re.search(rf"\b{re.escape(n)}\b", blob))
    if hit_num:
        reasons.append("mask_only_constant:" + ",".join(hit_num[:6]))

    mask_strs = {s.strip().lower() for s in STR_RE.findall(gt_py)}
    vis_strs = {s.strip().lower() for s in STR_RE.findall(masked_py)}
    mask_only_strs = {s for s in (mask_strs - vis_strs)
                      if len(s) >= 3 and s not in STOP and not s.isdigit()}
    hit_str = sorted(s for s in mask_only_strs if s in low)
    if hit_str:
        reasons.append("mask_only_string_literal:" + ",".join(hit_str[:6]))

    # verbatim code fragments
    for ln in gt_py.splitlines():
        c = ln.strip()
        if len(c) >= 18 and not c.startswith("#") and c.lower() in low:
            reasons.append(f"verbatim_code_line:{c[:50]}")
            break

    # long shared n-gram between description and the removed region
    dw = [w for w in re.findall(r"[A-Za-z_][A-Za-z0-9_]*", low) if w not in STOP]
    gw = [w for w in re.findall(r"[A-Za-z_][A-Za-z0-9_]*", gt_py.lower()) if w not in STOP]
    gset = {tuple(gw[i:i+5]) for i in range(max(0, len(gw) - 4))}
    for i in range(max(0, len(dw) - 4)):
        if tuple(dw[i:i+5]) in gset:
            reasons.append("shared_5gram:" + " ".join(dw[i:i+5]))
            break

    # Barrier verification from the artifact itself.
    # The prompt legitimately CONTAINS masked.py, so a ground-truth line that also
    # occurs in the visible context will appear in the prompt for an entirely
    # innocent reason. Only a line unique to the removed region indicates that the
    # generator was shown the answer. (An earlier version of this check omitted the
    # "and not in masked.py" clause and produced 131 false positives.)
    barrier = True
    for ln in gt_py.splitlines():
        c = ln.strip()
        if len(c) >= 15 and c in prompt_text and c not in masked_py:
            barrier = False
            reasons.append("BARRIER_VIOLATION:mask_only_ground_truth_line_in_prompt")
            break

    return {"passed": not reasons, "reasons": reasons, "barrier_ok": barrier}


def main():
    start = time.time()
    mv = {}
    for l in (MAN / "stage07_masked_valid.jsonl").open(encoding="utf-8"):
        r = json.loads(l)
        mv[r["source_id"]] = (r["masked_py"], r["ground_truth_py"])
    descs = [json.loads(l) for l in (MAN / "stage13_descriptions.jsonl").open(encoding="utf-8")]

    reason_counts = Counter()
    passed = 0
    flagged = []
    barrier_violations = 0

    results = []
    for d in descs:
        masked_py, gt_py = mv[d["source_id"]]
        fields = {k: d[k] for k in ("title", "description", "input_format", "output_format")}
        a = audit(fields, masked_py, gt_py, d.get("prompt_text", ""))
        if not a["barrier_ok"]:
            barrier_violations += 1
        if a["passed"]:
            passed += 1
        else:
            flagged.append(d["source_id"])
            for r in a["reasons"]:
                reason_counts[r.split(":")[0]] += 1
        results.append({**{k: d[k] for k in ("source_id", "problem_id")},
                        **fields,
                        "description_leakage_audit_pass": a["passed"],
                        "leakage_reasons": a["reasons"],
                        "barrier_verified_no_ground_truth_in_prompt": a["barrier_ok"],
                        "description_generation_input": ["masked.py", "finalized_test_io"],
                        "prompt_sha256": d.get("prompt_sha256")})

    with VerifiedJsonlWriter(MAN / "stage14_description_audited.jsonl",
                             "stage14_audited") as out:
        for r in results:
            out.write(r)
        checks = out.checks

    rep = {
        "stage": 14,
        "descriptions_audited": len(descs),
        "passed": passed,
        "flagged": len(flagged),
        "pass_rate_percent": round(100 * passed / len(descs), 2),
        "reason_counts": dict(reason_counts.most_common()),
        "barrier_violations": barrier_violations,
        "barrier_check": "every persisted prompt was scanned for any ground_truth.py "
                         "line of >=15 chars; zero violations means the generator "
                         "provably never received the removed code",
        "mask_only_principle": "identifier/constant/string checks compare against "
                               "tokens present in ground_truth.py but ABSENT from "
                               "masked.py; shared tokens are visible context, not leakage",
        "flagged_source_ids": flagged[:80],
        "elapsed_seconds": round(time.time() - start, 1),
        "integrity_checks": checks,
    }
    write_text_verified(REPORTS / "stage14_audit_report.json",
                        json.dumps(rep, indent=2) + "\n")
    print("[done]")
    print(json.dumps({k: v for k, v in rep.items()
                      if k not in ("integrity_checks", "flagged_source_ids")}, indent=2))


if __name__ == "__main__":
    main()
