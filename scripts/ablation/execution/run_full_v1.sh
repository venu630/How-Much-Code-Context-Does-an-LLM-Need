#!/usr/bin/env bash
# Stage 12-15 -- full ablation generation for one model family.
#
# All 11 categories x 56 tasks = 616 units in a single resume-safe pass.
# Units that already have both raw_completion.txt and generation_metadata.json
# are skipped, so the pilot units are reused rather than regenerated and an
# interrupted run can simply be relaunched.
#
# usage: run_full_v1.sh <qwen|claude|gpt|glm>
set -u

FAMILY="${1:?usage: run_full_v1.sh <qwen|claude|gpt|glm>}"
ROOT=/ourdisk/hpc/synergy/research6302/dont_archive/ablation_dataset/rq1_final56_ablation_execution_v1
cd "$ROOT/scripts"
source ~/paper_a/bin/activate

echo "=== ${FAMILY^^} FULL ABLATION GENERATION  $(date -u +%Y-%m-%dT%H:%M:%SZ) ==="
echo "expected units: 616"
echo

python3 "generate_${FAMILY}_final56_ablation_v1.py" --categories all --all
rc=$?

echo
echo "=== FULL GENERATION DONE rc=$rc  $(date -u +%Y-%m-%dT%H:%M:%SZ) ==="
exit $rc
