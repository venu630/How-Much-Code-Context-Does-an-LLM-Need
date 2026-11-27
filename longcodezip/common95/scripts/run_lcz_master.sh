#!/bin/bash
# Master chain for longcodezip_bench95_v1: waits for the per-model recheck to finish (machine otherwise idle), then stage 2 fixed,
# four calibration processes in parallel (scorer on all 4 GPUs), stage 3, stage 4, then launches the API, local and post chains detached.
set -u
source ~/paper_a/bin/activate
C=<SERVER_ROOT>; N=$C/longcodezip_bench95_v1; L=$N/logs/chain_master.log
log(){ echo "[$(date -u +%FT%TZ)] $*" | tee -a $L; return 0; }
export HF_HOME=$C/hf_cache HF_HUB_ENABLE_HF_TRANSFER=0 TOKENIZERS_PARALLELISM=false CUDA_VISIBLE_DEVICES=0,1,2,3
cd $N/scripts
log "master waiting for RECHECK POST DONE of the per-model empirical study"
until grep -q "RECHECK POST DONE" ~/port_bench95/permodel/recheck_pm.out; do sleep 60; done
log "recheck finished; STAGE 2 fixed start"
python -u stage2_compress_lcz_bench95.py fixed > $N/logs/stage2_fixed.log 2>&1; log "stage2 fixed rc=$? $(tail -1 $N/logs/stage2_fixed.log)"
grep -q "FIXED DONE" $N/logs/stage2_fixed.log || { log "fixed phase failed; abort"; exit 1; }
for f in qwen claude gpt glm; do python -u stage2_compress_lcz_bench95.py calib $f > $N/logs/calib_$f.log 2>&1 & done
wait
for f in qwen claude gpt glm; do log "calib $f: $(grep -c "CHOSEN" $N/logs/calib_$f.log) chosen, $(tail -1 $N/logs/calib_$f.log)"; done
for f in qwen claude gpt glm; do grep -q "CALIB DONE" $N/logs/calib_$f.log || { log "calibration failed for $f; abort"; exit 1; }; done
python stage2_summary_lcz.py > $N/logs/stage2_summary.log 2>&1
python stage3_build_manifests_lcz_bench95.py > $N/logs/stage3.log 2>&1; log "stage3 rc=$? $(tail -1 $N/logs/stage3.log)"
grep -q "STAGE3 PASS" $N/logs/stage3.log || { log "stage3 failed; abort"; exit 1; }
python stage4_make_config_lcz_bench95.py > $N/logs/stage4.log 2>&1; log "stage4 rc=$? $(tail -1 $N/logs/stage4.log)"
[ -f $N/configs/glm_empirical.json ] || { log "stage4 failed; abort"; exit 1; }
for f in qwen claude gpt glm; do python generate_${f}_lcz_v1.py --categories all --all --dry-run $( [ $f = claude ] || [ $f = gpt ] && echo "--env-file $C/dataset/configs/secrets/$f.env" ) > $N/logs/${f}_generation_dryrun.log 2>&1; log "dryrun $f rc=$? $(grep -E "units:" $N/logs/${f}_generation_dryrun.log | head -1)"; done
setsid nohup bash run_lcz_api.sh > $N/logs/api_chain.out 2>&1 < /dev/null &
setsid nohup bash run_lcz_local.sh > $N/logs/local_chain.out 2>&1 < /dev/null &
setsid nohup bash run_lcz_post.sh > $N/logs/post_chain.out 2>&1 < /dev/null &
sleep 5; log "chains launched: api=$(pgrep -fc "run_lcz_api.sh") local=$(pgrep -fc "run_lcz_local.sh") post=$(pgrep -fc "run_lcz_post.sh")"
log "MASTER DONE"
