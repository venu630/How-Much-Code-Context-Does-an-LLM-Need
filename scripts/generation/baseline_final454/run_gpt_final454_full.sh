#!/usr/bin/env bash
# Full 454-task GPT-5.4-mini generation.
# API job. Progress is persisted after every task, so a rerun resumes.
set -euo pipefail

PROJECT_ROOT=/ourdisk/hpc/synergy/research6302/dont_archive/dataset
cd "$PROJECT_ROOT"
source ~/paper_a/bin/activate

LOG_DIR="$PROJECT_ROOT/experiments/gpt54mini_final454/logs"
mkdir -p "$LOG_DIR"

python scripts/baseline_final454/52b_generate_gpt54mini_final454_raw.py \
  --all \
  2>&1 | tee -a "$LOG_DIR/gpt54mini_final454_generation_console.log"
