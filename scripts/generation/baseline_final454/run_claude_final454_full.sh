#!/usr/bin/env bash
# Full 454-task Claude Sonnet 4.6 generation.
# API job. Progress is persisted after every task, so a rerun resumes.
set -euo pipefail

PROJECT_ROOT=/ourdisk/hpc/synergy/research6302/dont_archive/dataset
cd "$PROJECT_ROOT"
source ~/paper_a/bin/activate

LOG_DIR="$PROJECT_ROOT/experiments/claude46_final454/logs"
mkdir -p "$LOG_DIR"

python scripts/baseline_final454/53b_generate_claude46_final454_raw.py \
  --all \
  2>&1 | tee -a "$LOG_DIR/claude46_final454_generation_console.log"
