#!/bin/bash
# Local generation for the held-out roots: Qwen (heldout_qwen205_v1) first, then GLM (heldout_glm161_v1), never both resident.
# Waits until no LongCodeZip scorer process holds the GPUs. Per model: fresh cache-off llama-server on empty GPUs, det pass1,
# all units, resume pass if errors, restart, det pass2, compare, kill, GEN_<fam>_DONE.
set -u
source ~/paper_a/bin/activate
P=~/port_bench95
C=<SERVER_ROOT>
declare -A DS=([qwen]=qwen205 [glm]=glm161); declare -A PORT=([qwen]=11600 [glm]=11601); declare -A DET=([qwen]=det_check_v2.py [glm]=det_check_glm_v2.py)
MLOG=$C/heldout_qwen205_v1/logs/chain_generation_local.log
log(){ echo "[$(date -u +%FT%TZ)] $*" | tee -a $MLOG; if [ -n "${LOG:-}" ] && [ "$LOG" != "$MLOG" ]; then echo "[$(date -u +%FT%TZ)] $*" >> $LOG; fi; return 0; }
wait_health(){ for i in $(seq 1 360); do curl -s -m 3 http://127.0.0.1:$1/health 2>/dev/null | grep -q '"ok"' && return 0; sleep 10; done; return 1; }
kill_servers(){ for p in $(ps -eo pid,args | grep "[l]lama-server --model" | awk '{print $1}'); do kill $p; done; sleep 15; }
start_server(){ kill_servers; setsid nohup $P/start_llama_server_nfs.sh $1 > /dev/null 2>&1 < /dev/null &
  wait_health ${PORT[$1]} && log "$2 $1 server healthy ($(nvidia-smi --query-gpu=memory.used --format=csv,noheader | tr '\n' ' '))" && return 0
  log "$2 $1 SERVER NOT HEALTHY; abort"; return 1; }
while pgrep -f "stage2_frozen_lcz_heldout.py" > /dev/null; do sleep 60; done
until [ -f $C/heldout_glm161_v1/logs/CONFIGS_READY ] && [ -f $C/heldout_qwen205_v1/logs/CONFIGS_READY ]; do sleep 60; done
log "LOCAL GENERATION start (qwen then glm); GPUs: $(nvidia-smi --query-gpu=memory.used --format=csv,noheader | tr '\n' ' ')"
for f in qwen glm; do
  N=$C/heldout_${DS[$f]}_v1; LOG=$N/logs/chain_generation_local.log; cd $N/scripts
  [ -f $N/logs/GEN_${f}_DONE ] && { log "$f already done"; continue; }
  start_server $f "heldout" || exit 1
  python ${DET[$f]} $N/audits/determinism_$f pass1 > $N/logs/det_${f}_pass1.log 2>&1; log "$f det pass1 rc=$? $(tail -1 $N/logs/det_${f}_pass1.log)"
  python generate_${f}_empirical_v1.py --categories all --all > $N/logs/generation_$f.log 2>&1
  if [ "$(grep -c status=error $N/logs/generation_$f.log)" != "0" ]; then log "$f errors in first pass; resume pass"; python generate_${f}_empirical_v1.py --categories all --all > $N/logs/generation_${f}_resume.log 2>&1; fi
  log "generation $f: generated $(cat $N/logs/generation_$f*.log | grep -c status=generated) errors(last pass) $(grep -c status=error $(ls $N/logs/generation_${f}_resume.log 2>/dev/null || echo $N/logs/generation_$f.log))"
  start_server $f "heldout (restart for det pass2)" || exit 1
  python ${DET[$f]} $N/audits/determinism_$f pass2 > $N/logs/det_${f}_pass2.log 2>&1; log "$f det pass2 rc=$? $(tail -1 $N/logs/det_${f}_pass2.log)"
  python - <<PY | tee -a $LOG
import pathlib
a=pathlib.Path("$N/audits/determinism_$f/pass1"); b=pathlib.Path("$N/audits/determinism_$f/pass2")
fs=sorted(p.name for p in a.glob("task_*.txt")); same=sum(1 for x in fs if (a/x).read_bytes()==(b/x).read_bytes())
print("[det] $f DETERMINISM pass1 vs pass2: %d/%d identical"%(same,len(fs)))
PY
  kill_servers; touch $N/logs/GEN_${f}_DONE; log "GEN $f DONE"
done
kill_servers; log "GEN LOCAL DONE; GPUs freed"
