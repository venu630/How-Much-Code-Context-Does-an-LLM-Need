#!/bin/bash
# Full run, part B (after the interpreter fix). Resumable: every stage skips finished units.
# Changes vs run_full_1212.sh: every program execution (validation, input generation, mutation, judging) uses
# $B/venv_prog/bin/python (numpy/scipy/numba/networkx available) with PYTHONHASHSEED=0. Generation processes from
# part A keep running untouched (pids in logs/full_generation_<fam>.pid).
C=<SERVER_ROOT>; B=$C/benchmark_1212_v1; cd $B
source ~/paper_a/bin/activate; V=venv_tr/bin/python; ENV=$C/dataset/configs/secrets/claude.env
export PROG_PYTHON=$B/venv_prog/bin/python
log(){ echo "[$(date -u +%FT%TZ)] $*"; }
log "RUN B start: program interpreter $PROG_PYTHON, PYTHONHASHSEED=0 for every program execution"

# 1. rewrite strategies for the rejected-but-runnable problems (previous attempt failed only because numpy etc. were missing)
RERUN=$(python3 -c "import json; print(','.join(json.load(open('logs/rejected_triage.json'))['rerun']))")
mkdir -p strategies_superseded_run0
for p in ${RERUN//,/ }; do [ -d strategies/$p ] && [ ! -d strategies_superseded_run0/$p ] && mv strategies/$p strategies_superseded_run0/$p; done
log "strategies rerun start: $RERUN"
$V -u scripts/write_strategies_opus.py --env-file $ENV --workers 10 --pids $RERUN > logs/full_strategies_rerun.log 2>&1 &
PW=$!

# 2. re-validate every other strategy under the new interpreter (no API calls), 10 shards
python3 - <<'PY'
import json, glob
rerun = set(json.load(open('logs/rejected_triage.json'))['rerun'])
pids = sorted(p.split('/')[1] for p in glob.glob('strategies/p*/record.json') if p.split('/')[1] not in rerun)
n = 10
for k in range(n):
    open(f'logs/revalidate_shard_{k}.txt', 'w').write(','.join(pids[k::n]))
print(len(pids), 'strategies to re-validate')
PY
log "revalidation start (10 shards)"
for k in $(seq 0 9); do
  $V -u scripts/write_strategies_opus.py --env-file $ENV --revalidate-only --pids $(cat logs/revalidate_shard_$k.txt) > logs/full_revalidate_$k.log 2>&1 &
done
wait $PW; log "strategies rerun done: $(grep -c '^\[accepted\]' logs/full_strategies_rerun.log) accepted, $(grep -c '^\[rejected\]' logs/full_strategies_rerun.log) rejected"
wait; log "revalidation done"
python3 - <<'PY'
import json, glob, collections
c = collections.Counter()
for f in glob.glob('strategies/p*/record.json'):
    r = json.load(open(f)); c[(r['final_status'], 'reachable' if r.get('mask_reachable') else 'unreachable')] += 1
print('strategies final:', dict(c))
PY

# 3. inputs (8 shards)
log "inputs start (8 shards)"
for k in 0 1 2 3 4 5 6 7; do $V -u scripts/gen_inputs_1212.py --target 200 --max-drawn 10000 --workers 12 --shard $k/8 > logs/full_inputs_$k.log 2>&1 & done; wait
log "inputs done: $(ls inputs/*/summary.json 2>/dev/null | wc -l) summaries, $(grep -l '"status": "ok"' inputs/*/summary.json 2>/dev/null | wc -l) with covering inputs"

# 4. mutation (8 shards)
log "mutation start (8 shards)"
for k in 0 1 2 3 4 5 6 7; do $V -u scripts/mutation_score_1212.py --max-mutants 30 --workers 10 --shard $k/8 > logs/full_mutation_$k.log 2>&1 & done; wait
log "mutation done: $(ls mutation/*/summary.json 2>/dev/null | wc -l) summaries"

# 5. wait for generation, then judge
log "waiting for generation"
for fam in qwen glm claude gpt; do while kill -0 $(cat logs/full_generation_$fam.pid) 2>/dev/null; do sleep 60; done; log "generation $fam: $(tail -1 logs/full_generation_$fam.log | cut -c1-100)"; done
log "judge start (4 families x 2 shards)"
for fam in qwen glm claude gpt; do for k in 0 1; do python -u scripts/judge_1212.py --family $fam --workers 6 --shard $k/2 > logs/full_judge_${fam}_$k.log 2>&1 & done; done; wait
for fam in qwen glm claude gpt; do cat results/judge_${fam}_shard0of2.jsonl results/judge_${fam}_shard1of2.jsonl > results/judge_$fam.jsonl; done; log "judge done"

# 6. determinism audit (20 units per local model, the other local server idle) and summary
log "determinism audit (20 units per local model, other server idle)"
SAMPLE=$(python3 -c "import json,random; r=[json.loads(l)['problem_id'] for l in open('manifest.jsonl')]; random.Random(7).shuffle(r); print(','.join(r[:20]))")
python -u scripts/audit_determinism_1212.py --family qwen --pids $SAMPLE --tag full_glm_idle > logs/full_audit_qwen.log 2>&1
python -u scripts/audit_determinism_1212.py --family glm --pids $SAMPLE --tag full_qwen_idle > logs/full_audit_glm.log 2>&1
log "audit: $(grep result logs/full_audit_qwen.log) $(grep result logs/full_audit_glm.log)"
python3 -c "import json; print(','.join(json.loads(l)['problem_id'] for l in open('manifest.jsonl')))" > pilot/all_pids.txt
python3 scripts/pilot_summary.py pilot/all_pids.txt full1212 > logs/full_summary.log 2>&1; log "FULL RUN DONE"
