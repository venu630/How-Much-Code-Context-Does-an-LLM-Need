#!/bin/bash
# pilot stage A: strategies -> inputs -> mutation score for the 10 pilot problems
C=<SERVER_ROOT>; B=$C/benchmark_1212_v1; cd $B
PIDS=$(cat pilot/pilot10_pids.txt)
echo "=== strategies $(date -u)"; venv_tr/bin/python -u scripts/write_strategies_opus.py --env-file $C/dataset/configs/secrets/claude.env --pids $PIDS --workers 10
echo "=== inputs $(date -u)"; venv_tr/bin/python -u scripts/gen_inputs_1212.py --pids $PIDS --target 200 --max-drawn 10000 --workers 40
echo "=== mutation $(date -u)"; venv_tr/bin/python -u scripts/mutation_score_1212.py --pids $PIDS --max-mutants 30 --workers 30
echo "STAGE A DONE $(date -u)"
