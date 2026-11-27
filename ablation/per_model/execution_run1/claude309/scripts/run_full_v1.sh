#!/usr/bin/env bash
# PER-MODEL STUDY bench_claude309: ported from <SERVER_ROOT>/ablation_dataset_bench95/rq1_bench95_ablation_execution_v1/scripts/run_full_v1.sh by build_model_study_bench.py (execution)
# PORTED 2026-11-14 from rq1_final91_ablation_execution_v1/scripts/run_full_v1.sh onto the 309-task bench_claude309 ablation
# by port_exec_bench_claude309.py; mechanical path/count substitutions plus the adaptations listed in PORT_LOG.json.
# PORTED 2026-10-28 from rq1_final56_ablation_execution_v1/scripts/run_full_v1.sh onto the
# 309-task final_dataset ablation by port_exec_scripts_bench_claude309.py; mechanical
# path/count substitutions only, see PORT_LOG.json.
# Stage 12-15 -- full ablation generation for one model family.
#
# All 11 categories x 309 tasks = 3399 units in a single resume-safe pass.
# Units that already have both raw_completion.txt and generation_metadata.json
# are skipped, so the pilot units are reused rather than regenerated and an
# interrupted run can simply be relaunched.
#
# usage: run_full_v1.sh <qwen|claude|gpt|glm>
set -u

FAMILY="${1:?usage: run_full_v1.sh <qwen|claude|gpt|glm>}"
ROOT=<SERVER_ROOT>/ablation_dataset_bench_claude309/rq1_bench_claude309_ablation_execution_v1
cd "$ROOT/scripts"
source ~/paper_a/bin/activate

echo "=== ${FAMILY^^} FULL ABLATION GENERATION  $(date -u +%Y-%m-%dT%H:%M:%SZ) ==="
echo "expected units: 3399"
echo

python3 "generate_${FAMILY}_bench_claude309_ablation_v1.py" --categories all --all
rc=$?

echo
echo "=== FULL GENERATION DONE rc=$rc  $(date -u +%Y-%m-%dT%H:%M:%SZ) ==="
exit $rc
