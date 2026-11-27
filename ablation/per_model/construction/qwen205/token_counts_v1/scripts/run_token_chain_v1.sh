#!/usr/bin/env bash
# PER-MODEL STUDY bench_qwen205: ported from <SERVER_ROOT>/ablation_dataset_bench95/token_counts_v1/scripts/run_token_chain_v1.sh by build_model_study_bench.py (token counts)
# PORTED 2026-11-14 from ablation_dataset_final91/token_counts_v1/scripts/run_token_chain_v1.sh onto the 205-task bench_qwen205 ablation by port_tokens_bench_qwen205.py; mechanical substitutions only.
# Token-count chain for bench_qwen205: kit baseline counts -> validation -> 2255-variant counts -> join -> summarise -> audit.
set -u
source ~/paper_a/bin/activate
K=<SERVER_ROOT>/solved_kit_bench_qwen205
T=<SERVER_ROOT>/ablation_dataset_bench_qwen205/token_counts_v1
cd $T/scripts
echo "=== kit counter $(date -u)"; python $K/scripts/count_tokens_205_programs.py || exit 1
echo "=== validate $(date -u)";    python validate_bench_qwen205_baseline_tokens_v1.py || exit 1
echo "=== count $(date -u)";       python count_bench_qwen205_ablation_tokens_v1.py --model all || exit 1
echo "=== join $(date -u)";        python join_bench_qwen205_ablation_tokens_v1.py || exit 1
echo "=== summarise $(date -u)";   python summarise_bench_qwen205_ablation_tokens_v1.py || exit 1
echo "=== audit $(date -u)";       python audit_bench_qwen205_ablation_tokens_v1.py || exit 1
echo "=== TOKEN CHAIN DONE $(date -u)"
