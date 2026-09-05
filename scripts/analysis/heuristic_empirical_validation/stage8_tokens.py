#!/usr/bin/env python3
"""
STAGE 8 -- actual token reduction per model-specific combination.

Each model is counted with ITS OWN validated mechanism, exactly as recorded in
ablation_dataset/token_counts_v1/configs/:
  qwen   Qwen/Qwen3-Coder-Next AutoTokenizer,  add_special_tokens=False
  glm    zai-org/GLM-4.5-Air   AutoTokenizer,  add_special_tokens=False
  claude anthropic messages.count_tokens, code as sole message content
  gpt    openai responses.input_tokens.count, code as sole input

No model's tokenizer is ever applied to another model. Nothing is averaged
across models. Baselines are the per-task masked.py counts already validated in
token_counts_v1/results/baseline_validation.csv (totals re-verified here).
Checkpointed so API counts are never repeated.
"""
import csv, hashlib, json, os, sys
from datetime import datetime, timezone
from pathlib import Path

R   = Path("/ourdisk/hpc/synergy/research6302/dont_archive")
KIT = R / "common_solved_kit"
TC  = R / "ablation_dataset/token_counts_v1"
NEW = R / "heuristic_empirical_validation_v1"
sys.path.insert(0, str(NEW / "scripts"))
import hev_kit_v1 as ak

MARKER = "Python program:\n" + "`"*3 + "python\n"
SUFFIX = "\n" + "`"*3 + "\n"
DOC = {"qwen": 54976, "gpt": 55011, "claude": 68472, "glm": 54355}
SHORT = {"qwen":"Qwen3-Coder-Next-Q8_0","claude":"Claude-Sonnet-4.6",
         "gpt":"GPT-5.4-mini","glm":"GLM-4.5-Air-Q5_K_M"}
CKPT = NEW / "token_counts/ablated_token_checkpoint.jsonl"

def sha(t): return hashlib.sha256(t.encode("utf-8")).hexdigest()

