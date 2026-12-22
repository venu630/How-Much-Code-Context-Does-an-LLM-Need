#!/bin/bash
# Post-generation chain for empirical_bench95_v1: waits for both generation chains, evaluates (two models at a time,
# four evaluators each), timeout triage (probe_timeouts_v4) + recheck passes, integrity audit, stages 5/6/6b, POST DONE.
set -u
source ~/paper_a/bin/activate
P=~/port_bench95
C=<SERVER_ROOT>
N=$C/empirical_bench95_v1; LOG=$N/logs/chain_post.log
log(){ echo "[$(date -u +%FT%TZ)] $*" | tee -a $LOG; }
subs(){ python3 -c "import json;print('\n'.join(json.load(open('$N/selection/model_subsets.json'))['$1']))"; }
cd $N/scripts
until [ -f $N/logs/GEN_API_DONE ] && [ -f $N/logs/GEN_LOCAL_DONE ]; do sleep 120; done
log "both generation chains done; EVALUATION start"
for pair in "qwen claude" "gpt glm"; do
  for f in $pair; do subs $f | xargs -P 4 -I{} sh -c "python evaluate_empirical_v1.py --model $f --categories {} > $N/logs/eval_${f}_{}.log 2>&1" & done
  wait
done
for f in qwen claude gpt glm; do log "eval $f: rows $(cat $N/evaluation/$f/*/results.jsonl | wc -l) tracebacks $(grep -l Traceback $N/logs/eval_${f}_*.log 2>/dev/null | wc -l)"; done
python $P/probe_timeouts_v4.py $N $N/logs/timeout_triage 8 qwen,claude,gpt,glm > $N/logs/timeout_triage.log 2>&1; log "triage rc=$? $(tail -n 3 $N/logs/timeout_triage.log | tr '\n' ' ')"
cp $N/logs/timeout_triage/recheck_list.txt $N/logs/recheck_pass1.txt
xargs -P 6 -L1 sh -c 'python evaluate_empirical_v1.py --model $0 --categories $1 --tasks $2 --force > '"$N"'/logs/recheck_$0_$1_$2.log 2>&1' < $N/logs/recheck_pass1.txt
for f in qwen claude gpt glm; do for s in $(subs $f); do python evaluate_empirical_v1.py --model $f --categories $s > $N/logs/restore1_${f}_$s.log 2>&1; done; done
python - <<PY > $N/logs/recheck_pass2.txt
import json,glob
for p in sorted(glob.glob("$N/evaluation/*/*/results.jsonl")):
    for l in open(p):
        r=json.loads(l)
        if r.get("failure_classification")=="timeout" and (r.get("tests_passed") or 0)>0: print(r["model_family"], r["ablation_variant"], r["task_id"])
PY
log "recheck: pass1 $(wc -l < $N/logs/recheck_pass1.txt) units, pass2 (serial) $(wc -l < $N/logs/recheck_pass2.txt) units"
while read fam sub tid; do [ -z "$fam" ] && continue; python evaluate_empirical_v1.py --model $fam --categories $sub --tasks $tid --force > $N/logs/recheck2_${fam}_${sub}_${tid}.log 2>&1; done < $N/logs/recheck_pass2.txt
for f in qwen claude gpt glm; do for s in $(subs $f); do python evaluate_empirical_v1.py --model $f --categories $s > $N/logs/restore2_${f}_$s.log 2>&1; done; done
for f in qwen claude gpt glm; do python - <<PY | tee -a $LOG
import json,glob,collections
c=collections.Counter(); n=0
for p in glob.glob("$N/evaluation/$f/*/results.jsonl"):
    for l in open(p):
        r=json.loads(l); n+=1; c["correct" if r["fully_correct"] else (r.get("failure_classification") or "unknown")]+=1
print("[final] $f rows=%d %s"%(n,dict(c)))
PY
done
python audit_empirical_v1.py > $N/logs/audit_empirical_v1.log 2>&1; log "audit rc=$? $(tail -1 $N/logs/audit_empirical_v1.log)"
python stage5_empirical_error.py > $N/logs/stage5.log 2>&1; log "stage5 rc=$?"; grep "^==" $N/logs/stage5.log | tee -a $LOG
python stage6_tokens.py --model all > $N/logs/stage6_tokens.log 2>&1; log "stage6 tokens rc=$? $(tail -1 $N/logs/stage6_tokens.log)"
python stage6_final_table.py > $N/logs/stage6_table.log 2>&1; log "stage6 table rc=$?"; grep "^==" $N/logs/stage6_table.log | tee -a $LOG
log "POST DONE"
