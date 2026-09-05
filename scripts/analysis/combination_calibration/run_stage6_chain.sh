#!/bin/bash
# Wait on the generation PID (not a pgrep pattern: a pattern would match this
# script own command line and the loop could never exit), then evaluate and
# analyse. Both downstream steps are resume-safe.
cd /ourdisk/hpc/synergy/research6302/dont_archive/qwen_combination_error_calibration
PID=$(cat logs/generation.pid)
while kill -0 "$PID" 2>/dev/null; do sleep 20; done
source ~/paper_a/bin/activate
echo GENERATION_DONE
python3 scripts/evaluate_combination_v1.py --batch calibration --subsets all
echo EVALUATION_DONE
python3 scripts/stage6_analyse_combination_results_v1.py --batch calibration
echo "ANALYSIS_DONE rc=$?"
