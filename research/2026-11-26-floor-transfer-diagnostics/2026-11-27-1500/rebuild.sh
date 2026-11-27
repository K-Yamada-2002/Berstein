#!/usr/bin/env bash
# Rebuild the diagnostic discovery variants, never a certificate verifier.
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
parent=$(cd -- "$here/.." && pwd)
repo=$(cd -- "$parent/../.." && pwd)
mkdir -p "$1"
cd "$1"
export PINNED_AUDIT_SRC="$repo/upstream/Markov_interior/old/audit.cpp"
python3 -B "$parent/reference/no-reverse.py" "$parent/reference/native-depth5.cpp" core.cpp
python3 -B "$parent/speed.py" core.cpp fast.cpp
python3 -B "$parent/2200/splice-spectrum.py"
python3 -B "$parent/2200/incremental-union.py"
for key in five seven eight nine; do
 case "$key" in
 five) ban=313,31213;;
 seven) ban=313,1213121;;
 eight) ban=313,12131213,31213121;;
 nine) ban=313,312131213;;
 esac
 python3 -B "$parent/generate.py" "$key-base" "$ban" --memory 2 --depth 4 --spine 10 --width 140 --pitch 51/50 --shape-steps 10
 python3 -B "$parent/2200/bands-atomic.py" "$key-base" "$key-atomic"
 python3 -B "$parent/2200/add-balanced.py" "$key-atomic" "$key" 3/2
done
python3 -B "$parent/2200/compact-ratios.py" five seven eight nine
python3 -B "$parent/2200/witness-cache.py"
python3 -B "$here/anchor-cache.py"
c++ -O3 -std=c++17 -pthread cached-anchors.cpp -o cached-anchors
