#!/bin/bash
set -euo pipefail
D=$(cd -- "$(dirname -- "$0")"&&pwd); d=$D/charts/edge-context
c=$D/charts/edge-alternate
mkdir -p "$c";cd "$c"
ln -sf "$d/candidate.dat" candidate.dat; ln -sf "$d/candidate.json" candidate.json
cp --sparse=always "$d/projected.bin" projected.bin
python3 - "$d/changed0.receipt.json" <<'PY'
import mmap,json,sys
with open('projected.bin','r+b')as f, mmap.mmap(f.fileno(),0)as p:
 h=open('candidate.dat').readline().split();n,a,b,t=map(int,[h[1],h[3],h[4],h[5]])
 j=json.load(open(sys.argv[1])); assert j['rows']==251575 and len(j['fail'])==8857
 z={(g*(b-a+1)+k-a)*t+j for g,k,j in j['fail']}
 assert len(z)==8857 and all(p[i]==1 for i in z)
 for i in z:p[i]=0
PY
hi=437347324127/100000000000; lo=4373472917116577/1000000000000000
EXACT_ATOM=5509,-28,7 MIN_DEMAND=1 PREFER_BALANCE=1 python3 "$D/entry-mask.py" candidate.dat candidate.json 11133/12132 "$lo" "$hi" 5 projected.bin entry.json yes >entry.search.json
E=$D/replay/research/2026-12-03-w13-closed/src/audit-split-physical.mjs
node "$E" candidate.dat candidate.json projected.bin entry.json "$lo" "$hi" 11133/12132 >entry.audit.json
cp --sparse=always entry.json.demand start.demand; rm entry.json.demand
bash "$D/run-scope.sh" edge-alternate 160000
