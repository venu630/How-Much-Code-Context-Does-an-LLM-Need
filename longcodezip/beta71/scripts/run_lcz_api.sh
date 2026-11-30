#!/bin/bash
# API generation for longcodezip_bench95_beta71_v1: Claude (3 processes over config chunks) and GPT (1 process) in parallel, run-1 settings and
# credentials, resume pass, then GEN_API_DONE.
set -u
source ~/paper_a/bin/activate
C=<SERVER_ROOT>
N=$C/longcodezip_bench95_beta71_v1; SEC=$C/dataset/configs/secrets; LOG=$N/logs/chain_generation_api.log
log(){ echo "[$(date -u +%FT%TZ)] $*" | tee -a $LOG; }
cd $N/scripts
log "API GENERATION start"
CH=$(python3 -c "
import csv;s=[r['config'] for r in csv.DictReader(open('$N/selection/lcz_configurations.csv')) if r['family']=='claude'];k=(len(s)+2)//3;print(' '.join(','.join(s[i:i+k]) for i in range(0,len(s),k)))")
i=0; for chunk in $CH; do i=$((i+1)); python generate_claude_lcz_v1.py --categories $chunk --all --env-file $SEC/claude.env > $N/logs/generation_claude_$i.log 2>&1 & done
python generate_gpt_lcz_v1.py --categories all --all --env-file $SEC/gpt.env > $N/logs/generation_gpt.log 2>&1 &
wait
log "first pass done; resume passes"
python generate_claude_lcz_v1.py --categories all --all --env-file $SEC/claude.env > $N/logs/generation_claude_resume.log 2>&1
python generate_gpt_lcz_v1.py --categories all --all --env-file $SEC/gpt.env > $N/logs/generation_gpt_resume.log 2>&1
for f in claude gpt; do log "generation $f: generated $(cat $N/logs/generation_$f*.log | grep -c status=generated) skipped(resume) $(grep -c status=skipped_existing $N/logs/generation_${f}_resume.log) errors(resume) $(grep -c status=error $N/logs/generation_${f}_resume.log)"; done
touch $N/logs/GEN_API_DONE; log "GEN API DONE"
