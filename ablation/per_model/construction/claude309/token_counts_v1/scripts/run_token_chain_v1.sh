#!/usr/bin/env bash
# PER-MODEL STUDY bench_claude309: ported from <SERVER_ROOT>/ablation_dataset_bench95/token_counts_v1/scripts/run_token_chain_v1.sh by build_model_study_bench.py (token counts)
# PORTED 2026-11-14 from ablation_dataset_final91/token_counts_v1/scripts/run_token_chain_v1.sh onto the 309-task bench_claude309 ablation by port_tokens_bench_claude309.py; mechanical substitutions only.
# Token-count chain for bench_claude309: kit baseline counts -> validation -> 3399-variant counts -> join -> summarise -> audit.
set -u
source ~/paper_a/bin/activate
K=<SERVER_ROOT>/solved_kit_bench_claude309
T=<SERVER_ROOT>/ablation_dataset_bench_claude309/token_counts_v1
cd $T/scripts
echo "=== kit counter $(date -u)"; python $K/scripts/count_tokens_309_programs.py || exit 1
echo "=== validate $(date -u)";    python validate_bench_claude309_baseline_tokens_v1.py || exit 1
echo "=== count $(date -u)";       python count_bench_claude309_ablation_tokens_v1.py --model all || exit 1
echo "=== join $(date -u)";        python join_bench_claude309_ablation_tokens_v1.py || exit 1
echo "=== summarise $(date -u)";   python summarise_bench_claude309_ablation_tokens_v1.py || exit 1
echo "=== audit $(date -u)";       python audit_bench_claude309_ablation_tokens_v1.py || exit 1
echo "=== TOKEN CHAIN DONE $(date -u)"
