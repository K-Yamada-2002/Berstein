#!/usr/bin/env bash
# Fixed-mask replay only. The adaptive search and its previous masks are not needed.
set -euo pipefail
unset PYTHONOPTIMIZE
export LC_ALL=C
here=$(cd -- "$(dirname -- "$0")" && pwd)
previous="$here/../2026-11-29-evening-palindrome/src"
src="$here/../2026-12-03-w13-closed/src"
case "${1-}" in ""|--local-only) ;; *) echo "usage: bash verify.sh [--local-only]" >&2; exit 2;; esac
if [[ -n ${AUDIT_WORKDIR-} ]]; then
  mkdir -p "$AUDIT_WORKDIR"
  cd -- "$AUDIT_WORKDIR"
  work=$PWD
else
  work=$(mktemp -d)
  trap 'rm -rf -- "$work"' EXIT
  cd -- "$work"
fi
python3 -B "$previous/generate-selective.py" base 1313,21312,311131213,312131113,3131,131212131 \
  --memory 2 --depth 4 --spine 10 --width 140 --pitch 51/50 --shape-steps 10 --grid 32
python3 -B "$previous/bands-atomic.py" base atom
python3 -B "$previous/add-balanced.py" atom full 3/2
python3 -B "$previous/audit-input-unfolded.py" full.dat full.json | tee input-summary.json
# The overlay constructor projects its seed into a separate file. A zero
# input proves that neither the graph nor replay needs the old #44 bitmap.
truncate -s 0 zero-seed.bin
truncate -s "$((60*60*281*32))" zero-seed.bin
python3 -B "$src/restrict-product.py" full candidate zero-seed.bin unused.bin split 3121213
rm -f zero-seed.bin unused.bin
python3 -B "$src/audit-product.py" full candidate | tee product-summary.json
cat <<'SUMS' | sha256sum -c
1a459cbde6d2024db89516701a149f84f1a98c68e85ccebe5c90f98e0b3b8562  full.dat
90c3277d97cdf043a5e19eb5ce07f8355cda4671456d3de26d5737abfcd35e6e  candidate.dat
022f540fda32a51b310d6f461bbfd5830493c1da7ceb9cafd5ff4a5f41f0bdf9  candidate.json
SUMS
cat "$here"/bitmap/adopted.bits.xz.b64.part-* > adopted.b64
python3 -B "$previous/pack.py" unpack adopted.b64 adopted.bin 83cc1146dab7d0804b6614a05f18d0bc4724a1bcc2d18ab54df69960f1753b7b
node "$src/audit-split-physical.mjs" candidate.dat candidate.json adopted.bin "$here/entry.json" \
  4373476835167/1000000000000 437363719/100000000 11133/12132 | tee entry-summary.json
guard="$here/../2026-12-04-finite-guard"
guard_bans="1313,21312,311131213,312131113,3131,131212131,3121213"
python3 -B "$guard/finite-guard.py" 4373476835167/1000000000000 20 11133/12132 "$guard_bans" | tee guard-summary.json
node "$guard/check-directed.mjs" 4373476835167/1000000000000 20 11133/12132 "$guard_bans" | tee guard-independent.json
python3 -B - <<'PY'
from fractions import Fraction as F
from pathlib import Path
from json import load
b=Path('adopted.bin').read_bytes()
assert len(b)==62*62*281*32 and b.count(1)==2428141 and set(b)=={0,1}
G=load(open('guard-summary.json'))
assert G['padding']['pairs']==841 and G['padding']['separator']==9
D=load(open('guard-independent.json'))
assert G['passed'] and D['passed'] and G['radius']==D['radius']==20
assert G['root']==D['root']==['11133', '12132'] and F(G['threshold'])==F(D['threshold'])==F('4373476835167/1000000000000')
assert G['bans']==D['bans']==['1313', '21312', '311131213', '312131113', '3131', '131212131', '3121213']
assert not G['bulk']['unresolved'] and len(G['near'])==len(D['near'])==40
assert {r['position'] for r in G['near']}=={r['position'] for r in D['near']}==set(range(-20,21))-{0}
assert all(r['passed'] for r in G['near'])
assert F('4.373476835167')<F('4.373637185009')<F('4.37363719')
print('Exact strict overlap with the verified W13 certificate checked.')
PY
[[ ${1-} == --local-only ]] && exit 0
cxx=${CXX:-g++}
"$cxx" -std=c++17 -O3 -DNDEBUG "$previous/audit-closure.cpp" -o checker
jobs=${AUDIT_JOBS:-4}
[[ $jobs =~ ^[1-9][0-9]*$ && $jobs -le 64 ]]
pids=()
for ((i=0;i<jobs;i++)); do
  begin=$((3844*i/jobs)); end=$((3844*(i+1)/jobs))
  ./checker candidate.dat adopted.bin "$begin" "$end" adopted.bin >"shard-$i.log" 2>&1 &
  pids+=("$!")
done
status=0
for pid in "${pids[@]}"; do wait "$pid" || status=1; done
if ((status)); then
  for ((i=0;i<jobs;i++)); do tail -5 "shard-$i.log" >&2; done
  exit 1
fi
python3 -B - "$jobs" <<'PY'
import sys,json
from pathlib import Path
n=int(sys.argv[1])
reports=[json.loads(Path(f'shard-{i}.log').read_text().splitlines()[-1]) for i in range(n)]
assert all(r['passed'] and not r['failed_cells'] and r['geometry_range']==[3844*i//n,3844*(i+1)//n] for i,r in enumerate(reports))
assert sum(r['adopted_rows'] for r in reports)==2428141
print(json.dumps(dict(passed=True, geometry=3844, adopted_rows=2428141, shards=reports)))
PY
