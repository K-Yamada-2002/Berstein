#!/usr/bin/env bash
# Immutable R7 graph replay plus the sharpened guard and physical entrance.
set -euo pipefail
unset PYTHONOPTIMIZE
export LC_ALL=C
here=$(cd -- "$(dirname -- "$0")" && pwd)
case "${1-}" in ""|--local-only) ;; *) echo 'usage: bash verify.sh [--local-only]' >&2; exit 2;; esac
if [[ -n ${AUDIT_WORKDIR-} ]];then
  mkdir -p "$AUDIT_WORKDIR"
  work=$(cd "$AUDIT_WORKDIR" && pwd)
else
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
fi
old="$here/../2026-12-03-r7-closed"
guard="$here/../2026-12-04-finite-guard"
entry="$here/../2026-12-03-w13-closed/src/audit-split-physical.mjs"
B=1313,21312,311131213,312131113,3131,131212131,3121213
T=8746953670333/2000000000000
U=43734768351671/10000000000000
AUDIT_WORKDIR="$work" bash "$old/verify.sh" "$@" > "$work/original-r7.log"
cd "$work"
set +e
python3 -B "$guard/finite-guard.py" "$T" 20 11133/12132 "$B" > sharp-finite.json
status=$?
set -e
[[ $status == 1 ]]
python3 -B "$here/certify-extrema.py" sharp-finite.json > sharp-extrema.json
node "$here/check-directed-sharp.mjs" "$T" 20 11133/12132 "$B" > sharp-directed.json
node "$entry" candidate.dat candidate.json adopted.bin "$here/entry.json" "$T" "$U" 11133/12132 > sharp-entry.json
node "$here/seam-independent-r7.mjs" "$here/seams.json" > sharp-seams-independent.json
python3 -B - <<'PY'
from fractions import Fraction as F
from json import load
a=load(open('sharp-finite.json'));b=load(open('sharp-directed.json'))
e=load(open('sharp-extrema.json'));p=load(open('sharp-entry.json'))
assert a['padding']['pairs']==841 and a['padding']['separator']==9
assert a['root']==b['root']==['11133','12132'] and a['bans']==b['bans']
assert b['passed'] and b['radius']==a['radius']==20 and F(a['threshold'])==F(b['threshold'])
assert b['periodic_exception_leaves']==sorted('/'.join(x['forced'])for x in e['exceptional_leaves'])
assert len(b['near'])==40 and e['all_near_pass'] and e['periodic_graft']=='312121213111'
j=load(open('sharp-seams-independent.json'))
assert j['legal_pair_seams']==841 and j['reversal_invariant']
assert p['exact']
print('Sharp guard cap 14*sqrt(53295)/739; unchanged fixed witness graph and exact physical entrance.')
PY
