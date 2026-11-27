#!/bin/bash
C=<SERVER_ROOT>; L=$C/longcodezip_v1
if pgrep -f "^python3 -u scripts/pilot_compress_v1.py" >/dev/null; then echo RUNNING_ALREADY; pgrep -af "^python3 -u scripts/pilot_compress_v1.py"; exit 0; fi
[ -f $L/pilot_v1.log ] && mv $L/pilot_v1.log $L/pilot_v1_gpu3_done_orig.log
rm -rf $L/pilot_v1
source ~/paper_a/bin/activate
export HF_HOME=$C/hf_cache HF_HUB_ENABLE_HF_TRANSFER=0 TOKENIZERS_PARALLELISM=false CUDA_VISIBLE_DEVICES=0,1,2,3
cd $L
nohup setsid python3 -u scripts/pilot_compress_v1.py $C/common_solved_kit_final91 $L/pilot_v1 --tasks 10 --device auto > $L/pilot_v1.log 2>&1 &
sleep 3
echo "RELAUNCHED 4GPU at $(date -u) pid $(pgrep -f "^python3 -u scripts/pilot_compress_v1.py")"
