#!/bin/bash
cd /ourdisk/hpc/synergy/research6302/dont_archive/qwen_combination_error_calibration
PID=$(cat logs/generation_validation.pid)
kill -0 "$PID" 2>/dev/null || { echo "ABORT: PID $PID not alive"; exit 1; }
tr "\0" " " < /proc/$PID/cmdline | grep -q generate_qwen_combination_v1.py || { echo "ABORT: PID is not the generator"; exit 1; }
echo "waiting on generator PID $PID"
while kill -0 "$PID" 2>/dev/null; do sleep 15; done
for d in validation/manifests/*_manifest_final56.jsonl; do
  s=$(basename "$d" _manifest_final56.jsonl)
  n=$(ls validation/raw_outputs/$s/*/raw_completion.txt 2>/dev/null | wc -l)
  [ "$n" -eq 56 ] || { echo "ABORT: $s has $n/56"; exit 1; }
done
source ~/paper_a/bin/activate
echo GENERATION_DONE
python3 scripts/evaluate_combination_v1.py --batch validation --subsets all
echo EVALUATION_DONE
python3 scripts/stage6_analyse_combination_results_v1.py --batch validation \
        --out validation/qwen_validation_combination_results_v1.csv
echo ANALYSIS_DONE
python3 scripts/stage11_validate_frozen_surrogate_v1.py
echo "STAGE11_DONE rc=$?"
