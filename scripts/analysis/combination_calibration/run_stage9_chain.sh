#!/bin/bash
# Wait on the batch-02 generation PID, then evaluate and analyse all 26 subsets.
#
# TWO FAILURE MODES ALREADY HIT, BOTH GUARDED HERE:
#  1. a pgrep -f pattern matches this script own command line, so the wait loop
#     can never exit -> use an explicit PID instead.
#  2. the PID recorded must be the PYTHON process, not the launching wrapper.
#     A wrapper exits immediately, the wait returns at once, and evaluation
#     scores ungenerated subsets as missing_generation. So verify the PID is
#     alive AND that it is the python generator before waiting on it.
cd /ourdisk/hpc/synergy/research6302/dont_archive/qwen_combination_error_calibration
PID=$(cat logs/generation_batch02.pid)
if ! kill -0 "$PID" 2>/dev/null; then
  echo "ABORT: recorded PID $PID is not alive; refusing to evaluate possibly ungenerated subsets"
  exit 1
fi
if ! tr "\0" " " < /proc/$PID/cmdline | grep -q generate_qwen_combination_v1.py; then
  echo "ABORT: PID $PID is not the python generator"
  exit 1
fi
echo "waiting on generator PID $PID"
while kill -0 "$PID" 2>/dev/null; do sleep 20; done
# Refuse to evaluate unless every one of the 26 subsets has all 56 generations.
missing=0
for d in calibration/manifests/*_manifest_final56.jsonl; do
  s=$(basename "$d" _manifest_final56.jsonl)
  n=$(ls calibration/raw_outputs/$s/*/raw_completion.txt 2>/dev/null | wc -l)
  if [ "$n" -ne 56 ]; then echo "INCOMPLETE $s: $n/56"; missing=1; fi
done
if [ "$missing" -ne 0 ]; then echo "ABORT: incomplete generations"; exit 1; fi
source ~/paper_a/bin/activate
echo GENERATION_DONE
python3 scripts/evaluate_combination_v1.py --batch calibration --subsets all \
        --out calibration/qwen_calibration_evaluation_long_v2.csv
echo EVALUATION_DONE
python3 scripts/stage6_analyse_combination_results_v1.py --batch calibration \
        --long calibration/qwen_calibration_evaluation_long_v2.csv \
        --out calibration/qwen_calibration_combination_results_v2.csv
echo "ANALYSIS_DONE rc=$?"
