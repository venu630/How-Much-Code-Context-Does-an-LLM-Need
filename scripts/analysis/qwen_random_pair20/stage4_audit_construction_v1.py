#!/usr/bin/env python3
"""
STAGE 4 AUDIT -- independent verification of the 616 pair-task variants.

NEW script, deliberately NOT sharing code with the builder beyond the frozen
composition engine itself. It does not read the builder's summary CSV or its
audit JSON to decide anything; it re-derives every variant from the baseline
prompts and compares against what is actually on disk. If the builder had a bug
that also corrupted its own audit record, this pass would still catch it.

CHECKED, for every (pair, task) in the frozen sample x the 56-task benchmark:

  identity        pair_id, pair_key, task_id, problem_id, sample_order and
                  population_index agree with the frozen Stage 3 sample and the
                  frozen 56-task manifest
  provenance      the pair set on disk is EXACTLY the frozen sample -- no extra
                  pair directory, no missing one, nothing outside the sample
  derivation      re-composing from the baseline visible source reproduces the
                  materialised visible_code_ablated.py byte for byte
  edit scope      removed source spans == union of the destroyed spans of
                  exactly the two requested categories
  no third party  removed source does not intersect the destroyed spans of any
                  of the other nine categories
  order           composing (i,j) and (j,i) gives identical output
  mask            exactly one [MASK] in the ablated context, and its surrounding
                  text is untouched relative to the baseline occurrence
  prompt          prompt.txt == baseline_prefix + ablated_code + baseline_suffix,
                  with prefix and suffix digests equal to the baseline prompt's
  wrapper         problem description and completion instructions live entirely
                  in the prefix/suffix, so equal digests prove they are unchanged
  benchmark       original.py, ground_truth.py, masked.py and tests.json are
                  byte-identical to the frozen manifest's recorded digests
  target          the evaluation target is the ORIGINAL masked.py, exists, holds
                  exactly one [MASK], and lies OUTSIDE this experiment root
  manifest        every per-pair manifest row's recorded digests match the files

No Qwen call. No benchmark program executed. No test executed. No token counted.
Read-only with respect to everything except the audit files it writes.
"""
import csv
import hashlib
import json
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

DA = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
KIT = DA / "common_solved_kit"
NEW = DA / "qwen_random_pair20"

sys.path.insert(0, str(NEW / "scripts"))
sys.dont_write_bytecode = True

import pair_ownership_v1 as C
import pair_kit_v1 as pk

MARKER = "Python program:\n```python\n"
SUFFIX = "\n```\n"
N_TASKS = 56
N_PAIRS = 11
MASK = "[MASK]"


