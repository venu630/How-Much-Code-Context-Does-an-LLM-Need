#!/usr/bin/env bash
# PER-MODEL STUDY bench_glm161: ported from <SERVER_ROOT>/ablation_dataset_bench95/token_counts_v1/scripts/run_token_chain_v1.sh by build_model_study_bench.py (token counts)
# PORTED 2026-11-14 from ablation_dataset_final91/token_counts_v1/scripts/run_token_chain_v1.sh onto the 161-task bench_glm161 ablation by port_tokens_bench_glm161.py; mechanical substitutions only.
# Token-count chain for bench_glm161: kit baseline counts -> validation -> 1771-variant counts -> join -> summarise -> audit.
set -u
source ~/paper_a/bin/activate
K=<SERVER_ROOT>/solved_kit_bench_glm161
T=<SERVER_ROOT>/ablation_dataset_bench_glm161/token_counts_v1
cd $T/scripts
echo "=== kit counter $(date -u)"; python $K/scripts/count_tokens_161_programs.py || exit 1
echo "=== validate $(date -u)";    python validate_bench_glm161_baseline_tokens_v1.py || exit 1
echo "=== count $(date -u)";       python count_bench_glm161_ablation_tokens_v1.py --model all || exit 1
echo "=== join $(date -u)";        python join_bench_glm161_ablation_tokens_v1.py || exit 1
echo "=== summarise $(date -u)";   python summarise_bench_glm161_ablation_tokens_v1.py || exit 1
echo "=== audit $(date -u)";       python audit_bench_glm161_ablation_tokens_v1.py || exit 1
echo "=== TOKEN CHAIN DONE $(date -u)"
