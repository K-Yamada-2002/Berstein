#!/bin/sh
# Run from repository root. The fixed tables are not regenerated.
set -eu
d=research/2026-12-23-wave-conditioned
p=research/2026-12-20-width
work=${1:-$(mktemp -d)}
mkdir -p "$work"
cp "$p/verify.cpp" "$work/verify.cpp"
# Explicit original -> modified target. No tracked files are changed.
patch -s "$work/verify.cpp" -o "$work/verify_conditioned.cpp" <"$d/verify.patch"
cp "$p/search/discover.cpp" "$work/discover.cpp"
patch -s "$work/discover.cpp" -o "$work/discover_conditioned.cpp" <"$d/search.patch"
c++ -O3 -std=c++17 "$work/verify.cpp" -o "$work/verify_old"
c++ -O3 -std=c++17 "$work/verify_conditioned.cpp" -o "$work/verify_conditioned"
c++ -O3 -std=c++17 -I "$work" "$d/probe.cpp" -o "$work/probe_old"
c++ -O3 -std=c++17 -I "$work" -DCONDITIONED "$d/probe.cpp" -o "$work/probe_new"
python3 -B -S "$d/prep_controls.py" "$work"
python3 -B -S "$d/strict-example.py"
"$work/verify_old" "$work/petal.chart" "$work/petal.rows" 16 5 >"$work/petal-old.json"
"$work/verify_conditioned" "$work/petal.chart" "$work/petal.rows" 16 5 >"$work/petal-new.json"
seq 0 6399|sed 's/$/ -1 -1/'>"$work/petal-rows.txt"
for mode in old new; do
 "$work/probe_$mode" "$work/petal.chart4" "$work/petal.rows" 2 5 <"$work/petal-rows.txt" >"$work/petal-rows-$mode.log"
done
python3 -B -S - "$work" <<'PY'
from pathlib import Path
import sys
p=Path(sys.argv[1])
old=[x.split() for x in (p/'petal-rows-old.log').read_text().splitlines()]
new=[x.split() for x in (p/'petal-rows-new.log').read_text().splitlines()]
assert [x[:3] for x in old]==[x[:3] for x in new]
assert len(old)==6400
resc=[x[:3] for x,y in zip(old,new) if x[3]=='0' and y[3]=='1']
reg=[x[:3] for x,y in zip(old,new) if x[3]=='1' and y[3]=='0']
assert len(resc)==58 and not reg
assert sum(x[3]=='0' for x in old)==611 and sum(x[3]=='0' for x in new)==553
(p/'petal-rescued.txt').write_text(''.join(' '.join(x)+'\n' for x in resc))
PY
"$work/probe_old" "$work/petal.chart8" "$work/petal.rows" 4 5 <"$work/petal-rescued.txt" >"$work/petal-rescued-old-fine.log"
test "$(awk '$4==0{n++} END{print n+0}' "$work/petal-rescued-old-fine.log")" = 11
for mode in old new; do
 echo '579456 52 53'|"$work/probe_$mode" "$work/spur.chart" "$work/spur.rows" 16 8 >"$work/spur-$mode.log"
 echo '519777 95 96'|"$work/probe_$mode" "$work/mix.chart" "$work/mix.rows" 16 8 >"$work/mix-$mode.log"
 echo '688012 29 30'|"$work/probe_$mode" "$work/hazel.chart" "$work/hazel.rows" 16 8 >"$work/hazel-$mode.log"
done
python3 -B -S "$d/summarize-controls.py" "$work"
