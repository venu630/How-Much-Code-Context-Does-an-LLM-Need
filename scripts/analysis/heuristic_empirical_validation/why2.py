import csv, json, collections
from pathlib import Path
R=Path("/ourdisk/hpc/synergy/research6302/dont_archive")
NEW=R/"heuristic_empirical_validation_v1"; KIT=R/"common_solved_kit"; AB=R/"ablation_dataset"
VAR={1:"01_no_import_statements",2:"02_no_global_declarations",3:"03_no_function_class_signatures",
 4:"04_no_conditional_headers",5:"05_no_loop_headers",6:"06_no_io_statements",
 7:"07_no_return_control_transfer",8:"08_no_assignment_expression_operations",
 9:"09_no_comments",10:"10_no_blank_lines",11:"11_no_whitespace_formatting"}
MARKER="Python program:\n"+"`"*3+"python\n"; SUFFIX="\n"+"`"*3+"\n"
man=[json.loads(l) for l in (KIT/"dataset/manifest.jsonl").read_text().splitlines() if l.strip()]
tids=[r["task_id"] for r in man]

masked={t:(KIT/"dataset/tasks"/t/"masked.py").read_text() for t in tids}
vis={}
for t in tids:
    p=(KIT/"prompts"/t/"prompt.txt").read_text()
    vis[t]=p[p.index(MARKER)+len(MARKER):p.rindex(SUFFIX)]
delta=sum(len(masked[t])-len(vis[t]) for t in tids)
print("chars(masked.py) - chars(prompt visible), summed over 56 tasks = %d"%delta)
print("  -> this is the constant the additive sum double-counts, once per extra category\n")

sing={c:{t:len((AB/"datasets"/VAR[c]/t/"visible_code_ablated.py").read_text()) for t in tids} for c in VAR}
ck=collections.defaultdict(dict)
for l in (NEW/"token_counts/ablated_token_checkpoint.jsonl").read_text().splitlines():
    if l.strip():
        d=json.loads(l)
        if d["model_family"]=="qwen": ck[d["subset_id"]][d["task_id"]]=d["ablated_tokens"]

print("%-24s %4s %12s %12s %8s"%("QWEN SUBSET","|S|","CHAR_sum*","CHAR_act*","d_char*"))
print("  (* both measured against the SAME fence-stripped visible baseline)")
for sub in sorted(ck,key=lambda s:len(s.split('_'))-1):
    cats=[int(x) for x in sub.replace("sub_","").split("_")]
    cs=ca=0
    for t in tids:
        v=len(vis[t])
        cs+=sum(v-sing[c][t] for c in cats)
        ca+=v-len((NEW/"datasets"/sub/t/"visible_code_ablated.py").read_text())
    print("%-24s %4d %12d %12d %+8d"%(sub,len(cats),cs,ca,ca-cs))
