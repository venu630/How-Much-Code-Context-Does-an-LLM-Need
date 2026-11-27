#!/usr/bin/env bash
# PER-MODEL STUDY bench_claude309: ported from <SERVER_ROOT>/ablation_dataset_bench95/rq1_bench95_ablation_execution_v1/scripts/run_qwen_pilot_v1.sh by build_model_study_bench.py (execution)
# PORTED 2026-11-14 from rq1_final91_ablation_execution_v1/scripts/run_qwen_pilot_v1.sh onto the 309-task bench_claude309 ablation
# by port_exec_bench_claude309.py; mechanical path/count substitutions plus the adaptations listed in PORT_LOG.json.
# PORTED 2026-10-28 from rq1_final56_ablation_execution_v1/scripts/run_qwen_pilot_v1.sh onto the
# 309-task final_dataset ablation by port_exec_scripts_bench_claude309.py; mechanical
# path/count substitutions only, see PORT_LOG.json.
# Stage 8 -- Qwen ablation pilot: one variant per category, 11 units.
# Selection spans If/For/While. Sequential, one request at a time, matching
# the baseline's concurrency of 1.
set -u

ROOT=<SERVER_ROOT>/ablation_dataset_bench_claude309/rq1_bench_claude309_ablation_execution_v1
cd "$ROOT/scripts"
source ~/paper_a/bin/activate

PAIRS="
01_no_import_statements:task_000002
02_no_global_declarations:task_000020
03_no_function_class_signatures:task_000010
04_no_conditional_headers:task_000011
05_no_loop_headers:task_000029
06_no_io_statements:task_000026
07_no_return_control_transfer:task_000012
08_no_assignment_expression_operations:task_000075
09_no_comments:task_000028
10_no_blank_lines:task_000059
11_no_whitespace_formatting:task_000096
"

echo "=== QWEN ABLATION PILOT  $(date -u +%Y-%m-%dT%H:%M:%SZ) ==="
rc=0
for pair in $PAIRS; do
    cat="${pair%%:*}"
    task="${pair##*:}"
    echo
    echo "----- $cat / $task -----"
    python3 generate_qwen_bench_claude309_ablation_v1.py \
        --categories "$cat" --tasks "$task" || rc=1
done
echo
echo "=== PILOT GENERATION DONE rc=$rc  $(date -u +%Y-%m-%dT%H:%M:%SZ) ==="
exit $rc
