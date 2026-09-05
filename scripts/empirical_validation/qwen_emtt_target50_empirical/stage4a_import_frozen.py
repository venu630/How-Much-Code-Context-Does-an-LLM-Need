#!/usr/bin/env python3
"""
STAGE 4a -- import the already-generated combinations into this working folder.

For every selected combination that a previous experiment already generated on
Qwen, the frozen response is COPIED into this folder rather than referenced in
place. Nothing outside this folder is read at generation or evaluation time
afterwards.

A copy is accepted only if the source generation_metadata records a
prompt_sha256 equal to the digest of THIS folder's freshly built prompt for the
same task. That is the guarantee the copied response answers exactly the prompt
this experiment constructed; a mismatch aborts rather than importing.

Path and experiment fields in the copied metadata are rewritten to this folder,
and the source is recorded in `imported_from` so provenance survives.

No model is called here.
"""
import csv, hashlib, json, shutil, sys
from datetime import datetime, timezone
from pathlib import Path

DA  = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
NEW = DA / "qwen_emtt_target50_empirical"
EXPERIMENT = "qwen_emtt_target50_empirical"
SOURCES = ["heuristic_empirical_validation_v1", "qwen_tmeb_budget5_empirical",
           "qwen_tmeb_budget10_empirical", "qwen_tmeb_budget20_empirical",
           "qwen_tmeb_budget30_empirical", "qwen_tmeb_budget60_empirical",
           "qwen_tmeb_budgetsweep_empirical"]
N_TASKS = 56

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

subs = [r["subset_id"] for r in csv.DictReader((NEW/"selection/physical_subsets.csv").open())]
man  = {s: [json.loads(l) for l in (NEW/"manifests"/("%s_manifest_final56.jsonl" % s)).read_text().splitlines() if l.strip()]
        for s in subs}

imported, fresh, records = [], [], []
for s in subs:
    src = None
    for r in SOURCES:
        d = DA / r / "raw_outputs/qwen" / s
        if d.is_dir() and len(list(d.glob("*/raw_completion.txt"))) == N_TASKS:
            src = (r, d); break
    if src is None:
        fresh.append(s); continue

    r, d = src
    rows = {x["task_id"]: x for x in man[s]}
    assert len(rows) == N_TASKS
    n = 0
    for tid, row in sorted(rows.items()):
        s_raw  = d / tid / "raw_completion.txt"
        s_meta = d / tid / "generation_metadata.json"
        meta = json.loads(s_meta.read_text())

        # the guarantee: the frozen response answered exactly this folder's prompt
        here = sha(row["final_prompt_path"])
        if meta["prompt_sha256"] != here or row["ablated_full_prompt_sha256"] != here:
            raise SystemExit("prompt digest mismatch importing %s/%s from %s" % (s, tid, r))
        if meta.get("model_identifier") != "qwen3-coder-next:q8_0":
            raise SystemExit("unexpected model in %s/%s: %r" % (s, tid, meta.get("model_identifier")))

        dst = NEW / "raw_outputs/qwen" / s / tid
        dst.mkdir(parents=True, exist_ok=True)
        shutil.copy2(s_raw, dst / "raw_completion.txt")
        assert sha(s_raw) == sha(dst / "raw_completion.txt")

        meta.update(experiment=EXPERIMENT,
                    prompt_path=row["final_prompt_path"],
                    raw_completion_path=str(dst / "raw_completion.txt"),
                    metadata_path=str(dst / "generation_metadata.json"),
                    config_path=str(NEW / "configs/qwen_hev.json"),
                    evaluation_target_path=row["masked_path_absolute"],
                    status="imported_frozen_response",
                    imported_from=dict(experiment=r, path=str(s_raw),
                                       raw_sha256=sha(s_raw),
                                       imported_at=datetime.now(timezone.utc).isoformat()))
        (dst / "generation_metadata.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False))
        n += 1
    assert n == N_TASKS
    imported.append((s, r))
    records.append(dict(subset_id=s, source_experiment=r, tasks=n))
    print("imported  %-30s <- %s   (%d/%d, prompt digests verified)" % (s, r, n, N_TASKS))

for s in fresh:
    print("to generate %-28s -- no frozen Qwen response anywhere" % s)

(NEW/"audits/stage4a_import.json").write_text(json.dumps(dict(
    stage="STAGE 4a -- import frozen responses",
    experiment=EXPERIMENT, executed_on="oneai.ourcloud.ou.edu",
    rule=("a frozen response is copied into this folder only when its recorded "
          "prompt_sha256 equals the digest of this folder's freshly built prompt "
          "for the same task; the source folder is never read afterwards"),
    sources_searched=SOURCES,
    imported_combinations=records,
    imported_units=len(records) * N_TASKS,
    to_generate_combinations=fresh,
    to_generate_units=len(fresh) * N_TASKS,
    model_called=False), indent=2) + "\n")

print("\nimported %d combinations (%d units); %d combinations to generate (%d units)" % (
    len(imported), len(imported)*N_TASKS, len(fresh), len(fresh)*N_TASKS))
