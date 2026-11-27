#!/usr/bin/env bash
# PER-MODEL STUDY bench_claude309: ported from <SERVER_ROOT>/ablation_dataset_bench95/rq1_bench95_ablation_execution_v1/scripts/run_eval_when_ready_v1.sh by build_model_study_bench.py (execution)
# PORTED 2026-11-14 from rq1_final91_ablation_execution_v1/scripts/run_eval_when_ready_v1.sh onto the 309-task bench_claude309 ablation
# by port_exec_bench_claude309.py; mechanical path/count substitutions plus the adaptations listed in PORT_LOG.json.
# Stage 17 orchestration for bench_claude309: evaluate each model family as soon as its full
# generation run has finished, ONE evaluator at a time (as in the 56-task run, so the
# 8 s per-test timeout is applied under comparable load). Makes no model calls.
R=<SERVER_ROOT>/ablation_dataset_bench_claude309/rq1_bench_claude309_ablation_execution_v1
source ~/paper_a/bin/activate
cd $R/scripts
for fam in gpt qwen claude glm; do
  until grep -q "FULL GENERATION DONE rc=0" $R/logs/${fam}_full.log 2>/dev/null; do sleep 60; done
  echo "=== EVAL $fam start $(date -u +%H:%M:%SZ)"
  python evaluate_bench_claude309_ablation_v1.py --model $fam --categories all > $R/logs/eval_${fam}.log 2>&1
  echo "=== EVAL $fam done rc=$? $(date -u +%H:%M:%SZ)  $(grep -c "^\[done\]" $R/logs/eval_${fam}.log) units"
done
echo "ALL EVAL DONE $(date -u)"
