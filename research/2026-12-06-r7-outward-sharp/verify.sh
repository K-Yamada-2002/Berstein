#!/bin/bash
# Reuse the immutable #51 fixed mask. No alternate search outputs are read.
set -euo pipefail
unset PYTHONOPTIMIZE
export LC_ALL=C
h=$(cd -- "$(dirname -- "$0")" && pwd)
base="$h/../2026-12-06-r7-outward"
entry="$h/../2026-12-03-w13-closed/src/audit-split-physical.mjs"
case "${1-}" in ""|--local-only) ;; *) exit 2;; esac
work=${AUDIT_WORKDIR:-}
if [[ -z "$work" ]];then work=$(mktemp -d);trap 'rm -rf -- "$work"' EXIT;fi
mkdir -p "$work"; work=$(cd "$work" && pwd)
AUDIT_WORKDIR="$work" bash "$base/verify.sh" "$@" > "$work/original.log"
cd "$work"
B=1313,3131,21312,311131213,312131113,131212131,3121213,13111312121213
T=5466845879195051613/1250000000000000000
U=109336921/25000000
set +e
python3 -B "$base/src/outward-guard.py" "$T" 18 11133/12132 "$B" > sharp25.json
status=$?
set -e
[[ $status == 1 ]]
node "$h/outward-sharp.mjs" "$T" 18 11133/12132 "$B" > sharp-independent18.json
python3 -B "$h/dir_f_sharp.py" sharp25.json sharp-independent18.json > sharp-precise-result.json
python3 -B - <<'PY'
import json
from pathlib import Path
j=json.load(open('sharp-precise-result.json'))
r=j['exhaustive_exceptions'][1]
Path('sharp-exact.json').write_text(json.dumps(dict(left=r['left'],right=r['right'])))
PY
python3 -B "$h/sharp_graft.py" "$work" > sharp-precise-grafts.json
node "$entry" candidate.dat candidate.json adopted.bin "$h/entry.json" "$T" "$U" 11133/12132
python3 -B - <<'PY'
from fractions import Fraction as Q
import json
j=json.load(open('sharp-precise-result.json'));g=json.load(open('sharp-precise-grafts.json'))
assert j['checked'] and j['radius']==18 and len(g['checked_grafts'])==5
assert Q(j['cap_decimal_bracket'][1])<Q('4.37347670336')
print(j['cap_expression'])
PY
