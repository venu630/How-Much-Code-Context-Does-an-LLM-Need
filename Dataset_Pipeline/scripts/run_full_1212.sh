#!/bin/bash
# Full run on all 1,212 problems (pilot settings). Resumable: every stage skips finished units.
C=<SERVER_ROOT>; B=$C/benchmark_1212_v1; cd $B
source ~/paper_a/bin/activate; V=venv_tr/bin/python; ENV=$C/dataset/configs/secrets/claude.env
log(){ echo "[$(date -u +%FT%TZ)] $*"; }
log "generation start (4 families in parallel)"
for fam in qwen glm claude gpt; do nohup python -u scripts/generate_1212.py --family $fam > logs/full_generation_$fam.log 2>&1 < /dev/null & echo $! > logs/full_generation_$fam.pid; done
log "strategies start"; $V -u scripts/write_strategies_opus.py --env-file $ENV --workers 20 > logs/full_strategies.log 2>&1; log "strategies done: $(tail -c 300 strategies/strategies_report.json | tr -d '\n')"
log "inputs start (8 shards)"; for k in 0 1 2 3 4 5 6 7; do $V -u scripts/gen_inputs_1212.py --target 200 --max-drawn 10000 --workers 12 --shard $k/8 > logs/full_inputs_$k.log 2>&1 & done; wait; log "inputs done"
log "mutation start (8 shards)"; for k in 0 1 2 3 4 5 6 7; do $V -u scripts/mutation_score_1212.py --max-mutants 30 --workers 10 --shard $k/8 > logs/full_mutation_$k.log 2>&1 & done; wait; log "mutation done"
log "waiting for generation"; for fam in qwen glm claude gpt; do while kill -0 $(cat logs/full_generation_$fam.pid) 2>/dev/null; do sleep 60; done; log "generation $fam: $(tail -1 logs/full_generation_$fam.log | cut -c1-100)"; done
log "judge start (4 families x 2 shards)"; for fam in qwen glm claude gpt; do for k in 0 1; do python -u scripts/judge_1212.py --family $fam --workers 6 --shard $k/2 > logs/full_judge_${fam}_$k.log 2>&1 & done; done; wait
for fam in qwen glm claude gpt; do cat results/judge_${fam}_shard0of2.jsonl results/judge_${fam}_shard1of2.jsonl > results/judge_$fam.jsonl; done; log "judge done"
log "determinism audit (20 units per local model, other server idle)"; SAMPLE=$(python3 -c "import json,random; r=[json.loads(l)['problem_id'] for l in open('manifest.jsonl')]; random.Random(7).shuffle(r); print(','.join(r[:20]))")
python -u scripts/audit_determinism_1212.py --family qwen --pids $SAMPLE --tag full_glm_idle > logs/full_audit_qwen.log 2>&1; python -u scripts/audit_determinism_1212.py --family glm --pids $SAMPLE --tag full_qwen_idle > logs/full_audit_glm.log 2>&1
log "audit: $(grep result logs/full_audit_qwen.log) $(grep result logs/full_audit_glm.log)"
python3 -c "import json; print(','.join(json.loads(l)['problem_id'] for l in open('manifest.jsonl')))" > pilot/all_pids.txt
python3 scripts/pilot_summary.py pilot/all_pids.txt full1212 > logs/full_summary.log 2>&1; log "FULL RUN DONE"
