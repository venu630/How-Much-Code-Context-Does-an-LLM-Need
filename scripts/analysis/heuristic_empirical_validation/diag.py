import json
from pathlib import Path
R=Path("/ourdisk/hpc/synergy/research6302/dont_archive"); KIT=R/"common_solved_kit"
MARKER="Python program:\n"+"`"*3+"python\n"; SUFFIX="\n"+"`"*3+"\n"
man=[json.loads(l) for l in (KIT/"dataset/manifest.jsonl").read_text().splitlines() if l.strip()]
kinds={}
for r in man[:56]:
    tid=r["task_id"]
    p=(KIT/"prompts"/tid/"prompt.txt").read_text()
    vis=p[p.index(MARKER)+len(MARKER):p.rindex(SUFFIX)]
    mk=(KIT/"dataset/tasks"/tid/"masked.py").read_text()
    if vis==mk: k="identical"
    elif vis==mk.rstrip("\n"): k="masked has trailing newline(s); visible stripped"
    elif vis.rstrip()==mk.rstrip(): k="differ only in trailing whitespace"
    else: k="OTHER"
    kinds[k]=kinds.get(k,0)+1
    if k=="OTHER" and kinds[k]<=2:
        print("OTHER example",tid,"len vis=%d len mk=%d"%(len(vis),len(mk)))
        print(" vis tail:",repr(vis[-60:])); print(" mk  tail:",repr(mk[-60:]))
for k,v in kinds.items(): print("%4d  %s"%(v,k))
