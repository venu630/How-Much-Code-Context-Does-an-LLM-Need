#!/usr/bin/env bash
# Stage 8 -- Qwen ablation pilot: one variant per category, 11 units.
# Selection spans If/For/While. Sequential, one request at a time, matching
# the baseline's concurrency of 1.
set -u

ROOT=/ourdisk/hpc/synergy/research6302/dont_archive/ablation_dataset/rq1_final56_ablation_execution_v1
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
    python3 generate_qwen_final56_ablation_v1.py \
        --categories "$cat" --tasks "$task" || rc=1
done
echo
echo "=== PILOT GENERATION DONE rc=$rc  $(date -u +%Y-%m-%dT%H:%M:%SZ) ==="
exit $rc
