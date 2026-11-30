#!/bin/bash
# Local generation for longcodezip_bench95_beta71_v1: Qwen first, then GLM, never both resident (user rule). Per model: fresh cache-off
# llama-server on empty GPUs (start_llama_server_nfs.sh), det pass1 (95 whitespace prompts), all units, resume pass if errors, restart,
# det pass2, compare, kill. Then GEN_LOCAL_DONE. Must not run while the LongCodeZip scorer occupies the GPUs.
set -u
source ~/paper_a/bin/activate
P=~/port_bench95
C=<SERVER_ROOT>
N=$C/longcodezip_bench95_beta71_v1; LOG=$N/logs/chain_generation_local.log
declare -A PORT=([qwen]=11600 [glm]=11601)
declare -A DET=([qwen]=det_check_v2.py [glm]=det_check_glm_v2.py)
log(){ echo "[$(date -u +%FT%TZ)] $*" | tee -a $LOG; return 0; }
wait_health(){ for i in $(seq 1 360); do curl -s -m 3 http://127.0.0.1:$1/health 2>/dev/null | grep -q '"ok"' && return 0; sleep 10; done; return 1; }
kill_servers(){ for p in $(ps -eo pid,args | grep "[l]lama-server --model" | awk '{print $1}'); do kill $p; done; sleep 15; }
start_server(){ kill_servers; setsid nohup $P/start_llama_server_nfs.sh $1 > /dev/null 2>&1 < /dev/null &
  if wait_health ${PORT[$1]}; then log "$2 $1 server healthy ($(nvidia-smi --query-gpu=memory.used --format=csv,noheader | tr '\n' ' '))"; return 0; fi
  log "$2 $1 SERVER NOT HEALTHY; abort"; return 1; }
cd $N/scripts
while pgrep -f "stage2_compress_lcz_bench95.py" > /dev/null; do sleep 60; done
log "LOCAL GENERATION start (qwen then glm)"
for f in qwen glm; do
  [ -f $N/logs/GEN_${f}_DONE ] && { log "$f already done"; continue; }
  start_server $f lcz || exit 1
  python ${DET[$f]} $N/audits/determinism_$f pass1 > $N/logs/det_${f}_pass1.log 2>&1; log "$f det pass1 rc=$? $(tail -1 $N/logs/det_${f}_pass1.log)"
  python generate_${f}_lcz_v1.py --categories all --all > $N/logs/generation_$f.log 2>&1
  if [ "$(grep -c status=error $N/logs/generation_$f.log)" != "0" ]; then log "$f errors in first pass; resume pass"; python generate_${f}_lcz_v1.py --categories all --all > $N/logs/generation_${f}_resume.log 2>&1; fi
  log "generation $f: generated $(cat $N/logs/generation_$f*.log | grep -c status=generated) errors(last pass) $(grep -c status=error $(ls $N/logs/generation_${f}_resume.log 2>/dev/null || echo $N/logs/generation_$f.log))"
  start_server $f "lcz (restart for det pass2)" || exit 1
  python ${DET[$f]} $N/audits/determinism_$f pass2 > $N/logs/det_${f}_pass2.log 2>&1; log "$f det pass2 rc=$? $(tail -1 $N/logs/det_${f}_pass2.log)"
  python - <<PY | tee -a $LOG
import pathlib
a=pathlib.Path("$N/audits/determinism_$f/pass1"); b=pathlib.Path("$N/audits/determinism_$f/pass2")
fs=sorted(p.name for p in a.glob("task_*.txt")); same=sum(1 for x in fs if (a/x).read_bytes()==(b/x).read_bytes())
print("[det] $f DETERMINISM pass1 vs pass2: %d/%d identical"%(same,len(fs)))
PY
  kill_servers; touch $N/logs/GEN_${f}_DONE
done
kill_servers; touch $N/logs/GEN_LOCAL_DONE; log "GEN LOCAL DONE; GPUs freed"
