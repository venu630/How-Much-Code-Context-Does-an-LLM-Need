#!/bin/bash
set -e
N="$(cd "$(dirname "$0")/.." && pwd)"; cd "$N"; source ~/paper_a/bin/activate
echo "===== STAGE 4 generate (imported units are skipped by the frozen resume rule) ====="
python3 scripts/stage4_generate_qwen.py --all > logs/stage4_gen_qwen.log 2>&1
tail -13 logs/stage4_gen_qwen.log
echo "===== STAGE 5 evaluate ====="
python3 scripts/stage5_evaluate_qwen.py > logs/stage5_eval_qwen.log 2>&1
grep "^\[category\]" logs/stage5_eval_qwen.log
echo "===== STAGE 6 tokens ====="
python3 scripts/stage6_tokens.py 2>&1 | tee logs/stage6_tokens.log | tail -18
echo ALL_DONE
