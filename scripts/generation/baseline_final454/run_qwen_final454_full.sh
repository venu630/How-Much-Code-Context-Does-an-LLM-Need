#!/usr/bin/env bash
# Full 454-task Qwen3-Coder-Next Q8_0 generation.
# Long running local job. Launch inside tmux:
#   tmux new -s qwen454 -d "bash scripts/baseline_final454/run_qwen_final454_full.sh"
set -euo pipefail

PROJECT_ROOT=/ourdisk/hpc/synergy/research6302/dont_archive/dataset
cd "$PROJECT_ROOT"
source ~/paper_a/bin/activate

LOG_DIR="$PROJECT_ROOT/experiments/qwen_final454/logs"
mkdir -p "$LOG_DIR"

python scripts/baseline_final454/51b_generate_qwen_final454_raw.py \
  --all \
  2>&1 | tee -a "$LOG_DIR/qwen_final454_generation_console.log"
