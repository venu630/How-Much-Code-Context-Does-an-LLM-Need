#!/usr/bin/env bash
# PER-MODEL STUDY bench_glm161: ported from <SERVER_ROOT>/ablation_dataset_bench95/rq1_bench95_ablation_execution_v1/scripts/run_local_chain_v1.sh by build_model_study_bench.py (execution)
# PORTED 2026-11-14 from rq1_final91_ablation_execution_v1/scripts/run_local_chain_v1.sh onto the 161-task bench_glm161 ablation
# by port_exec_bench_glm161.py; mechanical path/count substitutions plus the adaptations listed in PORT_LOG.json.
# Local-model chain: Qwen then GLM, sequentially (one 84 GB model fits the four GPUs at a time).
R=<SERVER_ROOT>/ablation_dataset_bench_glm161/rq1_bench_glm161_ablation_execution_v1
bash $R/scripts/run_full_v1.sh qwen > $R/logs/qwen_full.log 2>&1
bash $R/scripts/run_full_v1.sh glm  > $R/logs/glm_full.log 2>&1
