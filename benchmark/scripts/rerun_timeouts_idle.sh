#!/bin/bash
# Re-run on the idle machine: (a) judge tasks whose verdict involved a final timeout, (b) all mutation scores (timeouts counted as kills).
C=<SERVER_ROOT>; B=$C/benchmark_1212_v1; cd $B
source ~/paper_a/bin/activate; V=venv_tr/bin/python; export PROG_PYTHON=$B/venv_prog/bin/python
log(){ echo "[$(date -u +%FT%TZ)] $*"; }
log "IDLE RERUN start"
[ -d mutation_run_c_loaded ] || cp -r mutation mutation_run_c_loaded
for fam in qwen glm claude gpt; do [ -f results/judge_$fam.jsonl.bak_loaded ] || cp results/judge_$fam.jsonl results/judge_$fam.jsonl.bak_loaded; done
for fam in qwen glm claude gpt; do
  PIDS=$(python3 -c "
import json
rs=[json.loads(l) for l in open('results/judge_$fam.jsonl')]
print(','.join(sorted(r['problem_id'] for r in rs if r.get('timeouts_final'))))")
  log "rejudge $fam: $(echo $PIDS | tr ',' '\n' | wc -l) tasks"
  python -u scripts/judge_1212.py --family $fam --force --pids $PIDS --workers 4 > logs/rejudge_timeouts_$fam.log 2>&1 &
done
for k in 0 1 2 3; do $V -u scripts/mutation_score_1212.py --max-mutants 30 --workers 6 --shard $k/4 --force > logs/remutation_$k.log 2>&1 & done
wait
log "IDLE RERUN DONE: $(for fam in qwen glm claude gpt; do printf '%s %s ' $fam $(grep -c '^\[correct\]' logs/rejudge_timeouts_$fam.log); done)"
