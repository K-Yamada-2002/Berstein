#!/bin/bash
set -euo pipefail
d=/tmp/ber-dec9-1500;q=$d/base18;w=$1; mode=static-$w
p=$BER_WORK/berstein_work/numeric_20261207_2200
mkdir -p "$d/$mode";cd "$d/$mode"
cp "$d/$w/endpoints" .
read -r L < endpoints; H=$(tail -1 endpoints);cp "$d/$w/guard.json" .
python "$d/static-from-split.py" "$q/candidate" "$d/$w/candidate" candidate > static.json
ln "$q/adopted.bin" projected.bin
grep -v '^$' "$d/$w/marked.json" > marked.json
PREFER_BALANCE=1 MIN_DEMAND=1 MAX_ATOMS=13 python "$p/entry-split.py" candidate.dat candidate.json 11133/12132 "$L" "$H" 3 projected.bin entry.json yes > search.json
node "$p/main/research/2026-12-03-w13-closed/src/audit-split-physical.mjs" candidate.dat candidate.json projected.bin entry.json "$L" "$H" 11133/12132 > physical.json
python - <<'PY'
import json
P=json.load(open('static.json'));json.dump(dict(parents=list(range(P['states']))),open('projection.json','w'))
PY
mv entry.json.demand demand.bin
sha256sum candidate.dat candidate.json projected.bin demand.bin > inputs.sha256
date -u +%FT%TZ > prepared.utc
