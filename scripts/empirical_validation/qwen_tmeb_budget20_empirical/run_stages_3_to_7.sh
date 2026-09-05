#!/bin/bash
# Stages 3-7 for one budget, in order, on the compute host. Stops on first failure.
set -e
N="$(cd "$(dirname "$0")/.." && pwd)"
cd "$N"
source ~/paper_a/bin/activate
echo "===== STAGE 3 build ====="
python3 scripts/stage3_build_combinations.py 2>&1 | tee logs/stage3_build.log | tail -14
echo "===== STAGE 4 config ====="
python3 scripts/stage4_make_config.py 2>&1 | tail -4
echo "===== STAGE 4 generate ====="
python3 scripts/stage4_generate_qwen.py --all > logs/stage4_gen_qwen.log 2>&1
tail -14 logs/stage4_gen_qwen.log
echo "===== STAGE 5 evaluate ====="
python3 scripts/stage5_evaluate_qwen.py > logs/stage5_eval_qwen.log 2>&1
grep "^\[category\]" logs/stage5_eval_qwen.log
echo "===== STAGE 5b empirical error ====="
python3 scripts/stage5_empirical_error.py 2>&1 | tee logs/stage5b.log
echo "===== STAGE 6 tokens ====="
python3 scripts/stage6_tokens.py 2>&1 | tee logs/stage6_tokens.log | tail -10
echo "===== STAGE 6b final table ====="
mkdir -p tables
python3 scripts/stage6_final_table.py 2>&1 | tee logs/stage6b.log
echo "===== STAGE 7 plot ====="
python3 scripts/stage7_plot.py 2>&1 | tee logs/stage7.log
echo "ALL_STAGES_DONE"
