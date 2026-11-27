#!/usr/bin/env bash
# PER-MODEL STUDY bench_claude309: ported from <SERVER_ROOT>/ablation_dataset_bench95/rq1_bench95_ablation_execution_v1/scripts/run_eval_v1.sh by build_model_study_bench.py (execution)
# PORTED 2026-11-14 from rq1_final91_ablation_execution_v1/scripts/run_eval_v1.sh onto the 309-task bench_claude309 ablation
# by port_exec_bench_claude309.py; mechanical path/count substitutions plus the adaptations listed in PORT_LOG.json.
# PORTED 2026-10-28 from rq1_final56_ablation_execution_v1/scripts/run_eval_v1.sh onto the
# 309-task final_dataset ablation by port_exec_scripts_bench_claude309.py; mechanical
# path/count substitutions only, see PORT_LOG.json.
# Stage 17 -- offline evaluation of all 3,399 units.
#
# Runs the four models SEQUENTIALLY, not in parallel. Test execution is
# subject to an 8 second per-test timeout, so a loaded machine could turn a
# slow-but-passing program into a spurious timeout. Serialising keeps the
# timing environment comparable to the baseline run.
#
# Makes no model calls. Resume-safe per unit: a unit that already has
# offline_screening_result.json is reused unless --force is passed.
set -u

ROOT=<SERVER_ROOT>/ablation_dataset_bench_claude309/rq1_bench_claude309_ablation_execution_v1
cd "$ROOT/scripts"
source ~/paper_a/bin/activate

echo "=== FULL OFFLINE EVALUATION  $(date -u +%Y-%m-%dT%H:%M:%SZ) ==="
echo "expected records: 1 model x 11 categories x 309 tasks = 3399"
echo

rc=0
for family in qwen claude gpt glm; do
    echo
    echo "############################## $family  $(date -u +%H:%M:%SZ)"
    python3 evaluate_bench_claude309_ablation_v1.py --model "$family" --categories all || rc=1
done

echo
echo "=== FULL EVALUATION DONE rc=$rc  $(date -u +%Y-%m-%dT%H:%M:%SZ) ==="
exit $rc
