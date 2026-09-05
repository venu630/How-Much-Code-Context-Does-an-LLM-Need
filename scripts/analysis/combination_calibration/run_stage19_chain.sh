#!/bin/bash
cd /ourdisk/hpc/synergy/research6302/dont_archive/qwen_combination_error_calibration
PID=$(cat logs/generation_empirical.pid)
kill -0 "$PID" 2>/dev/null || { echo "ABORT: PID $PID not alive"; exit 1; }
tr "\0" " " < /proc/$PID/cmdline | grep -q generate_qwen_combination_v1.py || { echo ABORT_NOT_GENERATOR; exit 1; }
echo "waiting on generator PID $PID"
while kill -0 "$PID" 2>/dev/null; do sleep 15; done
for d in empirical_verification/manifests/*_manifest_final56.jsonl; do
  s=$(basename "$d" _manifest_final56.jsonl)
  n=$(ls empirical_verification/raw_outputs/$s/*/raw_completion.txt 2>/dev/null | wc -l)
  [ "$n" -eq 56 ] || { echo "ABORT: $s has $n/56"; exit 1; }
done
source ~/paper_a/bin/activate
echo GENERATION_DONE
python3 scripts/evaluate_combination_v1.py --batch empirical_verification --subsets all
echo EVALUATION_DONE
python3 scripts/stage6_analyse_combination_results_v1.py --batch empirical_verification \
        --out empirical_verification/qwen_empirical_verification_combination_results_v1.csv
echo ANALYSIS_DONE
python3 scripts/stage19_verify_optimizer_v1.py
echo "STAGE19_DONE rc=$?"
