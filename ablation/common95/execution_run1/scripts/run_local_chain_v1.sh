#!/usr/bin/env bash
# PORTED 2026-11-14 from rq1_final91_ablation_execution_v1/scripts/run_local_chain_v1.sh onto the 95-task bench95 ablation
# by port_exec_bench95.py; mechanical path/count substitutions plus the adaptations listed in PORT_LOG.json.
# Local-model chain: Qwen then GLM, sequentially (one 84 GB model fits the four GPUs at a time).
R=<SERVER_ROOT>/ablation_dataset_bench95/rq1_bench95_ablation_execution_v1
bash $R/scripts/run_full_v1.sh qwen > $R/logs/qwen_full.log 2>&1
bash $R/scripts/run_full_v1.sh glm  > $R/logs/glm_full.log 2>&1
