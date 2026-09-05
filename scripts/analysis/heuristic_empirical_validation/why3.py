import csv, json, collections
from pathlib import Path
R=Path("/ourdisk/hpc/synergy/research6302/dont_archive")
NEW=R/"heuristic_empirical_validation_v1"; KIT=R/"common_solved_kit"
AB=R/"ablation_dataset"; TC=AB/"token_counts_v1"
MARKER="Python program:\n"+"`"*3+"python\n"; SUFFIX="\n"+"`"*3+"\n"
man=[json.loads(l) for l in (KIT/"dataset/manifest.jsonl").read_text().splitlines() if l.strip()]
tids=[r["task_id"] for r in man]
cfg=json.loads((TC/"configs/qwen_tokenizer.json").read_text())
from transformers import AutoTokenizer
tok=AutoTokenizer.from_pretrained(cfg["identifier"],revision=cfg["revision"],local_files_only=True)
cnt=lambda s: len(tok.encode(s,add_special_tokens=False))

vis={}; 
for t in tids:
    p=(KIT/"prompts"/t/"prompt.txt").read_text()
    vis[t]=p[p.index(MARKER)+len(MARKER):p.rindex(SUFFIX)]
T_masked=sum(cnt((KIT/"dataset/tasks"/t/"masked.py").read_text()) for t in tids)
T_vis=sum(cnt(vis[t]) for t in tids)
print("tokens(masked.py) = %d   tokens(prompt visible) = %d   delta = %d"%(T_masked,T_vis,T_masked-T_vis))
print()
rel=collections.defaultdict(dict)
for r in csv.DictReader((TC/"results/ablation_token_counts_long.csv").open()):
    if r["model_family"]=="qwen" and r["count_success"]=="True":
        rel[int(r["category_number"])][r["task_id"]]=int(r["ablated_token_count"])
ck=collections.defaultdict(dict)
for l in (NEW/"token_counts/ablated_token_checkpoint.jsonl").read_text().splitlines():
    if l.strip():
        d=json.loads(l)
        if d["model_family"]=="qwen": ck[d["subset_id"]][d["task_id"]]=d["ablated_tokens"]
D=T_masked-T_vis
print("%-24s %3s %10s %10s %8s %10s %10s"%("QWEN SUBSET","|S|","TOK_sum","TOK_act","d_tok","artifact","residual"))
for sub in sorted(ck,key=lambda s:len(s.split('_'))-1):
    cats=[int(x) for x in sub.replace("sub_","").split("_")]
    ts=sum(T_masked-sum(rel[c][t] for t in tids) for c in cats)
    ta=T_masked-sum(ck[sub][t] for t in tids)
    art=-(len(cats)-1)*D
    print("%-24s %3d %10d %10d %+8d %10d %+10d"%(sub,len(cats),ts,ta,ta-ts,art,(ta-ts)-art))
