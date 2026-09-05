#!/bin/bash
# Stage 6: generation only. No evaluation. Resume by artifact existence.
cd /ourdisk/hpc/synergy/research6302/dont_archive/heuristic_empirical_validation_v1
source ~/paper_a/bin/activate
for f in /ourdisk/hpc/synergy/research6302/dont_archive/dataset/configs/secrets/*.env; do set -a; . $f; set +a; done

# Ollama is a single server: local models must not overlap.
( python3 scripts/generate_qwen_hev_v1.py --all > logs/gen_qwen.log 2>&1
  echo "QWEN_DONE rc=$?" >> logs/gen_qwen.log
  python3 scripts/generate_glm_hev_v1.py  --all > logs/gen_glm.log  2>&1
  echo "GLM_DONE rc=$?"  >> logs/gen_glm.log ) &
echo $! > logs/local.pid

# API models are independent of the local server and of each other.
( python3 scripts/generate_claude_hev_v1.py --all > logs/gen_claude.log 2>&1
  echo "CLAUDE_DONE rc=$?" >> logs/gen_claude.log ) &
echo $! > logs/claude.pid
( python3 scripts/generate_gpt_hev_v1.py --all > logs/gen_gpt.log 2>&1
  echo "GPT_DONE rc=$?" >> logs/gen_gpt.log ) &
echo $! > logs/gpt.pid
wait
echo ALL_GENERATION_DONE
