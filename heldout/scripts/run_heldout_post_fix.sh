#!/bin/bash
# Follow-up to run_heldout_post.sh: its log() reused the family loop variable, so after each family's triage the restore step hit a
# KeyError (skipped), and the final counts and audits were labelled glm. Pass 1 itself ran in the right root. This script waits for the
# chain to finish, then per family: restore results.jsonl from the per-unit caches, recompute the unresolved list, final counts, audit.
set -u
source ~/paper_a/bin/activate
C=<SERVER_ROOT>
declare -A DS=([qwen]=qwen205 [claude]=claude309 [gpt]=gpt200 [glm]=glm161)
LOGQ=$C/heldout_qwen205_v1/logs/chain_post.log
log(){ for ff in qwen claude gpt glm; do echo "[$(date -u +%FT%TZ)] $*" >> $C/heldout_${DS[$ff]}_v1/logs/chain_post.log; done; echo "[$(date -u +%FT%TZ)] $*"; return 0; }
until grep -q "POST DONE" $LOGQ; do sleep 60; done
while pgrep -f "run_heldout_post.sh" > /dev/null; do sleep 30; done
log "FIX: run_heldout_post.sh log() clobbered the family loop variable (restore skipped with KeyError, final counts/audits mislabelled); restoring every set from the per-unit caches, recomputing unresolved lists, final counts and audits"
for fam in qwen claude gpt glm; do N=$C/heldout_${DS[$fam]}_v1; cd $N/scripts
  python3 -c "import json;print('\n'.join(json.load(open('$N/selection/model_subsets.json'))['$fam']))" | while read s; do python evaluate_empirical_v1.py --model $fam --categories $s > $N/logs/restore1_${fam}_$s.log 2>&1; done
  python - <<PY > $N/logs/recheck_pass2_unresolved.txt
import json, glob
for p in sorted(glob.glob("$N/evaluation/*/*/results.jsonl")):
    for l in open(p):
        r = json.loads(l)
        if r.get("failure_classification") == "timeout" and (r.get("tests_passed") or 0) > 0: print(r["model_family"], r["ablation_variant"], r["task_id"])
PY
  log "recheck $fam: pass1 $(wc -l < $N/logs/recheck_pass1.txt) units; still partial timeouts after pass 1 (unresolved, no pass 2): $(wc -l < $N/logs/recheck_pass2_unresolved.txt)"
  python - <<PY | tee -a $N/logs/chain_post.log
import json,glob,collections
c=collections.Counter(); n=0
for p in glob.glob("$N/evaluation/$fam/*/results.jsonl"):
    for l in open(p):
        r=json.loads(l); n+=1; c["correct" if r["fully_correct"] else (r.get("failure_classification") or "unknown")]+=1
print("[final] $fam rows=%d %s"%(n,dict(c)))
PY
  python audit_empirical_v1.py > $N/logs/audit_empirical_v1.log 2>&1; log "audit $fam rc=$? $(tail -1 $N/logs/audit_empirical_v1.log)"
done
sed -i 's/for f in claude gpt glm; do echo "\[$(date -u +%FT%TZ)\] $\*" >> $C\/heldout_${DS\[$f\]}_v1\/logs\/chain_post.log; done/for ff in claude gpt glm; do echo "[$(date -u +%FT%TZ)] $*" >> $C\/heldout_${DS[$ff]}_v1\/logs\/chain_post.log; done/' ~/port_bench95/heldout/run_heldout_post.sh
log "POST FIXED DONE"
