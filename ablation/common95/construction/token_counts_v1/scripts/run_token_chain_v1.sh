#!/usr/bin/env bash
# PORTED 2026-11-14 from ablation_dataset_final91/token_counts_v1/scripts/run_token_chain_v1.sh onto the 95-task bench95 ablation by port_tokens_bench95.py; mechanical substitutions only.
# Token-count chain for bench95: kit baseline counts -> validation -> 1045-variant counts -> join -> summarise -> audit.
set -u
source ~/paper_a/bin/activate
K=<SERVER_ROOT>/common_solved_kit_bench95
T=<SERVER_ROOT>/ablation_dataset_bench95/token_counts_v1
cd $T/scripts
echo "=== kit counter $(date -u)"; python $K/scripts/count_tokens_95_programs.py || exit 1
echo "=== validate $(date -u)";    python validate_bench95_baseline_tokens_v1.py || exit 1
echo "=== count $(date -u)";       python count_bench95_ablation_tokens_v1.py --model all || exit 1
echo "=== join $(date -u)";        python join_bench95_ablation_tokens_v1.py || exit 1
echo "=== summarise $(date -u)";   python summarise_bench95_ablation_tokens_v1.py || exit 1
echo "=== audit $(date -u)";       python audit_bench95_ablation_tokens_v1.py || exit 1
echo "=== TOKEN CHAIN DONE $(date -u)"