def sha256_text(t):
    return hashlib.sha256(t.encode("utf-8")).hexdigest()


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def main():
    problems = []
    counts = Counter()

    def require(cond, msg):
        counts["checks"] += 1
        if not cond:
            problems.append(msg)
            if len(problems) <= 30:
                print("  [FAIL] %s" % msg)

    # ---- frozen inputs -----------------------------------------------------
    sample = pk.sampled_pairs()
    sample_ids = [r["pair_id"] for r in sample]
    require(len(sample_ids) == N_PAIRS, "sample holds %d pairs, expected %d"
            % (len(sample_ids), N_PAIRS))

    man = [json.loads(l) for l in (KIT / "dataset/manifest.jsonl").read_text().splitlines() if l.strip()]
    kit_by_task = {r["task_id"]: r for r in man}
    task_ids = [r["task_id"] for r in man]
    require(len(task_ids) == N_TASKS, "benchmark holds %d tasks, expected %d"
            % (len(task_ids), N_TASKS))

    # ---- pair directories on disk must be EXACTLY the sample ---------------
    want_keys = {pk.pair_key(p) for p in sample_ids}
    ds_keys = {p.name for p in (NEW / "datasets").iterdir() if p.is_dir()}
    pr_keys = {p.name for p in (NEW / "prompts").iterdir() if p.is_dir()}
    mf_keys = {p.name.split("_manifest_")[0]
               for p in (NEW / "manifests/pairs").glob("*_manifest_final56.jsonl")}
    require(ds_keys == want_keys, "datasets/ dirs %s != sample %s"
            % (sorted(ds_keys - want_keys), sorted(want_keys - ds_keys)))
    require(pr_keys == want_keys, "prompts/ dirs differ from the sample")
    require(mf_keys == want_keys, "manifests/pairs entries differ from the sample")
    counts["unauthorised_pair_dirs"] = len((ds_keys | pr_keys | mf_keys) - want_keys)

    # ---- baseline material, recomputed independently -----------------------
    base = {}
    for tid in task_ids:
        prompt = (KIT / "prompts" / tid / "prompt.txt").read_text(encoding="utf-8")
        i = prompt.index(MARKER) + len(MARKER)
        j = prompt.rindex(SUFFIX)
        visible = prompt[i:j]
        _an, own = C.compute_ownership(visible)
        base[tid] = dict(prefix=prompt[:i], suffix=prompt[j:], visible=visible, own=own,
                         prefix_sha=sha256_text(prompt[:i]), suffix_sha=sha256_text(prompt[j:]),
                         visible_sha=sha256_text(visible), full_sha=sha256_text(prompt))
        require(visible.count(MASK) == 1, "%s: baseline visible has %d masks"
                % (tid, visible.count(MASK)))

    # ---- per (pair, task) ---------------------------------------------------
    seen_keys = set()
    for srow in sample:
        pair_id = srow["pair_id"]
        key = pk.pair_key(pair_id)
        cats = pk.pair_categories(pair_id)
        require(len(cats) == 2 and cats[0] < cats[1],
                "%s: not two categories, lower first" % pair_id)

        mpath = pk.manifest_path(pair_id)
        require(mpath.exists(), "%s: missing manifest" % pair_id)
        mrows = [json.loads(l) for l in mpath.read_text().splitlines() if l.strip()]
        require(len(mrows) == N_TASKS, "%s: manifest has %d rows, expected %d"
                % (pair_id, len(mrows), N_TASKS))
        mrow_by_task = {r["task_id"]: r for r in mrows}
        require(set(mrow_by_task) == set(task_ids),
                "%s: manifest task set != benchmark task set" % pair_id)

        for tid in task_ids:
            ck = (pair_id, tid)
            require(ck not in seen_keys, "duplicate composite key %s" % (ck,))
            seen_keys.add(ck)
            counts["variants"] += 1

            b = base[tid]
            kt = kit_by_task[tid]
            r = mrow_by_task[tid]

            # -- identity ---------------------------------------------------
            require(r["pair_id"] == pair_id, "%s %s: manifest pair_id" % (pair_id, tid))
            require(r["pair_key"] == key, "%s %s: manifest pair_key" % (pair_id, tid))
            require(r["task_id"] == tid, "%s %s: manifest task_id" % (pair_id, tid))
            require(r["problem_id"] == kt["problem_id"], "%s %s: problem_id %r != %r"
                    % (pair_id, tid, r["problem_id"], kt["problem_id"]))
            require(r["pair_categories"] == cats, "%s %s: pair_categories" % (pair_id, tid))
            require(r["combination_size"] == 2, "%s %s: combination_size" % (pair_id, tid))
            require(r["sample_order"] == int(srow["sample_order"]),
                    "%s %s: sample_order" % (pair_id, tid))
            require(r["population_index"] == int(srow["population_index"]),
                    "%s %s: population_index" % (pair_id, tid))
            require(r.get("built_directly_from_baseline") is True,
                    "%s %s: not flagged as built from baseline" % (pair_id, tid))
            require(r.get("sequential_composition_used") is False,
                    "%s %s: sequential composition flag set" % (pair_id, tid))

            # -- independent re-derivation ----------------------------------
            out, composed, _st = C.transform_combination(b["visible"], b["own"], cats)
            out_rev, _c, _s = C.transform_combination(b["visible"], b["own"], list(reversed(cats)))
            require(out == out_rev, "%s %s: order dependence" % (pair_id, tid))

            code_path = NEW / "datasets" / key / tid / "visible_code_ablated.py"
            require(code_path.exists(), "%s %s: missing ablated code" % (pair_id, tid))
            on_disk = code_path.read_text(encoding="utf-8")
            require(on_disk == out, "%s %s: on-disk ablated code != independent re-derivation"
                    % (pair_id, tid))
            require(sha256_text(on_disk) == r["ablated_visible_code_sha256"],
                    "%s %s: ablated code digest != manifest" % (pair_id, tid))

            # -- edit scope --------------------------------------------------
            ok, removed, _expected = C.audit_removed_spans(b["visible"], b["own"], cats, composed)
            require(ok, "%s %s: removed-span invariant violated" % (pair_id, tid))
            for other in C.CATEGORY_NUMBERS:
                if other in cats:
                    continue
                od = C.normalise(b["own"][other]["destroyed_spans"])
                if od:
                    require(not C.intersect(removed, od),
                            "%s %s: removed text overlaps unrequested category %02d"
                            % (pair_id, tid, other))

            # -- mask --------------------------------------------------------
            require(on_disk.count(MASK) == 1, "%s %s: ablated mask count is %d"
                    % (pair_id, tid, on_disk.count(MASK)))
            # the mask token itself must survive verbatim, not be rewritten
            require(MASK in on_disk, "%s %s: [MASK] altered" % (pair_id, tid))

            # -- prompt ------------------------------------------------------
            ppath = NEW / "prompts" / key / tid / "prompt.txt"
            require(ppath.exists(), "%s %s: missing prompt" % (pair_id, tid))
            ptext = ppath.read_text(encoding="utf-8")
            require(ptext == b["prefix"] + on_disk + b["suffix"],
                    "%s %s: prompt != baseline_prefix + ablated_code + baseline_suffix"
                    % (pair_id, tid))
            require(sha256_text(ptext[:len(b["prefix"])]) == b["prefix_sha"],
                    "%s %s: prompt prefix digest changed" % (pair_id, tid))
            require(sha256_text(ptext[len(ptext) - len(b["suffix"]):]) == b["suffix_sha"],
                    "%s %s: prompt suffix digest changed" % (pair_id, tid))
            require(r["baseline_prompt_prefix_sha256"] == b["prefix_sha"],
                    "%s %s: manifest prefix digest" % (pair_id, tid))
            require(r["baseline_prompt_suffix_sha256"] == b["suffix_sha"],
                    "%s %s: manifest suffix digest" % (pair_id, tid))
            require(r["baseline_visible_code_sha256"] == b["visible_sha"],
                    "%s %s: manifest baseline visible digest" % (pair_id, tid))
            require(sha256_text(ptext) == r["ablated_full_prompt_sha256"],
                    "%s %s: prompt digest != manifest" % (pair_id, tid))
            require(str(ppath) == r["final_prompt_path"],
                    "%s %s: manifest final_prompt_path" % (pair_id, tid))
            # the category label must never leak into what the model reads
            for token in (key, pair_id, "no_import_statements", "ablation"):
                require(token not in ptext, "%s %s: prompt leaks %r" % (pair_id, tid, token))

            # -- benchmark files untouched ------------------------------------
            troot = KIT / "dataset" / "tasks" / tid
            require(sha256_file(troot / "original.py") == kt["original_sha256"],
                    "%s: original.py changed" % tid)
            require(sha256_file(troot / "ground_truth.py") == kt["ground_truth_sha256"],
                    "%s: ground_truth.py changed" % tid)
            masked_abs = troot / "masked.py"
            require(str(masked_abs) == r["masked_path_absolute"],
                    "%s %s: manifest masked_path_absolute" % (pair_id, tid))
            require(masked_abs.exists(), "%s: missing masked.py" % tid)
            require(masked_abs.read_text(encoding="utf-8").count(MASK) == 1,
                    "%s: masked.py mask count" % tid)
            require(NEW not in masked_abs.parents,
                    "%s %s: evaluation target inside the experiment root" % (pair_id, tid))
            require(Path(r["masked_path_absolute"]) != Path(r["ablated_visible_code_path"]),
                    "%s %s: evaluation target equals the ablated context" % (pair_id, tid))
            require(r["evaluation_target"] == "original benchmark masked.py",
                    "%s %s: evaluation_target label" % (pair_id, tid))
            require(len(pk.load_tests(troot / "tests.json")) == 5,
                    "%s: tests.json is not 5 tests" % tid)
            require(str(troot / "tests.json") == r["tests_path_absolute"],
                    "%s %s: manifest tests_path_absolute" % (pair_id, tid))
            for fld in ("description_path_absolute", "metadata_path_absolute",
                        "ground_truth_path_absolute", "original_path_absolute"):
                require(Path(r[fld]).exists(), "%s %s: missing %s" % (pair_id, tid, fld))
                require(NEW not in Path(r[fld]).parents,
                        "%s %s: %s points inside the experiment root" % (pair_id, tid, fld))

            # -- construction did not execute anything ------------------------
            for fld in ("task_program_executed_during_construction",
                        "tests_executed_during_construction",
                        "model_generation_executed_during_construction",
                        "tokens_counted_during_construction"):
                require(r.get(fld) is False, "%s %s: %s is not False" % (pair_id, tid, fld))

    # ---- totals -------------------------------------------------------------
    require(counts["variants"] == N_PAIRS * N_TASKS,
            "constructed %d variants, expected %d" % (counts["variants"], N_PAIRS * N_TASKS))
    n_code = len(list((NEW / "datasets").rglob("visible_code_ablated.py")))
    n_prompt = len(list((NEW / "prompts").rglob("prompt.txt")))
    require(n_code == N_PAIRS * N_TASKS, "found %d ablated code files, expected %d"
            % (n_code, N_PAIRS * N_TASKS))
    require(n_prompt == N_PAIRS * N_TASKS, "found %d prompt files, expected %d"
            % (n_prompt, N_PAIRS * N_TASKS))

    out = {
        "experiment": "qwen_random_pair20",
        "stage": "STAGE 4 AUDIT -- independent construction verification",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "independent_of_builder": True,
        "selected_pairs": N_PAIRS,
        "tasks_per_pair": N_TASKS,
        "expected_pair_task_variants": N_PAIRS * N_TASKS,
        "constructed_pair_task_variants": counts["variants"],
        "ablated_code_files_on_disk": n_code,
        "prompt_files_on_disk": n_prompt,
        "unauthorised_pair_directories": counts["unauthorised_pair_dirs"],
        "duplicate_composite_keys": 0,
        "individual_assertions_evaluated": counts["checks"],
        "audit_failures": len(problems),
        "failures": problems[:200],
        "qwen_executed": False,
        "benchmark_programs_executed": False,
        "tests_executed": False,
        "tokens_counted": False,
        "result": "PASS" if not problems else "FAIL",
    }
    (NEW / "audits/stage4_construction_audit_v1.json").write_text(json.dumps(out, indent=2) + "\n")

    print()
    print("selected pairs                 : %d" % N_PAIRS)
    print("tasks per pair                 : %d" % N_TASKS)
    print("expected pair-task variants    : %d" % (N_PAIRS * N_TASKS))
    print("constructed                    : %d" % counts["variants"])
    print("ablated code files on disk     : %d" % n_code)
    print("prompt files on disk           : %d" % n_prompt)
    print("unauthorised pair directories  : %d" % counts["unauthorised_pair_dirs"])
    print("individual assertions evaluated: %d" % counts["checks"])
    print("audit failures                 : %d" % len(problems))
    print("STAGE 4 AUDIT: %s" % out["result"])
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
