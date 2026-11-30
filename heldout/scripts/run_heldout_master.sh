#!/bin/bash
# Master chain for the held-out validation: build the four roots (stage 3 TMEB sets on held-out tasks), compress the held-out programs with
# LongCodeZip at the frozen rates (four families in parallel, one GPU each), LongCodeZip manifests, stage 4 configs, dry runs, then the API
# chains (claude, gpt), the local chain (qwen then glm; waits for the scorer to leave the GPUs) and the post chain, all detached.
set -u
source ~/paper_a/bin/activate
C=<SERVER_ROOT>; HO=~/port_bench95/heldout; L=$HO/chain_master.log
declare -A DS=([qwen]=qwen205 [claude]=claude309 [gpt]=gpt200 [glm]=glm161)
log(){ echo "[$(date -u +%FT%TZ)] $*" | tee -a $L; return 0; }
export HF_HOME=$C/hf_cache HF_HUB_ENABLE_HF_TRANSFER=0 TOKENIZERS_PARALLELISM=false
log "MASTER start; GPUs: $(nvidia-smi --query-gpu=memory.used --format=csv,noheader | tr '\n' ' ')"
for f in qwen claude gpt glm; do N=$C/heldout_${DS[$f]}_v1
  if [ ! -d $N ]; then python $HO/build_heldout.py $f > $HO/build_$f.log 2>&1; log "build $f rc=$? $(tail -1 $HO/build_$f.log)"; grep -q "BUILD DONE" $HO/build_$f.log || { log "build failed for $f; abort"; exit 1; }; fi; done
i=0; for f in qwen claude gpt glm; do N=$C/heldout_${DS[$f]}_v1; CUDA_VISIBLE_DEVICES=$i python -u $N/scripts/stage2_frozen_lcz_heldout.py $f > $N/logs/stage2_frozen.log 2>&1 & i=$((i+1)); done
wait
for f in qwen claude gpt glm; do N=$C/heldout_${DS[$f]}_v1; log "frozen $f: $(tail -1 $N/logs/stage2_frozen.log)"; grep -q "FROZEN DONE" $N/logs/stage2_frozen.log || { log "compression failed for $f; abort"; exit 1; }; done
for f in qwen claude gpt glm; do N=$C/heldout_${DS[$f]}_v1; cd $N/scripts
  python stage3_lcz_manifests_heldout.py $f > $N/logs/stage3_lcz.log 2>&1; log "stage3-lcz $f rc=$? $(tail -1 $N/logs/stage3_lcz.log)"; grep -q "STAGE3-LCZ PASS" $N/logs/stage3_lcz.log || { log "stage3-lcz failed for $f; abort"; exit 1; }
  python stage4_make_config.py > $N/logs/stage4.log 2>&1; log "stage4 $f rc=$? $(tail -1 $N/logs/stage4.log)"; [ -f $N/configs/${f}_empirical.json ] || { log "stage4 failed for $f; abort"; exit 1; }
  python generate_${f}_empirical_v1.py --categories all --all --dry-run $( [ $f = claude ] || [ $f = gpt ] && echo "--env-file $C/dataset/configs/secrets/$f.env" ) > $N/logs/${f}_generation_dryrun.log 2>&1; log "dryrun $f rc=$? $(grep -E "units:" $N/logs/${f}_generation_dryrun.log | head -1)"
  touch $N/logs/CONFIGS_READY; done
cd $HO
setsid nohup bash $HO/run_heldout_api.sh claude > $HO/api_claude.out 2>&1 < /dev/null &
setsid nohup bash $HO/run_heldout_api.sh gpt > $HO/api_gpt.out 2>&1 < /dev/null &
setsid nohup bash $HO/run_heldout_local.sh > $HO/local_chain.out 2>&1 < /dev/null &
setsid nohup bash $HO/run_heldout_post.sh > $HO/post_chain.out 2>&1 < /dev/null &
sleep 5; log "chains launched: api=$(pgrep -fc "run_heldout_api.sh") local=$(pgrep -fc "run_heldout_local.sh") post=$(pgrep -fc "run_heldout_post.sh")"
log "MASTER DONE"
