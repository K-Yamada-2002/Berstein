#!/bin/bash
set -euo pipefail
phase="$1";prev=$((phase-1))
b=../rank127; s="$b/state"; p="$b/run"
name="phase$phase"
ARRIVAL_LOG="$name.arrivals" LOCAL_JOB_LOG="$name.jobs" ARRIVAL_CONTEXT_LOG="$name.context" \
LOCAL_RESUME_FIRST=1 LOCAL_FIRST_RECEIPT="$p/local-first-receipt.bin" \
LOCAL_SKIP_VERIFIED="skip$prev.txt" LOCAL_STOP_AFTER_PHASE="$phase" \
./arrival-pilot-early "$s/chart" "$s/rows" "$s/bres" "$s/lowres" < "$p/full-flags.txt" > "$name.replay.json" 2>"$name.replay.log"
python3 - "$phase" <<'PY'
import json,sys
from pathlib import Path
n=int(sys.argv[1]);name=f'phase{n}';a=json.load(open(name+'.replay.json'));b=json.load(open('../rank127/run/local-recomputed-raw.json'))
assert a['partial'] and len(a['passes'])==1
assert a['passes'][0]==b['passes'][n-1]
p=a['passes'][0];assert p['local_tests']==len(Path(name+'.arrivals').read_text().splitlines())==len(Path(name+'.context').read_text().splitlines())
assert p['local_success']==len(Path(name+'.jobs').read_text().splitlines())
print(n,p['local_tests'],p['local_success'],len(p['verified']),p['remaining'])
PY
sha256sum "$name.arrivals" "$name.jobs" "$name.context" "$name.replay.json" "$name.replay.log" > "$name.arrival.sha256"
