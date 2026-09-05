#!/usr/bin/env python3
"""
STAGE 6 -- empirical Qwen token reduction for the two unique TMEB(E=10 pp)
combinations.

LINEAGE
  derived : heuristic_empirical_validation_v1/scripts/stage8_tokens.py
  changes : restricted to Qwen and to this experiment's two combinations.
            The counting mechanism, the baseline definition and the
            baseline/ablated convention are unchanged.

MECHANISM  Qwen/Qwen3-Coder-Next AutoTokenizer, add_special_tokens=False,
           revision pinned from ablation_dataset/token_counts_v1/configs/
           qwen_tokenizer.json. The payload is the raw visible Python source
           string and nothing else. No other model's tokenizer is used.

BASELINE   B = sum over the 56 tasks of the Qwen token count of the ORIGINAL
           masked.py, re-verified here against token_counts_v1/results/
           baseline_validation.csv. B = 54976. This is the same corrected
           baseline definition as the latest Qwen token experiment.

           The ablated side is counted on visible_code_ablated.py. The prompt
           fence strips trailing newlines, so an ablated file can differ from
           masked.py by trailing whitespace alone. That asymmetry is part of
           the frozen published methodology that t_i was built on and is
           reproduced, not "fixed" -- changing it would make the calculated
           and empirical percentages incomparable.

    T_empirical(S) = B - A_tokens(S)
    R_empirical(S) = 100 * T_empirical(S) / B
    T_calculated(S) = sum_{i in S} t_i        (from Stage 1 / Stage 2)
"""
import csv, hashlib, json, os, sys
from datetime import datetime, timezone
from pathlib import Path

R   = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
KIT = R / "common_solved_kit"
TC  = R / "ablation_dataset/token_counts_v1"
NEW = R / "qwen_tmeb_budgetsweep_empirical"
sys.dont_write_bytecode = True

DOC_B = 54976
MARKER = "Python program:\n" + "`"*3 + "python\n"
SUFFIX = "\n" + "`"*3 + "\n"
CKPT = NEW / "token_counts/ablated_token_checkpoint.jsonl"

def sha(t): return hashlib.sha256(t.encode("utf-8")).hexdigest()

