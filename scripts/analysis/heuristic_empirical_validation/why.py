import csv, json, collections
from pathlib import Path
R=Path("/ourdisk/hpc/synergy/research6302/dont_archive")
NEW=R/"heuristic_empirical_validation_v1"; KIT=R/"common_solved_kit"
AB=R/"ablation_dataset"; TC=AB/"token_counts_v1"
VAR={1:"01_no_import_statements",2:"02_no_global_declarations",3:"03_no_function_class_signatures",
 4:"04_no_conditional_headers",5:"05_no_loop_headers",6:"06_no_io_statements",
 7:"07_no_return_control_transfer",8:"08_no_assignment_expression_operations",
 9:"09_no_comments",10:"10_no_blank_lines",11:"11_no_whitespace_formatting"}
man=[json.loads(l) for l in (KIT/"dataset/manifest.jsonl").read_text().splitlines() if l.strip()]
tids=[r["task_id"] for r in man]

# per-task, per-category CHARS removed (single-category, released datasets)
base_chars={t:len((KIT/"dataset/tasks"/t/"masked.py").read_text()) for t in tids}
sing_chars=collections.defaultdict(dict)
for c,v in VAR.items():
    for t in tids:
        p=AB/"datasets"/v/t/"visible_code_ablated.py"
        sing_chars[c][t]=len(p.read_text())

# per-task, per-category TOKENS removed (qwen), from the released long table
tok=collections.defaultdict(dict)
for r in csv.DictReader((TC/"results/ablation_token_counts_long.csv").open()):
    if r["model_family"]=="qwen" and r["count_success"]=="True":
        tok[int(r["category_number"])][r["task_id"]]=(int(r["baseline_token_count"]),int(r["ablated_token_count"]))

ck=collections.defaultdict(dict)
for l in (NEW/"token_counts/ablated_token_checkpoint.jsonl").read_text().splitlines():
    if l.strip():
        d=json.loads(l)
        if d["model_family"]=="qwen": ck[d["subset_id"]][d["task_id"]]=d["ablated_tokens"]

print("%-24s %10s %10s %8s | %10s %10s %8s"%("QWEN SUBSET","CHAR_sum","CHAR_act","d_char","TOK_sum","TOK_act","d_tok"))
for sub in sorted(ck):
    cats=[int(x) for x in sub.replace("sub_","").split("_")]
    cs=ca=ts=ta=0
    for t in tids:
        b=base_chars[t]
        cs += sum(b - sing_chars[c][t] for c in cats)                    # additive char removal
        ca += b - len((NEW/"datasets"/sub/t/"visible_code_ablated.py").read_text())
        bt = tok[cats[0]][t][0]
        ts += sum(bt - tok[c][t][1] for c in cats)                       # additive token removal
        ta += bt - ck[sub][t]
    print("%-24s %10d %10d %+8d | %10d %10d %+8d"%(sub,cs,ca,ca-cs,ts,ta,ta-ts))
