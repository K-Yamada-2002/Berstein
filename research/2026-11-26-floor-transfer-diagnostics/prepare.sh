#!/usr/bin/env bash
set -eu
here=$(cd -- "$(dirname -- "$0")" && pwd)
repo=$(cd -- "$here/../.." && pwd)
work=${1:?Pass a scratch directory outside the repository tree}
mkdir -p "$work"
cp "$here/"*.py "$work/"
cp "$repo/research/2026-11-26-palindrome-caps/guard.py" "$work/"
cp -r "$here/reference" "$work/base"
old="$repo/research/2026-11-24-short313-sqrt20"
cd "$work"
python3 base/no-reverse.py base/native-depth5.cpp core.cpp
python3 speed.py core.cpp fast.cpp
c++ -O3 -pthread fast.cpp -o search-fast
c++ -O3 -pthread core.cpp -o search
c++ -O3 -pthread base/native-depth5.cpp -o search-reverse
node "$old/generate.cjs" old 4
python3 "$old/unpack.py" "$old/adopted.bits.xz.b64" old.bin
python3 generate.py seven 313,1213121 --memory 2 --depth 4 --spine 8 --width 112 --pitch 41/40 --shape-steps 8
python3 generate.py eleven 313,12131213121 --memory 2 --depth 4 --spine 8 --width 140 --pitch 51/50 --shape-steps 10
python3 base/audit-native.py seven.dat seven.json
python3 base/audit-native.py eleven.dat eleven.json
python3 lift.py lift7 1213121
python3 lift.py lift11 12131213121
python3 audit-lift.py lift7
python3 audit-lift.py lift11
python3 add-pairs.py seven bonus7
python3 make-anchored.py
python3 make-audit.py
python3 anchored.py pairq base/near-safe-low.rules.json --special --memory 3 --depth 4 --spine 3 --width 80 --pitch 21/20 --shape-steps 8
python3 audit-anchored.py pairq.dat pairq.json
python3 paired-root.py pairq
