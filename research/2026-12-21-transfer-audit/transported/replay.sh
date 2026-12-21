#!/usr/bin/env bash
set -euo pipefail
d=research/2026-12-21-transfer-audit/transported
repo=$PWD
work=${1:?give a new working-directory path}
mode=${2:-quick}
if [[ -e "$work" ]]; then echo "$work already exists" >&2; exit 2; fi
mkdir -p "$work"
work=$(cd "$work" && pwd)
sha256sum -c "$d/pinned-inputs.sha256"
while read -r _ f; do
    mkdir -p "$work/${f%/*}"
    cp "$f" "$work/$f"
done < "$d/pinned-inputs.sha256"
cp -R "$d"/{analysis,trace,root,local,hybrid,greedy} "$work/"
receipts="$repo/$d/receipts"
cd "$work"
export PYTHONDONTWRITEBYTECODE=1
python3 -B -S research/2026-12-21-transfer-audit/hub-pilot.py 0 inputs/short13 > sample.log 2>&1
input=inputs/short13
printf '%s  %s\n' \
    95342abed36c2ccd8c1c5b889098e0719e06675ad864cb4083b85b9628b133f1 "$input/chart" \
    f76c82211ae8c292ec5b00accd741379d146bedaee411f9df09d4a4ec82af71d "$input/rows" | sha256sum -c -
python3 -B -S trace/physical.py "$input/chart" | diff -u "$receipts/physical.json" -
python3 -B -S trace/point.py "$input/chart" "$input/rows" 6 7 8 | diff -u "$receipts/point.json" -
python3 -B -S analysis/build_trim.py
python3 -B -S root/build.py
python3 -B -S local/build.py
python3 -B -S local/build_repair.py
${CXX:-c++} -O3 -std=c++17 root/root.cpp -o root/one
root/one "$input/chart" "$input/rows" 1 8 22 1 16000 | diff -u "$receipts/root-narrow.csv" -
root/one "$input/chart" "$input/rows" 1 8 22 0 16000 | diff -u "$receipts/root-wide.csv" -
${CXX:-c++} -O3 -std=c++17 local/unit.cpp -o local/unit
local/unit "$input/chart" "$input/rows" | diff -u "$receipts/unit-s13.txt" -
if [[ "$mode" == quick ]]; then exit 0; fi
case "$mode" in layers|watched|alternate) ;; *) exit 2;; esac
if [[ "$mode" == layers ]]; then
    ${CXX:-c++} -O3 -std=c++17 local/layers.cpp -o local/layers
    ${CXX:-c++} -O3 -std=c++17 local/frozen.cpp -o local/frozen
    # Six/other cases may be slow; the hard limits are in the published receipt.
    printf '55991 1 1 7 45 49\n' |
       local/layers "$input/chart" "$input/rows" 32 7 8 8 1 3000000 96 600 layers.atoms 5 | diff -u "$receipts/layers-5-8-8-1.log" -
    sha256sum -c "$receipts/layers-5-8-8-1.sha256"
    printf '55991 1 1 7 45 49\n' |
       local/frozen "$input/chart" "$input/rows" layers.atoms 32 7 8 8 1 5 600 | diff -u "$receipts/frozen-5-8-8-1.log" -
    printf '55991 1 1 7 45 47\n' |
       local/layers "$input/chart" "$input/rows" 32 7 8 8 1 800000 48 180 slim.atoms 6 | diff -u "$receipts/slim-6-45-47.log" -
    sha256sum -c "$receipts/slim-6-45-47.sha256"
    printf '55991 1 1 7 45 47\n' |
       local/frozen "$input/chart" "$input/rows" slim.atoms 32 7 8 8 1 6 180 | diff -u "$receipts/frozen-slim-6.log" -
    awk '$0!="55991:1:1:7:45"' slim.atoms > bad.atoms
    if printf '55991 1 1 7 45 47\n' |
       local/frozen "$input/chart" "$input/rows" bad.atoms 32 7 8 8 1 6 180 > mutation.log 2>&1; then
       echo 'mutation unexpectedly passed' >&2; exit 2
    fi
    grep -qx 'missing required replayer atom' mutation.log
fi
if [[ "$mode" == watched ]]; then
    python3 -B -S hybrid/build.py
    ${CXX:-c++} -O3 -std=c++17 hybrid/watched.cpp -o hybrid/watched
    printf '55991 1 1 1 45 49\n' |
       SHAPE_PITCH_DEN=200 hybrid/watched "$input/chart" "$input/rows" 32 7 8 2 1 12500000 160000000 900 watched.atoms
fi
if [[ "$mode" == alternate ]]; then
    python3 -B -S trace/alternate.py
    ${CXX:-c++} -O3 -std=c++17 trace/alternate.cpp -o trace/alternate
    for s in 8 16 32 64 128; do for k in 7 8; do for t in 0 1; do
        echo "$s $k $t"
        printf '26831 7 8\n96511 26 27\n' | trace/alternate "$input/chart" "$input/rows" "$s" "$k" "$t"
    done; done; done | diff -u "$receipts/traversal.txt" -
fi
