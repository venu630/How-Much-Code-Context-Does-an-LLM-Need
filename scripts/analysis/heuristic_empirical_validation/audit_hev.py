#!/usr/bin/env python3
"""STAGE 4 independent audit: re-reads everything from disk. Trusts no in-memory state."""
import csv, hashlib, json, sys
from pathlib import Path
DA=Path("/ourdisk/hpc/synergy/research6302/dont_archive")
KIT=DA/"common_solved_kit"; NEW=DA/"heuristic_empirical_validation_v1"
MARKER="Python program:\n```python\n"; SUFFIX="\n```\n"
def sha(t): return hashlib.sha256(t.encode()).hexdigest()
bad=[]
def chk(c,m):
    if not c: bad.append(m)

man=[json.loads(l) for l in (KIT/"dataset/manifest.jsonl").read_text().splitlines() if l.strip()]
bench_ids=[r["task_id"] for r in man]
chk(len(bench_ids)==56,"benchmark task count %d"%len(bench_ids))

subs=list(csv.DictReader((NEW/"selection/physical_subsets.csv").open()))
chk(len(subs)==27,"physical subsets %d"%len(subs))

# baseline prompt material re-read from source
base={}
for tid in bench_ids:
    p=(KIT/"prompts"/tid/"prompt.txt").read_text()
    i=p.index(MARKER)+len(MARKER); j=p.rindex(SUFFIX)
    base[tid]=(p[:i],p[i:j],p[j:])

tot_variants=0
for s in subs:
    sid=s["subset_id"]; cats=[int(x) for x in s["categories"].split("+")]
    mp=NEW/"manifests"/("%s_manifest_final56.jsonl"%sid)
    chk(mp.exists(),"%s: manifest missing"%sid)
    rows=[json.loads(l) for l in mp.read_text().splitlines() if l.strip()]
    chk(len(rows)==56,"%s: manifest rows %d"%(sid,len(rows)))
    chk([r["task_id"] for r in rows]==bench_ids,"%s: task ids differ from benchmark"%sid)
    for r in rows:
        tid=r["task_id"]; pre,vis,suf=base[tid]
        code=Path(r["ablated_visible_code_path"]).read_text()
        prm =Path(r["final_prompt_path"]).read_text()
        chk(sha(code)==r["ablated_visible_code_sha256"],"%s %s: code sha"%(sid,tid))
        chk(sha(prm)==r["ablated_full_prompt_sha256"],"%s %s: prompt sha"%(sid,tid))
        chk(prm==pre+code+suf,"%s %s: prompt != prefix+code+suffix"%(sid,tid))
        chk(prm.startswith(pre) and prm.endswith(suf),"%s %s: wrapper"%(sid,tid))
        chk(sha(vis)==r["baseline_visible_code_sha256"],"%s %s: baseline visible drift"%(sid,tid))
        chk(code.count("[MASK]")==1,"%s %s: mask count %d"%(sid,tid,code.count("[MASK]")))
        chk(r["combination_categories"]==cats,"%s %s: categories"%(sid,tid))
        chk(r["combination_size"]==len(cats),"%s %s: size"%(sid,tid))
        chk(r["evaluation_target"]=="original benchmark masked.py","%s %s: eval target"%(sid,tid))
        chk(r["ablated_code_is_model_facing_context_only"] is True,"%s %s: context-only flag"%(sid,tid))
        # evaluation target integrity: original masked.py must exist, be outside NEW, and still contain the mask
        mk=Path(r["masked_path_absolute"])
        chk(mk.exists(),"%s %s: masked.py missing"%(sid,tid))
        chk(NEW not in mk.parents,"%s %s: masked.py inside experiment root"%(sid,tid))
        chk(mk.read_text().count("[MASK]")==1,"%s %s: original masked.py mask count"%(sid,tid))
        chk(code!=mk.read_text(),"%s %s: ablated == masked (would collapse eval)"%(sid,tid))
        for f in ("tests_path_absolute","description_path_absolute","ground_truth_path_absolute"):
            chk(Path(r[f]).exists(),"%s %s: missing %s"%(sid,tid,f))
        tot_variants+=1

# composition determinism across a rebuild of two subsets (re-derive, compare to disk)
sys.path.insert(0,str(DA/"qwen_combination_error_calibration/scripts"))
import combination_ownership_v1 as C
recheck=0
for s in subs[:6]+subs[-3:]:
    sid=s["subset_id"]; cats=[int(x) for x in s["categories"].split("+")]
    for tid in bench_ids[:6]:
        _pre,vis,_suf=base[tid]
        _an,own=C.compute_ownership(vis)
        out,_,_=C.transform_combination(vis,own,cats)
        disk=(NEW/"datasets"/sid/tid/"visible_code_ablated.py").read_text()
        chk(out==disk,"%s %s: rebuild differs from disk"%(sid,tid)); recheck+=1

# model-specific mapping coverage
uq=list(csv.DictReader((NEW/"selection/model_specific_unique_combinations.csv").open()))
chk(len(uq)==32,"unique model combos %d"%len(uq))
have={s["subset_id"] for s in subs}
for u in uq:
    chk("sub_"+u["category_ids"].replace("+","_") in have,"no dataset for %s %s"%(u["model"],u["category_ids"]))
mp40=list(csv.DictReader((NEW/"selection/source_row_to_execution_mapping.csv").open()))
chk(len(mp40)==40,"mapping rows %d"%len(mp40))

print("variants audited          : %d  (expect 27 x 56 = 1512)"%tot_variants)
print("rebuild-determinism checks: %d"%recheck)
print("model combos -> datasets  : %d/32 resolved"%len(uq))
print("40 source rows mapped     : %d"%len(mp40))
print()
if bad:
    print("AUDIT FAIL: %d problems"%len(bad))
    for b in bad[:40]: print("  ",b)
    sys.exit(1)
print("STAGE 4 AUDIT: PASS  (0 problems)")
