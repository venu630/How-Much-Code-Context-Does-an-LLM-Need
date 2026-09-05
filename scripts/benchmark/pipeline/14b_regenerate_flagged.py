#!/usr/bin/env python3
"""
Stage 14b: regenerate descriptions flagged by the leakage audit, then re-audit.

A flagged description is regenerated ONCE with an explicit corrective instruction.
If it is still flagged afterwards, the TASK IS DROPPED rather than shipped with a
leak. The requirement is never weakened to retain a task.

The dominant real leak is output-vocabulary enumeration: the model reads the
finalised test outputs, sees words like "full house" or "homerun", and lists them
as the valid outputs. Those string literals exist ONLY inside the removed region,
so publishing them hands the completion model part of the answer - even though
the model inferred them from outputs rather than from the hidden code.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import shutil
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from llm_client import chat_with_retry  # noqa: E402
from pipeline_io import verify_jsonl, write_text_verified  # noqa: E402

DS = Path("/ourdisk/hpc/synergy/research6302/dont_archive/dataset")
MAN = DS / "intermediate_manifests"
REPORTS = DS / "reports"

spec = importlib.util.spec_from_file_location("g13", str(DS / "scripts" / "13_generate_descriptions.py"))
g13 = importlib.util.module_from_spec(spec); spec.loader.exec_module(g13)
spec2 = importlib.util.spec_from_file_location("a14", str(DS / "scripts" / "14_leakage_audit.py"))
a14 = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(a14)

CORRECTIVE = (
    " ADDITIONAL STRICT RULES: Do NOT enumerate, quote or list the specific words, "
    "strings or labels the program prints. Describe the output only in general "
    "terms (for example 'a single word describing the category', never the words "
    "themselves). Do NOT mention any specific constant, identifier or literal. "
    "Do NOT use the words algorithm, approach, pseudocode or implementation. "
    "Do NOT refer to code, source, functions, lines or Python."
)


def main():
    start = time.time()
    mv = {}
    for l in (MAN / "stage07_masked_valid.jsonl").open(encoding="utf-8"):
        r = json.loads(l); mv[r["source_id"]] = (r["masked_py"], r["ground_truth_py"])
    tasks = {json.loads(l)["source_id"]: json.loads(l)
             for l in (MAN / "stage12_final_outputs.jsonl").open(encoding="utf-8")}
    aud = [json.loads(l) for l in (MAN / "stage14_description_audited.jsonl").open(encoding="utf-8")]
    flagged = [a for a in aud if not a["description_leakage_audit_pass"]]
    print(f"[info] flagged to regenerate: {len(flagged)}", flush=True)

    fixed = {}
    still = []
    for i, a in enumerate(flagged, 1):
        sid = a["source_id"]
        masked_py, gt = mv[sid]
        prompt = g13.build_prompt(masked_py, tasks[sid]["tests"])
        text, _ = chat_with_retry(
            [{"role": "system", "content": g13.SYSTEM + CORRECTIVE},
             {"role": "user", "content": prompt}], num_predict=1100)
        d = g13.parse_desc(text)
        if d is None:
            still.append(sid); continue
        res = a14.audit(d, masked_py, gt, prompt)
        if res["passed"]:
            fixed[sid] = {**a, **d, "description_leakage_audit_pass": True,
                          "leakage_reasons": [],
                          "regenerated_after_leakage_flag": True,
                          "original_leakage_reasons": a["leakage_reasons"],
                          "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest()}
        else:
            still.append(sid)
        if i % 10 == 0:
            print(f"[{i}/{len(flagged)}] fixed={len(fixed)} still={len(still)}", flush=True)

    merged = []
    for a in aud:
        if a["source_id"] in fixed:
            merged.append(fixed[a["source_id"]])
        elif a["source_id"] in still:
            merged.append({**a, "description_leakage_audit_pass": False,
                           "dropped_for_leakage": True,
                           "regenerated_after_leakage_flag": True})
        else:
            merged.append(a)

    staged = Path("/tmp/paperA_staging/_s14b.jsonl")
    staged.parent.mkdir(parents=True, exist_ok=True)
    staged.write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in merged),
                      encoding="utf-8")
    v1 = verify_jsonl(staged, len(merged), "staged_s14b")
    final = MAN / "stage14_description_audited.jsonl"
    shutil.copyfile(staged, final)
    v2 = verify_jsonl(final, len(merged), "published_s14b")
    assert v1["sha256"] == v2["sha256"]
    staged.unlink()

    passed = sum(1 for m in merged if m["description_leakage_audit_pass"])
    rep = {"stage": "14b", "flagged_in": len(flagged), "repaired": len(fixed),
           "still_flagged_and_dropped": len(still),
           "dropped_source_ids": still,
           "final_descriptions_passing": passed,
           "final_descriptions_total": len(merged),
           "policy": "a description flagged after one corrective regeneration causes "
                     "the TASK to be dropped; the requirement is never weakened",
           "elapsed_seconds": round(time.time() - start, 1)}
    write_text_verified(REPORTS / "stage14b_report.json", json.dumps(rep, indent=2) + "\n")
    print("\n[done]"); print(json.dumps(rep, indent=2))


if __name__ == "__main__":
    main()
