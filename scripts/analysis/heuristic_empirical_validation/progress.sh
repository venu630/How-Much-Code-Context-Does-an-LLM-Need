#!/bin/bash
cd /ourdisk/hpc/synergy/research6302/dont_archive/heuristic_empirical_validation_v1
printf '%-8s %9s %9s %8s %8s %10s %12s\n' MODEL COMPLETED EXPECTED ERRORS MISSING MEAN_S EST_REMAIN
for m in qwen:392 claude:504 gpt:448 glm:448; do
  fam=${m%%:*}; exp=${m##*:}
  done_n=$(find raw_outputs/$fam -name raw_completion.txt 2>/dev/null | wc -l)
  err=$(grep -ho '"status": "error"' raw_outputs/$fam/*/*/generation_metadata.json 2>/dev/null | wc -l)
  miss=$((exp-done_n))
  el=$(python3 - "$fam" "$done_n" "$exp" <<'PY'
import sys,os,glob,time
fam,d,e=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
fs=glob.glob('raw_outputs/%s/*/*/raw_completion.txt'%fam)
if d<1 or not fs: print('- -'); raise SystemExit
t0=min(os.path.getmtime(f) for f in fs); t1=max(os.path.getmtime(f) for f in fs)
sp=(t1-t0)/max(d-1,1)
r=(e-d)*sp
print('%.2f %s'%(sp, time.strftime('%H:%M:%S', time.gmtime(r)) if r>0 else 'done'))
PY
)
  printf '%-8s %9s %9s %8s %8s %10s %12s\n' $fam $done_n $exp $err $miss $el
done
echo
echo -n 'status: '; for f in logs/gen_*.log; do grep -ho '[A-Z]*_DONE rc=[0-9]*' $f 2>/dev/null; done | tr '\n' ' '; echo
