#!/usr/bin/env bash
# Stage 17 -- offline evaluation of all 2,464 units.
#
# Runs the four models SEQUENTIALLY, not in parallel. Test execution is
# subject to an 8 second per-test timeout, so a loaded machine could turn a
# slow-but-passing program into a spurious timeout. Serialising keeps the
# timing environment comparable to the baseline run.
#
# Makes no model calls. Resume-safe per unit: a unit that already has
# offline_screening_result.json is reused unless --force is passed.
set -u

ROOT=/ourdisk/hpc/synergy/research6302/dont_archive/ablation_dataset/rq1_final56_ablation_execution_v1
cd "$ROOT/scripts"
source ~/paper_a/bin/activate

echo "=== FULL OFFLINE EVALUATION  $(date -u +%Y-%m-%dT%H:%M:%SZ) ==="
echo "expected records: 4 models x 11 categories x 56 tasks = 2464"
echo

rc=0
for family in qwen claude gpt glm; do
    echo
    echo "############################## $family  $(date -u +%H:%M:%SZ)"
    python3 evaluate_final56_ablation_v1.py --model "$family" --categories all || rc=1
done

echo
echo "=== FULL EVALUATION DONE rc=$rc  $(date -u +%Y-%m-%dT%H:%M:%SZ) ==="
exit $rc
