#!/bin/bash
# Post-generation chain for longcodezip_bench95_beta71_v1: waits for both generation chains, evaluates all 40 (family, config) units lists with 6
# evaluators in total on the otherwise idle machine, then the three-step timeout protocol (triage, pass 1 P6, pass 2 P3), restores,
# final counts, audits, stage 5, stage 6, POST DONE. usage: run_lcz_post.sh [P_EVAL=6] [P1=6] [P2=3]
set -u
source ~/paper_a/bin/activate
PE=${1:-6}; P1=${2:-6}; P2=${3:-3}
C=<SERVER_ROOT>; PB=~/port_bench95
N=$C/longcodezip_bench95_beta71_v1; LOG=$N/logs/chain_post.log
log(){ echo "[$(date -u +%FT%TZ)] $*" | tee -a $LOG; return 0; }
cd $N/scripts
until [ -f $N/logs/GEN_API_DONE ] && [ -f $N/logs/GEN_LOCAL_DONE ]; do sleep 120; done
log "both generation chains done; EVALUATION start (P=$PE over all families)"
awk -F, 'NR>1 {print $1, $2}' $N/selection/lcz_configurations.csv | xargs -P $PE -L1 sh -c "python evaluate_empirical_v1.py --model \$0 --categories \$1 > $N/logs/eval_\$0_\$1.log 2>&1"
log "eval done: rows $(cat $N/evaluation/*/*/results.jsonl | wc -l) tracebacks $(grep -l Traceback $N/logs/eval_*.log 2>/dev/null | wc -l)"
python $PB/probe_timeouts_v4.py $N $N/logs/timeout_triage 8 qwen,claude,gpt,glm > $N/logs/timeout_triage.log 2>&1; log "triage rc=$? $(tail -n 3 $N/logs/timeout_triage.log | tr '\n' ' ')"
cp $N/logs/timeout_triage/recheck_list.txt $N/logs/recheck_pass1.txt
xargs -P $P1 -L1 sh -c "python evaluate_empirical_v1.py --model \$0 --categories \$1 --tasks \$2 --force > $N/logs/recheck_\$0_\$1_\$2.log 2>&1" < $N/logs/recheck_pass1.txt
awk -F, 'NR>1 {print $1, $2}' $N/selection/lcz_configurations.csv | while read f s; do python evaluate_empirical_v1.py --model $f --categories $s > $N/logs/restore1_${f}_$s.log 2>&1; done
python - <<PY > $N/logs/recheck_pass2.txt
import json, glob
for p in sorted(glob.glob("$N/evaluation/*/*/results.jsonl")):
    for l in open(p):
        r = json.loads(l)
        if r.get("failure_classification") == "timeout" and (r.get("tests_passed") or 0) > 0: print(r["model_family"], r["ablation_variant"], r["task_id"])
PY
log "recheck: pass1 $(wc -l < $N/logs/recheck_pass1.txt) units, pass2 $(wc -l < $N/logs/recheck_pass2.txt) units (P=$P2)"
if [ "$P2" -gt 0 ]; then
  xargs -P $P2 -L1 sh -c "python evaluate_empirical_v1.py --model \$0 --categories \$1 --tasks \$2 --force > $N/logs/recheck2_\$0_\$1_\$2.log 2>&1" < $N/logs/recheck_pass2.txt
  awk -F, 'NR>1 {print $1, $2}' $N/selection/lcz_configurations.csv | while read f s; do python evaluate_empirical_v1.py --model $f --categories $s > $N/logs/restore2_${f}_$s.log 2>&1; done
  log "pass2 done; restore2 done"
fi
for f in qwen claude gpt glm; do python - <<PY | tee -a $LOG
import json,glob,collections
c=collections.Counter(); n=0
for p in glob.glob("$N/evaluation/$f/*/results.jsonl"):
    for l in open(p):
        r=json.loads(l); n+=1; c["correct" if r["fully_correct"] else (r.get("failure_classification") or "unknown")]+=1
print("[final] $f rows=%d %s"%(n,dict(c)))
PY
python audit_lcz_bench95.py $f > $N/logs/audit_$f.log 2>&1; log "audit $f rc=$? $(tail -1 $N/logs/audit_$f.log)"; done
python stage5_lcz_error_bench95.py > $N/logs/stage5.log 2>&1; log "stage5 rc=$?"
export HF_HOME=$C/hf_cache; python stage6_lcz_tokens_bench95.py > $N/logs/stage6_tokens.log 2>&1; log "stage6 tokens rc=$? $(tail -1 $N/logs/stage6_tokens.log)"
log "POST DONE"
