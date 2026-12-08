#!/bin/bash
set -euo pipefail
unset PYTHONOPTIMIZE AUDIT_BIN_LO AUDIT_BIN_HI
export LC_ALL=C
here=$(cd "$(dirname "$0")" && pwd)
repo=$(cd "$here/../.." && pwd)
prior="$repo/research/2026-12-07-r7-prefix19"
q=${PREPARED_B19_WORKDIR:-}
if [[ -z "$q" ]];then
 q=$(mktemp -d);trap 'rm -rf -- "$q"' EXIT
 if [[ "${FULL_B19_REPLAY:-0}" = 1 ]];then AUDIT_WORKDIR="$q" bash "$prior/verify.sh"
 else AUDIT_WORKDIR="$q" bash "$prior/verify.sh" --local-only;fi
elif [[ "${FULL_B19_REPLAY:-0}" = 1 ]];then
 echo "To replay all necessary rows, unset PREPARED_B19_WORKDIR." >&2
 exit 2
fi
q=$(cd "$q"&&pwd)
for n in candidate.dat candidate.json adopted.bin;do
 (cd "$q";grep -F "  $n" "$prior/input-sha256.txt" | sha256sum -c -)
done
tmp=$(mktemp -d)
oldCleanup=${PREPARED_B19_WORKDIR:-}
trap 'rm -rf -- "$tmp"; if [[ -z "$oldCleanup" ]];then rm -rf -- "$q";fi' EXIT
W=1313,3131,21312,311131213,312131113,131212131,3121213,13111312121213,31113121212131113121212,1312121213111312121
python3 "$here/src/marked-exact-envelope.py" "$W" 11133/12132 120 > "$tmp/marked.json"
node "$here/src/audit-marked-exact19.mjs" "$tmp/marked.json" > "$tmp/cap.json"
cmp "$tmp/cap.json" "$here/receipts/marked-cap.json"
python3 - "$tmp/cap.json" <<'PY'
from fractions import Fraction as F
import json,sys
l,h=map(F,json.load(open(sys.argv[1]))['cap_bracket'])
assert F('4.37347324')<l<=h<F('4.373473241262008879')<F('4.373473241263')
PY
audit="$repo/research/2026-12-03-w13-closed/src/audit-split-physical.mjs"
args=("$here/entry.json" 437347324/100000000 109336921/25000000 11133/12132)
node "$audit" "$q/candidate.dat" "$q/candidate.json" "$q/adopted.bin" "${args[@]}" > "$tmp/entry.json"
cmp "$tmp/entry.json" "$here/receipts/physical-entry.json"
cp "$q/adopted.bin" "$tmp/mutation.bin"
seek=$(python3 -c 'import json,sys;print(json.load(open(sys.argv[1]))["chain"][0][7])' "$here/entry.json")
printf '\0' | dd of="$tmp/mutation.bin" bs=1 count=1 seek="$seek" conv=notrunc status=none
if node "$audit" "$q/candidate.dat" "$q/candidate.json" "$tmp/mutation.bin" "${args[@]}" > "$tmp/mutation.out" 2>&1;then
  echo "The required physical-entry deletion was accepted." >&2
  exit 4
fi
grep -Fq 'A[index+j-w]===1' "$tmp/mutation.out"
cat "$tmp/cap.json" "$tmp/entry.json"
