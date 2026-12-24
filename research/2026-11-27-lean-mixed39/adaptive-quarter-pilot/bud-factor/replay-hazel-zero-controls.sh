#!/bin/bash
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
BUILD=$(realpath "$1")
MAIN=$(realpath "$2")
LEAN=$(realpath "$3")
OUT=$(realpath -m "$4")
NATIVE=""
if [[ $# -eq 5 ]]; then NATIVE=$(realpath "$5"); fi
test "$(git -C "$MAIN" rev-parse HEAD)" = 3dc70f67542719cef9f9ceff07a284e932ac3c45
"$LEAN" --version | grep 'commit f054605aea4b840552cca2e725580bffd1e1b704'
mkdir "$OUT"
cd "$BUILD"
sha256sum --check <<'DIGESTS'
8ebf9c3df98756f5f58741be21344aa61a2c9217ef153b046f2f0f9d34a775fd  hazel-chart
97828b0f11b1209d6d0a7ffa5136442d3b136cfb56a0014da17242367651b3f0  hazel-rows
f3c4095ae0df9907fd1f49f7086b13ae29f8cc9180131a3dfb7ac7c9a668a32e  hazel-guard-manifest.txt
DIGESTS
C="$HERE/hazel-zero-controls"
for mode in bernstein-tight bernstein-tight-zero original-zero; do
 python3 -B "$HERE/emit-hazel-trace.py" "$MAIN/research/2026-12-20-width/verify.cpp" --runtime-ids "$mode" > "$OUT/$mode.cpp"
 "${CXX:-c++}" -std=c++17 -O3 "$OUT/$mode.cpp" -o "$OUT/$mode"
done
rc=0
"$OUT/bernstein-tight" hazel-chart hazel-rows 16 8 "$C/controls.ids" > "$OUT/old.trace" 2> "$OUT/old.log" || rc=$?
test "$rc" = 2
grep 'unproved 12275 ' "$OUT/old.log"
grep 'unproved 12276 ' "$OUT/old.log"
grep '"failures":2}' "$OUT/old.log"
"$OUT/bernstein-tight" hazel-chart hazel-rows 16 8 "$C/root.ids" > "$OUT/positive.trace" 2> "$OUT/positive.log"
cmp "$C/positive-control.trace" "$OUT/positive.trace"
for mode in bernstein-tight-zero original-zero; do
 "$OUT/$mode" hazel-chart hazel-rows 16 8 "$C/controls.ids" > "$OUT/$mode.trace" 2> "$OUT/$mode.log"
 cmp "$C/controls.trace" "$OUT/$mode.trace"
done
run(){ "$LEAN" --run HazelStreamReplay.lean hazel-rows hazel-chart "$1" "$2" 16 "$3" "${@:4}"; }
run "$C/controls.trace" "$C/controls.ids" selected-cached hazel-guard-manifest.txt > "$OUT/passing-cached.log" 2>&1
run "$C/controls.trace" "$C/controls.ids" selected > "$OUT/passing-uncached.log" 2>&1
run "$C/positive-control.trace" "$C/root.ids" selected-cached > "$OUT/passing-positive.log" 2>&1
grep 'selected-cached: { rows := 3, boxes := 3, donors := 43, leaves := 3, splits := 0 }' "$OUT/passing-cached.log"
grep 'selected: { rows := 3, boxes := 3, donors := 43, leaves := 3, splits := 0 }' "$OUT/passing-uncached.log"
grep 'selected-cached: { rows := 1, boxes := 1, donors := 142, leaves := 1, splits := 0 }' "$OUT/passing-positive.log"
for mutation in noop illegal-restrict removed-restrictions;do
 if run "$C/$mutation.trace" "$C/controls.ids" selected-cached > "$OUT/$mutation.log" 2>&1;then echo "unexpected acceptance $mutation";exit 1;fi
done
if run "$C/controls.trace" "$C/duplicate.ids" selected-cached > "$OUT/duplicate.log" 2>&1;then exit 1;fi
if run "$C/controls.trace" "$C/controls.ids" full-cached > "$OUT/subset.log" 2>&1;then exit 1;fi
if [[ -n "$NATIVE" ]];then
 "$NATIVE" hazel-rows hazel-chart "$C/controls.trace" "$C/controls.ids" 16 selected-cached hazel-guard-manifest.txt > "$OUT/native-passing.log"
 diff <(grep '^selected-cached:' "$OUT/passing-cached.log") <(grep '^selected-cached:' "$OUT/native-passing.log")
 for mutation in noop illegal-restrict removed-restrictions;do
  if "$NATIVE" hazel-rows hazel-chart "$C/$mutation.trace" "$C/controls.ids" 16 selected-cached > "$OUT/native-$mutation.log" 2>&1;then exit 1;fi
 done
 if "$NATIVE" hazel-rows hazel-chart "$C/controls.trace" "$C/duplicate.ids" 16 selected-cached > "$OUT/native-duplicate.log" 2>&1;then exit 1;fi
 if "$NATIVE" hazel-rows hazel-chart "$C/controls.trace" "$C/controls.ids" 16 full-cached > "$OUT/native-subset.log" 2>&1;then exit 1;fi
fi
echo 'Zero restriction controls accepted and all mutations rejected.'
