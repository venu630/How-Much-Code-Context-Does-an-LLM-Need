#!/bin/bash
# Post-generation chain for the four held-out roots: waits for all GEN_<fam>_DONE flags, evaluates every (family, set) with P evaluators in
# total on the otherwise idle machine, then per root: timeout triage, recheck pass 1 (P1), restore; NO pass 2 (user decision 2026-11-28);
# final counts, audits, POST DONE. usage: run_heldout_post.sh [P_EVAL=6] [P1=6]
set -u
source ~/paper_a/bin/activate
PE=${1:-6}; P1=${2:-6}
C=<SERVER_ROOT>; PB=~/port_bench95
declare -A DS=([qwen]=qwen205 [claude]=claude309 [gpt]=gpt200 [glm]=glm161)
LOG=$C/heldout_qwen205_v1/logs/chain_post.log
log(){ echo "[$(date -u +%FT%TZ)] $*" | tee -a $LOG; for ff in claude gpt glm; do echo "[$(date -u +%FT%TZ)] $*" >> $C/heldout_${DS[$ff]}_v1/logs/chain_post.log; done; return 0; }
root(){ echo $C/heldout_${DS[$1]}_v1; }
until [ -f $(root qwen)/logs/GEN_qwen_DONE ] && [ -f $(root claude)/logs/GEN_claude_DONE ] && [ -f $(root gpt)/logs/GEN_gpt_DONE ] && [ -f $(root glm)/logs/GEN_glm_DONE ]; do sleep 120; done
while pgrep -f "llama-server --model" > /dev/null; do sleep 60; done
log "all generation chains done; EVALUATION start (P=$PE over all families)"
UL=$C/heldout_qwen205_v1/logs/eval_units_all.txt; : > $UL
for f in qwen claude gpt glm; do python3 -c "import json;print('\n'.join('$f '+s+' $(root $f)' for s in json.load(open('$(root $f)/selection/model_subsets.json'))['$f']))" >> $UL; done
xargs -P $PE -L1 sh -c 'cd $2/scripts && python evaluate_empirical_v1.py --model $0 --categories $1 > ../logs/eval_$0_$1.log 2>&1' < $UL
for f in qwen claude gpt glm; do N=$(root $f); log "eval $f: rows $(cat $N/evaluation/$f/*/results.jsonl | wc -l) tracebacks $(grep -l Traceback $N/logs/eval_${f}_*.log 2>/dev/null | wc -l)"; done
for f in qwen claude gpt glm; do N=$(root $f); cd $N/scripts
  python $PB/probe_timeouts_v4.py $N $N/logs/timeout_triage 8 $f > $N/logs/timeout_triage.log 2>&1; log "triage $f rc=$? $(tail -n 3 $N/logs/timeout_triage.log | tr '\n' ' ')"
  cp $N/logs/timeout_triage/recheck_list.txt $N/logs/recheck_pass1.txt
  xargs -P $P1 -L1 sh -c "python evaluate_empirical_v1.py --model \$0 --categories \$1 --tasks \$2 --force > $N/logs/recheck_\$0_\$1_\$2.log 2>&1" < $N/logs/recheck_pass1.txt
  python3 -c "import json;print('\n'.join(json.load(open('$N/selection/model_subsets.json'))['$f']))" | while read s; do python evaluate_empirical_v1.py --model $f --categories $s > $N/logs/restore1_${f}_$s.log 2>&1; done
  python - <<PY > $N/logs/recheck_pass2_unresolved.txt
import json, glob
for p in sorted(glob.glob("$N/evaluation/*/*/results.jsonl")):
    for l in open(p):
        r = json.loads(l)
        if r.get("failure_classification") == "timeout" and (r.get("tests_passed") or 0) > 0: print(r["model_family"], r["ablation_variant"], r["task_id"])
PY
  log "recheck $f: pass1 $(wc -l < $N/logs/recheck_pass1.txt) units; still partial timeouts after pass 1 (unresolved, no pass 2): $(wc -l < $N/logs/recheck_pass2_unresolved.txt)"
  python - <<PY | tee -a $LOG
import json,glob,collections
c=collections.Counter(); n=0
for p in glob.glob("$N/evaluation/$f/*/results.jsonl"):
    for l in open(p):
        r=json.loads(l); n+=1; c["correct" if r["fully_correct"] else (r.get("failure_classification") or "unknown")]+=1
print("[final] $f rows=%d %s"%(n,dict(c)))
PY
  python audit_empirical_v1.py > $N/logs/audit_empirical_v1.log 2>&1; log "audit $f rc=$? $(tail -1 $N/logs/audit_empirical_v1.log)"
done
log "POST DONE"
