#!/bin/bash
# Tail of run_lcz_post.sh for longcodezip_bench95_beta71_v1 after recheck pass 2 was stopped by the user (2026-11-28 02:36 UTC,
# 14 of 28 units finished): restore results.jsonl from the per-task caches, final counts, audits, stage 5, stage 6, POST DONE.
set -u
source ~/paper_a/bin/activate
C=<SERVER_ROOT>
N=$C/longcodezip_bench95_beta71_v1; LOG=$N/logs/chain_post.log
log(){ echo "[$(date -u +%FT%TZ)] $*" | tee -a $LOG; return 0; }
cd $N/scripts
DONE2=$(ls $N/logs/recheck2_*.log 2>/dev/null | xargs grep -l "\[category\]" 2>/dev/null | wc -l)
log "pass2 STOPPED by user decision after $DONE2 of $(wc -l < $N/logs/recheck_pass2.txt) units (remaining units keep their pass-1 timeout verdict); restore from caches"
awk -F, 'NR>1 {print $1, $2}' $N/selection/lcz_configurations.csv | while read f s; do python evaluate_empirical_v1.py --model $f --categories $s > $N/logs/restore2_${f}_$s.log 2>&1; done
log "restore2 done: rows $(cat $N/evaluation/*/*/results.jsonl | wc -l)"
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
