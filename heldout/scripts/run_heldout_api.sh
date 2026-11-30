#!/bin/bash
# API generation for one held-out root: usage run_heldout_api.sh claude|gpt. Claude: 3 processes over set chunks; GPT: 2 processes.
# Run-1 settings and credentials, resume pass, then GEN_<fam>_DONE.
set -u
source ~/paper_a/bin/activate
F=$1; declare -A DS=([claude]=claude309 [gpt]=gpt200); declare -A NCH=([claude]=3 [gpt]=2)
C=<SERVER_ROOT>
N=$C/heldout_${DS[$F]}_v1; SEC=$C/dataset/configs/secrets; LOG=$N/logs/chain_generation_api.log
log(){ echo "[$(date -u +%FT%TZ)] $*" | tee -a $LOG; }
cd $N/scripts
log "API GENERATION start ($F, ${NCH[$F]} processes)"
CH=$(python3 -c "import json;s=json.load(open('$N/selection/model_subsets.json'))['$F'];n=${NCH[$F]};k=(len(s)+n-1)//n;print(' '.join(','.join(s[i:i+k]) for i in range(0,len(s),k)))")
i=0; for chunk in $CH; do i=$((i+1)); python generate_${F}_empirical_v1.py --categories $chunk --all --env-file $SEC/$F.env > $N/logs/generation_${F}_$i.log 2>&1 & done
wait
log "first pass done; resume pass"
python generate_${F}_empirical_v1.py --categories all --all --env-file $SEC/$F.env > $N/logs/generation_${F}_resume.log 2>&1
log "generation $F: generated $(cat $N/logs/generation_${F}*.log | grep -c status=generated) skipped(resume) $(grep -c status=skipped_existing $N/logs/generation_${F}_resume.log) errors(resume) $(grep -c status=error $N/logs/generation_${F}_resume.log)"
touch $N/logs/GEN_${F}_DONE; log "GEN $F DONE"
