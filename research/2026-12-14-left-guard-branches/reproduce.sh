#!/usr/bin/env bash
# From a checkout containing this directory. Bounded discovery, not a proof.
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
repo=$(cd "$here/../.." && pwd)
work=$(realpath -m "${BERSTEIN_WORK:-$PWD/dec14-scratch}")
mkdir -p "$work"/work
# New experiment directory, never overwrite an earlier run.
case "${1:?use prepare, short, long, or guard}" in
 prepare|short|long|guard) ;;
 *) exit 2;;
esac
src="$repo/research/2026-11-29-evening-palindrome/src"
base="$repo/research/2026-12-12-adaptive-bins"
kp="$repo/research/2026-12-12-keep3"
w="$repo/research/2026-12-13-successor-ranges"
cd "$work/work"
bay=1313,3131,21312,31113121,12131113,21113121,12131112,11131213,31213111,31113122,22131113,311111312,213111113,111131212,212131111,2111113121,1213111112

make_graph() {
 local x=$1 bans=$2 depth=$3
 python3 -B "$src/generate-selective.py" "$x-orig" "$bans" --memory 2 --depth "$depth" \
   --spine 10 --grid 64 --width 155 --pitch 509/500 --shape-steps 12 >"$x.log"
 python3 -B "$src/bands-atomic.py" "$x-orig" "$x-atom"
 python3 -B "$src/add-balanced.py" "$x-atom" "$x" 3/2
 python3 -B "$base/cuts.py" "$x.json" 16 >"$x.cuts"
}
case "$1" in
 prepare)
  test ! -e search.cpp
  patch -s -o old.cpp "$base/search.cpp" <"$kp/search.patch"
  sed 's/n<=120/n<=144/' old.cpp >search.cpp
  patch -s -o audit-closure.cpp "$src/audit-closure.cpp" <"$w/trials/side.patch"
  c++ -O3 -std=c++17 search.cpp -o search
  python3 -B "$here/compact.py" search.cpp >compact.cpp
  c++ -O3 -std=c++17 compact.cpp -o compact
  python3 -B "$here/reachable.py" "$base/verify.cpp" >reachable.cpp
  c++ -O3 -std=c++17 reachable.cpp -o reachable
  patch -s -o refine.cpp "$base/verify.cpp" <"$w/trials/split.patch"
  python3 -B "$here/cell-probe.py" refine.cpp >cell-probe.cpp
  c++ -O3 -std=c++17 -I "$w/trials" cell-probe.cpp -o cell-probe
  ;;
 short)
  for spec in "short213 1313,213,312,3131 4 4 .08 .03" \
              "short213deep 1313,213,312,3131 6 8 .02 .01" \
              "short121 121,1313,21312,22131113,31113122,3131 4 4 .08 .03" \
              "short121deep 121,1313,21312,22131113,31113122,3131 5 8 .02 .01" \
              "relaxed1312 1312,1313,2131,3131 6 8 .02 .01"; do
   read -r n bans depth pieces start stop <<< "$spec"
   test ! -e "$n.raw"
   make_graph "$n" "$bans" "$depth"
   ./compact "$n.dat" "$n.raw" 1.018 155 "$pieces" 0 35 "$start" > "$n.p"
   ./compact "$n.dat" "$n.finish" 1.018 155 16 0 38 "$stop" "$n.cuts" "$n.raw" > "$n.r"
   ./compact "$n.dat" "$n.finaltrace" 1.018 155 16 0 40 .00000001 "$n.cuts" "$n.finish" >"$n.finaltrace.log"
  done
  ;;
 long)
  name="${2:?use yew, alt2213, or alt221long}"
  old=38071eb3076031899cfc627e0dd4ed7251c415cb8504c50bcfdf58d45efb7a64
  last=b85c3bfffcfc83a54b2f5457acfd783d203cb5b7ca61d98275a8e1c0a7de67af
  sed "s/$old/$last/" "$kp/lift.py" >lift.py
  python3 -B - <<'PY'
from pathlib import Path
s = Path("lift.py").read_text()
test="max(abs(int(a.split()[0])-int(b.split()[0])) for a,b in zip(ends[j], new_ends[i])) > (1<<48)//10000"
assert s.count("ends[j]!=new_ends[i]")==1
Path("closer.py").write_text(s.replace("ends[j]!=new_ends[i]",test))
PY
  if [ ! -s fir.dat ]; then make_graph fir "$bay,311111113121,121311111113" 4; fi
  case "$name" in
   yew) word=1111113121; sweeps=12; repair=72; first=.740; stop=.650;;
   alt2213) word=2213; sweeps=8; repair=0; first=.665; stop=.65;;
   alt221long) word=2213111213; sweeps=12; repair=42; first=.68; stop=.67;;
   *) exit 2;;
  esac
  test ! -e "$name.pre"
  reverse=$(printf '%s' "$word" | rev)
  make_graph "$name" "$bay,$word,$reverse" 4
  python3 -B closer.py "$w" fir "$name" "$name.seed" >"$name.lift"
  ./compact "$name.dat" "$name.pre" 1.018 155 8 0 "$sweeps" "$first" "$name.seed" >"$name.p"
  if [ "$repair" -ne 0 ]; then
    ./compact "$name.dat" "$name.repair" 1.018 155 16 0 "$repair" "$stop" "$name.cuts" "$name.pre" >"$name.r"
  fi
  ;;
 guard)
  cd "$repo"
  python3 -B "$here/sharp-small.py"
  python3 -B "$here/necessity.py" 1313,213,312,3131 4.281744194
  python3 -B "$here/necessity.py" 121,1313,21312,22131113,31113122,3131 4.340349345
  for spec in "short213 4.281744194" "short121 4.340349345" "relaxed1312 4.281744194" \
       "yew 4.343890508845" "alt2213 4.343891466596" "alt221long 4.343891466596"; do
    read -r x z <<< "$spec"
    python3 -B "$here/run-extra-guard.py" "$work/work/$x.json" "$z"
  done
 ;;
esac