def main():
    # ---- baseline B, re-verified ------------------------------------------
    bv = list(csv.DictReader((TC/"results/baseline_validation.csv").open()))
    assert len(bv) == 56, len(bv)
    B = sum(int(r["qwen_tokens"]) for r in bv)
    if B != DOC_B:
        raise SystemExit("baseline mismatch %d != %d" % (B, DOC_B))
    print("baseline re-verified: B = %d Qwen tokens over 56 original masked.py" % B)

    man = [json.loads(l) for l in (KIT/"dataset/manifest.jsonl").read_text().splitlines() if l.strip()]
    tids = [r["task_id"] for r in man]
    assert len(tids) == 56

    # ---- convention check, inherited from the released experiment ----------
    kinds = {}
    for tid in tids:
        p_ = (KIT/"prompts"/tid/"prompt.txt").read_text(encoding="utf-8")
        vis = p_[p_.index(MARKER)+len(MARKER):p_.rindex(SUFFIX)]
        mk = (KIT/"dataset/tasks"/tid/"masked.py").read_text(encoding="utf-8")
        k = "identical" if vis == mk else ("trailing-whitespace only" if vis.rstrip() == mk.rstrip() else "OTHER")
        kinds[k] = kinds.get(k, 0) + 1
    print("visible vs masked.py: " + ", ".join("%s=%d" % (k, v) for k, v in sorted(kinds.items())))
    if kinds.get("OTHER"):
        raise SystemExit("visible code differs beyond trailing whitespace; aborting")

    # ---- tokenizer, pinned revision ---------------------------------------
    cfg = json.loads((TC/"configs/qwen_tokenizer.json").read_text())
    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained(cfg["identifier"], revision=cfg["revision"],
                                        local_files_only=True)
    count = lambda t: len(tok.encode(t, add_special_tokens=False))
    print("tokenizer: %s rev %s  (%s)" % (cfg["identifier"], cfg["revision"][:12], cfg["mechanism"]))

    # ---- mechanism validation against the released single-category counts --
    rel = {}
    with (TC/"results/ablation_token_counts_long.csv").open() as f:
        for r in csv.DictReader(f):
            if r["model_family"] == "qwen" and r["count_success"] == "True":
                rel[(r["ablation_variant"], r["task_id"])] = int(r["ablated_token_count"])
    ok = bad = 0
    for (variant, tid), want in sorted(rel.items()):
        if variant not in ("01_no_import_statements", "09_no_comments",
                           "10_no_blank_lines", "11_no_whitespace_formatting"):
            continue
        p = R/"ablation_dataset/datasets"/variant/tid/"visible_code_ablated.py"
        if not p.exists(): continue
        if count(p.read_text(encoding="utf-8")) == want: ok += 1
        else:
            bad += 1
            print("  MECHANISM MISMATCH %s %s" % (variant, tid))
    print("mechanism validation vs released counts: %d/%d reproduced" % (ok, ok+bad))
    if bad: raise SystemExit("counting mechanism does not reproduce the released numbers; aborting")

    # ---- checkpointed per-task counts of the two combinations --------------
    subs = list(csv.DictReader((NEW/"selection/physical_subsets.csv").open()))
    done = {}
    CKPT.parent.mkdir(parents=True, exist_ok=True)
    if CKPT.exists():
        for l in CKPT.read_text().splitlines():
            if l.strip():
                r = json.loads(l); done[(r["subset_id"], r["task_id"])] = r

    per = {}
    with CKPT.open("a", encoding="utf-8") as ck:
        for s in subs:
            sub = s["subset_id"]; tot = 0
            for tid in tids:
                text = (NEW/"datasets"/sub/tid/"visible_code_ablated.py").read_text(encoding="utf-8")
                h = sha(text); k = (sub, tid)
                if k in done and done[k].get("code_sha256") == h:
                    tot += done[k]["ablated_tokens"]; continue
                n = count(text)
                if not isinstance(n, int) or n <= 0:
                    raise SystemExit("bad count %r for %s" % (n, k))
                ck.write(json.dumps(dict(model_family="qwen", subset_id=sub, task_id=tid,
                                         code_sha256=h, ablated_tokens=n)) + "\n")
                ck.flush(); os.fsync(ck.fileno())
                tot += n
            per[sub] = tot
            print("  %-18s ablated=%6d  removed=%6d  (%.4f%%)" % (
                sub, tot, B-tot, 100.0*(B-tot)/B), flush=True)

    out = dict(experiment="qwen_tmeb_budgetsweep_empirical",
               stage="STAGE 6 -- empirical token reduction",
               generated_at=datetime.now(timezone.utc).isoformat(),
               model="Qwen3-Coder-Next Q8_0",
               tokenizer_mechanism=cfg["mechanism"],
               tokenizer_identifier=cfg["identifier"], tokenizer_revision=cfg["revision"],
               baseline_tokens=B, baseline_definition=(
                   "sum over the 56 tasks of the Qwen token count of the ORIGINAL masked.py"),
               baseline_source=str(TC/"results/baseline_validation.csv"),
               mechanism_validation_reproduced=ok, mechanism_validation_total=ok+bad,
               visible_vs_masked_convention=kinds,
               per_combination={k: dict(ablated_tokens=v, empirical_tokens_removed=B-v,
                                        empirical_token_reduction_percent=round(100.0*(B-v)/B, 4))
                                for k, v in per.items()},
               other_model_tokenizers_used=False)
    (NEW/"audits/stage6_tokens.json").write_text(json.dumps(out, indent=2) + "\n")
    (NEW/"token_counts/stage6_ablated_totals.json").write_text(json.dumps(
        {k: dict(ablated_tokens=v, baseline_tokens=B) for k, v in per.items()}, indent=2) + "\n")
    print("\nwrote %s" % (NEW/"token_counts/stage6_ablated_totals.json"))

main()
