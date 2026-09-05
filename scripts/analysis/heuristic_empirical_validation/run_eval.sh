#!/bin/bash
cd /ourdisk/hpc/synergy/research6302/dont_archive/heuristic_empirical_validation_v1
source ~/paper_a/bin/activate
for m in qwen claude gpt glm; do
  python3 scripts/evaluate_hev_v1.py --model $m --categories all > logs/eval_$m.log 2>&1
  echo "EVAL_${m}_DONE rc=$?" >> logs/eval_$m.log
done
echo ALL_EVAL_DONE
