#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
repo=$(cd -- "$here/../.." && pwd)
old="$repo/research/2026-11-26-atomic-floor"
mixed="$repo/research/2026-11-27-mixed-floor"
mode=${1:-}
case "$mode" in ""|--local-only) ;; *) echo "Usage: verify.sh [--local-only]" >&2; exit 2;; esac
python3 -B "$repo/scripts/check_upstream.py"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cd "$work"
export GUARD_BANS=1313,3131,21312,311131213,312131113
python3 -B "$here/generate-selective.py" base "$GUARD_BANS" --memory 2 --depth 4 --spine 10 --width 140 --pitch 51/50 --shape-steps 10 > generation.log
python3 -B "$old/bands-atomic.py" base atom
python3 -B "$old/add-balanced.py" atom candidate 3/2
cat "$here"/adopted.bits.xz.b64.part-* > adopted.bits.xz.b64
python3 -B "$old/pack.py" unpack adopted.bits.xz.b64 surgery-cont.alive.bin c186ca5a33c9b58b852fb73a748dd5c94a4e7efc35d4b76f7705951c24ae71e4
sha256sum -c "$here/frozen-pins.log"
mapfile -t roots < <(python3 - "$here/chain.json" <<'PY'
import json,sys
from pathlib import Path
a=json.loads(Path(sys.argv[1]).read_text())
roots=sorted({p+"/"+q for _,_,p,q,*_ in a['chain']})
assert roots
print(*roots,sep="\n")
a['chain']=[x[:8] for x in a['chain']]
Path('roots-semantics.json').write_text(json.dumps(a))
PY
)
(IFS=,; node "$mixed/audit-root-families.mjs" candidate.dat candidate.json surgery-cont.alive.bin "$here/chain.json" 43737257/10000000 13678737/3125000 "${roots[*]}")
python3 -B "$here/audit-live.py" candidate.dat candidate.json roots-semantics.json
python3 -B "$here/pad-live.py"
python3 -B "$here/max-background-queue.py" "$GUARD_BANS" > background.json
GUARD_BELLMAN=1 python3 -B "$repo/research/2026-11-28-exact-mixed-cap/guard-bellman.py" "$GUARD_BANS" "${roots[@]}" > exact-guards.jsonl
python3 -B "$here/check-floor.py" exact-guards.jsonl "$here/chain.json" background.json
python3 -B "$here/guard-finite.py" "$GUARD_BANS" 23 4.37372570974 "${roots[@]}"
if [[ "$mode" == --local-only ]]; then 
  echo 'Local/root checks only; full recursive closure was not replayed.'
  exit 0
fi
"${CXX:-c++}" -std=c++17 -O3 "$old/audit-direct.cpp" -o audit
jobs=${AUDIT_JOBS:-8}
[[ "$jobs" =~ ^[1-9][0-9]*$ ]]
export LC_ALL=C
seq 0 312 2496 | xargs -P "$jobs" -I{} bash -c '
  a=$1; b=$((a+312)); if ((b>2500)); then b=2500; fi
  ./audit candidate.dat surgery-cont.alive.bin "$a" "$b" >"slice-$a.log" 2>&1
  tail -n1 "slice-$a.log"
' _ '{}'
python3 -B - <<'PY'
import json
from pathlib import Path
R=[json.loads(x.read_text().splitlines()[-1]) for x in Path('.').glob('slice-*.log')]
assert sorted(r['geometry_range'] for r in R)==[[i,min(2500,i+312)] for i in range(0,2500,312)]
assert all(r['passed'] and r['failed_cells']==0 for r in R)
assert sum(r['adopted_rows'] for r in R)==16725724
print(json.dumps(dict(verified=True,geometries=2500,adopted_rows=16725724,interval=['4 sqrt(1302)/33','4.37719584'])))
PY