def main():
    # ---- baselines, re-verified ----
    bv = list(csv.DictReader((TC/"results/baseline_validation.csv").open()))
    assert len(bv) == 56
    base_tok = {m: {r["task_id"]: int(r["%s_tokens"%m]) for r in bv} for m in DOC}
    for m,v in DOC.items():
        t = sum(base_tok[m].values())
        if t != v: raise SystemExit("baseline mismatch %s %d != %d" % (m,t,v))
    print("baselines re-verified: " + "  ".join("%s=%d"%(m,DOC[m]) for m in ["qwen","claude","gpt","glm"]))

    # ---- convention check (inherited from the released experiment) ----
    # token_counts_v1 differences masked.py (baseline) against
    # visible_code_ablated.py (ablated). The prompt fence strips trailing
    # newlines, so the ablated file can differ from masked.py by trailing
    # whitespace even with nothing removed. That asymmetry is part of the
    # FROZEN published methodology and the t_i the heuristics were built on,
    # so it is reproduced here rather than "fixed" -- changing it would make
    # predicted and actual percentages incomparable.
    man=[json.loads(l) for l in (KIT/"dataset/manifest.jsonl").read_text().splitlines() if l.strip()]
    tids=[r["task_id"] for r in man]
    kinds={}
    for tid in tids:
        p_=(KIT/"prompts"/tid/"prompt.txt").read_text(encoding="utf-8")
        vis=p_[p_.index(MARKER)+len(MARKER):p_.rindex(SUFFIX)]
        mk=(KIT/"dataset/tasks"/tid/"masked.py").read_text(encoding="utf-8")
        k = "identical" if vis==mk else ("trailing-whitespace only" if vis.rstrip()==mk.rstrip() else "OTHER")
        kinds[k]=kinds.get(k,0)+1
    print("visible vs masked.py: " + ", ".join("%s=%d"%(k,v) for k,v in sorted(kinds.items())))
    if kinds.get("OTHER"): raise SystemExit("visible code differs beyond trailing whitespace; aborting")

    # ---- which (model, subset) pairs need counting ----
    need=[]
    for fam in ["qwen","claude","gpt","glm"]:
        c=ak.load_config(fam)
        for sub in ak.categories(c): need.append((fam,sub))
    print("model-subset pairs: %d  (units to count: %d)" % (len(need), len(need)*56))

    # ---- counters, built once, per family ----
    counters={}
    cfgs={}
    for fam in ["qwen","glm"]:
        cfg=json.loads((TC/("configs/%s_tokenizer.json"%fam)).read_text()); cfgs[fam]=cfg
        from transformers import AutoTokenizer
        tok=AutoTokenizer.from_pretrained(cfg["identifier"], revision=cfg["revision"], local_files_only=True)
        counters[fam]=(lambda t,_tok=tok: len(_tok.encode(t, add_special_tokens=False)))
        print("tokenizer %-6s %s rev %s" % (fam,cfg["identifier"],cfg["revision"][:12]))
    if any(f in ("claude","gpt") for f,_ in need):
        import anthropic, openai
        cfgs["claude"]=json.loads((TC/"configs/claude_token_counter.json").read_text())
        cfgs["gpt"]=json.loads((TC/"configs/gpt_token_counter.json").read_text())
        an=anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"]); oa=openai.OpenAI()
        counters["claude"]=lambda t: an.messages.count_tokens(
            model="claude-sonnet-4-6", messages=[{"role":"user","content":t}]).input_tokens
        counters["gpt"]=lambda t: oa.responses.input_tokens.count(
            model="gpt-5.4-mini", input=t).input_tokens
        print("api counters ready: claude messages.count_tokens, gpt responses.input_tokens.count")

    # ---- mechanism validation: recount released single-category variants and
    # compare against token_counts_v1/results/ablation_token_counts_long.csv ----
    import collections
    rel=collections.defaultdict(dict)
    with (TC/"results/ablation_token_counts_long.csv").open() as f:
        for r in csv.DictReader(f):
            if r["count_success"]=="True":
                rel[r["model_family"]][(r["ablation_variant"],r["task_id"])]=int(r["ablated_token_count"])
    okv=badv=0
    for fam in counters:
        keys=[k for k in rel[fam] if k[0] in ("09_no_comments","11_no_whitespace_formatting")][:6]
        for (variant,tid) in keys:
            path=R/"ablation_dataset/datasets"/variant/tid/"visible_code_ablated.py"
            if not path.exists(): continue
            n=counters[fam](path.read_text(encoding="utf-8"))
            if n==rel[fam][(variant,tid)]: okv+=1
            else:
                badv+=1
                print("  MECHANISM MISMATCH %s %s %s: got %d expected %d"%(fam,variant,tid,n,rel[fam][(variant,tid)]))
    print("mechanism validation vs released counts: %d/%d reproduced" % (okv, okv+badv))
    if badv: raise SystemExit("counting mechanism does not reproduce the released numbers; aborting")

    # ---- checkpoint ----
    done={}
    CKPT.parent.mkdir(parents=True, exist_ok=True)
    if CKPT.exists():
        for l in CKPT.read_text().splitlines():
            if l.strip():
                r=json.loads(l); done[(r["model_family"],r["subset_id"],r["task_id"])]=r
        print("checkpoint: %d unit counts already present" % len(done))

    per={}
    with CKPT.open("a", encoding="utf-8") as ck:
        for fam,sub in need:
            tot=0
            for tid in tids:
                k=(fam,sub,tid)
                path=NEW/"datasets"/sub/tid/"visible_code_ablated.py"
                text=path.read_text(encoding="utf-8")
                s=sha(text)
                if k in done and done[k].get("code_sha256")==s:
                    tot+=done[k]["ablated_tokens"]; continue
                n=counters[fam](text)
                if not isinstance(n,int) or n<=0: raise SystemExit("bad count %r for %s"%(n,k))
                rec=dict(model_family=fam,subset_id=sub,task_id=tid,code_sha256=s,ablated_tokens=n)
                ck.write(json.dumps(rec)+"\n"); ck.flush(); os.fsync(ck.fileno())
                tot+=n
            per[(fam,sub)]=tot
            print("  %-7s %-26s ablated=%6d" % (fam,sub,tot), flush=True)

    # ---- join with heuristic predictions ----
    uq={(r["model"],"sub_"+r["category_ids"].replace("+","_")):r
        for r in csv.DictReader((NEW/"selection/model_specific_unique_combinations.csv").open())}
    heur=list(csv.DictReader((NEW/"selection/approved_40_rows.csv").open()))
    out=[]
    for (fam,sub),abl in per.items():
        u=uq[(SHORT[fam],sub)]; B=DOC[fam]
        rem=B-abl; pct=100.0*rem/B
        src=[h for h in heur if h["model"]==SHORT[fam] and "sub_"+h["category_ids"].replace("+","_")==sub]
        preds={h["predicted_token_reduction_percent"] for h in src}
        pred=float(sorted(preds)[0]) if len(preds)==1 else float(sorted(preds)[0])
        out.append(dict(model=SHORT[fam],model_family=fam,combination_id=u["combination_id"],subset_id=sub,
            category_ids=u["category_ids"],cardinality=u["cardinality"],
            tokenizer_mechanism=cfgs[fam]["mechanism"],
            baseline_tokens=B, ablated_tokens=abl, actual_tokens_removed=rem,
            actual_token_reduction_percent=round(pct,4),
            heuristic_predicted_token_reduction_percent=round(pred,4),
            token_prediction_difference_pp=round(pct-pred,4),
            predicted_tokens_removed=int(sorted({h["predicted_token_reduction"] for h in src})[0]),
            source_table_rows=u["source_table_rows"]))
    out.sort(key=lambda r:(["qwen","claude","gpt","glm"].index(r["model_family"]), -r["actual_token_reduction_percent"]))
    p=NEW/"token_counts/stage8_token_reduction.csv"
    with p.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
    print("\nwrote %s rows=%d"%(p,len(out)))
    print()
    print("%-7s %-11s %-26s %9s %9s %9s %9s %8s"%("MODEL","COMB","CATEGORIES","BASE","ABLATED","REMOVED","ACTUAL%","PRED%"))
    for r in out:
        print("%-7s %-11s %-26s %9d %9d %9d %8.2f%% %7.2f%%  d=%+.2f"%(
            r["model_family"],r["combination_id"],r["category_ids"],r["baseline_tokens"],
            r["ablated_tokens"],r["actual_tokens_removed"],r["actual_token_reduction_percent"],
            r["heuristic_predicted_token_reduction_percent"],r["token_prediction_difference_pp"]))

main()
