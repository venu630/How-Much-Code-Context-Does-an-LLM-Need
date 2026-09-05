#!/usr/bin/env bash
# Full 454-task GLM-4.5-Air Q5_K_M generation.
# Long running local job. Launch inside tmux:
#   tmux new -s glm454 -d "bash scripts/baseline_final454/run_glm_final454_full.sh"
set -euo pipefail

PROJECT_ROOT=/ourdisk/hpc/synergy/research6302/dont_archive/dataset
cd "$PROJECT_ROOT"
source ~/paper_a/bin/activate

LOG_DIR="$PROJECT_ROOT/experiments/glm45air_final454/logs"
mkdir -p "$LOG_DIR"

python scripts/baseline_final454/54b_generate_glm45air_final454_raw.py \
  --all \
  2>&1 | tee -a "$LOG_DIR/glm45air_final454_generation_console.log"
