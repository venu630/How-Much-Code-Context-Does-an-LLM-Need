#!/bin/bash
# W7 driver: classification (venv_prog runs, venv_tr draws), AST-exact proxy, set comparison. Logs in logs/.
R=<SERVER_ROOT>/w7_dead_regions_v1
PY=<SERVER_ROOT>/benchmark_1212_v1/venv_tr/bin/python
cd $R
echo "[$(date -u +%FT%TZ)] W7 start" >> logs/w7_master.log
$PY scripts/compare_sets.py > logs/compare_sets.log 2>&1; echo "[$(date -u +%FT%TZ)] compare rc=$?" >> logs/w7_master.log
$PY scripts/ast_exact_proxy.py > logs/ast_exact.log 2>&1; echo "[$(date -u +%FT%TZ)] ast_exact rc=$?" >> logs/w7_master.log
$PY scripts/classify_dead_regions.py --workers 32 --n-draw 25 > logs/classify.log 2>&1; echo "[$(date -u +%FT%TZ)] classify rc=$?" >> logs/w7_master.log
echo "[$(date -u +%FT%TZ)] W7 DONE" >> logs/w7_master.log
