#!/usr/bin/env bash
# Run from Berstein repository root. Expensive full brush is optional.
set -euo pipefail
here=research/2026-12-21-transfer-audit
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
node "$here/independent-returns.mjs" | diff -u "$here/independent-returns.json" -
python3 -B -S "$here/raw_guard.py" cp35 4.099988668 | diff -u "$here/raw-tight.json" -
python3 -B -S "$here/thin-cp35.py" | diff -u "$here/redundant-bans.json" -
python3 -B -S "$here/thin-cp35.py" 89799781/21900000 | diff -u "$here/thin-second.json" -
node "$here/check-omissions.mjs"
python3 -B -S "$here/relaxed.py" | diff -u "$here/relaxed-language.json" -
python3 -B -S "$here/raw_guard.py" cp35-discrete 89799781/21900000 | diff -u "$here/relaxed-guard.json" -
python3 -B -S "$here/raw_guard.py" cp35-discrete 4.100440407 | diff -u "$here/relaxed-tight.json" -
python3 -B -S "$here/thresholds.py" | diff -u "$here/thresholds.json" -
for name in short13 short17; do
    python3 -B -S "$here/raw_guard.py" "$name" 4.09999 | diff -u "$here/$name-guard.json" -
done
python3 -B -S "$here/short-check.py"
python3 -B -S "$here/compare-short.py" | diff -u "$here/compare-short.json" -
c++ -std=c++17 -O3 -Wall -Wextra "$here/exact-scale.cpp" -o "$tmp/scale"
{
    echo 'A B baseline'
    python3 -B -S "$here/explicit-scales.py" | "$tmp/scale"
    for spec in 'A AB 10:512:1' 'B A 100:4096:1' 'AB B 1000:32768:1' 'AABB A 10000:262144:1'; do
        echo "$spec"
        # The arguments in each row are literal, space-separated flags.
        read -r -a args <<< "$spec"
        python3 -B -S "$here/explicit-scales.py" "${args[@]}" | "$tmp/scale"
    done
} | diff -u "$here/scale-grid.txt" -
c++ -std=c++17 -O3 "$here/sweep.cpp" -o "$tmp/sweep"
limit=${1:-5000000}
python3 -B -S "$here/range_inner.py" "$limit" > "$tmp/axes"
"$tmp/sweep" 948000000000000 1004000000000000 < "$tmp/axes" > "$tmp/gaps"
test ! -s "$tmp/gaps"
