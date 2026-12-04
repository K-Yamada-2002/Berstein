#!/usr/bin/env bash
# Fixed-mask replay only. The adaptive search and its previous masks are not needed.
set -euo pipefail
unset PYTHONOPTIMIZE
export LC_ALL=C
here=$(cd -- "$(dirname -- "$0")" && pwd)
previous="$here/../2026-11-29-evening-palindrome/src"
src="$here/src"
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
python3 -B "$src/restrict-product.py" full candidate zero-seed.bin unused.bin split 2121311131212
rm -f zero-seed.bin unused.bin
python3 -B "$src/audit-product.py" full candidate | tee product-summary.json
cat <<'SUMS' | sha256sum -c
1a459cbde6d2024db89516701a149f84f1a98c68e85ccebe5c90f98e0b3b8562  full.dat
1167c35b12823060c4d7a7e9612911ec5a8f25ed372f113c13226bc3d5a9c709  candidate.dat
c49a1f943dbf81c95605b42bd88b6512d485c4d779b47324e3df2c17058f3160  candidate.json
SUMS
cat "$here"/bitmap/adopted.bits.xz.b64.part-* > adopted.b64
python3 -B "$previous/pack.py" unpack adopted.b64 adopted.bin 6c36231f7f01e474cd3e3d5e3af2b0416ce18b7b97365d8c1fbcd76a3e1edcf9
node "$src/audit-split-physical.mjs" candidate.dat candidate.json adopted.bin "$here/entry.json" \
  4373637185009/1000000000000 4373676789/1000000000 111321/121331 | tee entry-summary.json
guard="$here/../2026-12-04-finite-guard"
guard_bans="1313,21312,311131213,312131113,3131,131212131,2121311131212"
python3 -B "$guard/finite-guard.py" 4373637185009/1000000000000 20 111321/121331 "$guard_bans" | tee guard-summary.json
node "$guard/check-directed.mjs" 4373637185009/1000000000000 20 111321/121331 "$guard_bans" | tee guard-independent.json
python3 -B - <<'PY'
from fractions import Fraction as F
from pathlib import Path
from json import load
b=Path('adopted.bin').read_bytes()
assert len(b)==80*80*281*32 and b.count(1)==6_787_597 and set(b)=={0,1}
G=load(open('guard-summary.json'))
assert G['padding']['pairs']==1444 and G['padding']['separator']==13
D=load(open('guard-independent.json'))
assert G['passed'] and D['passed'] and G['radius']==D['radius']==20
assert G['root']==D['root']==['111321', '121331'] and F(G['threshold'])==F(D['threshold'])==F('4373637185009/1000000000000')
assert G['bans']==D['bans']==['1313', '21312', '311131213', '312131113', '3131', '131212131', '2121311131212']
assert not G['bulk']['unresolved'] and len(G['near'])==len(D['near'])==40
assert {r['position'] for r in G['near']}=={r['position'] for r in D['near']}==set(range(-20,21))-{0}
assert all(r['passed'] for r in G['near'])
# d(r) = (3605320 - 814203*r)/13996; compare with positive sqrt(10) by squaring.
def d(r): return (3605320-814203*r)/13996
assert 0<d(F('4.373676789')) and d(F('4.373676789'))**2<10<d(F('4.373637185009'))**2
print('Exact strict overlap with the previous quadratic reach verified.')
PY
[[ ${1-} == --local-only ]] && exit 0
cxx=${CXX:-g++}
"$cxx" -std=c++17 -O3 -DNDEBUG "$previous/audit-closure.cpp" -o checker
jobs=${AUDIT_JOBS:-4}
[[ $jobs =~ ^[1-9][0-9]*$ && $jobs -le 64 ]]
pids=()
for ((i=0;i<jobs;i++)); do
  begin=$((6400*i/jobs)); end=$((6400*(i+1)/jobs))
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
assert all(r['passed'] and not r['failed_cells'] and r['geometry_range']==[6400*i//n,6400*(i+1)//n] for i,r in enumerate(reports))
assert sum(r['adopted_rows'] for r in reports)==6_787_597
print(json.dumps(dict(passed=True, geometry=6400, adopted_rows=6787597, shards=reports)))
PY
