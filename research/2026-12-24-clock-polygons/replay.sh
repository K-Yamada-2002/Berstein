#!/usr/bin/env bash
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
tmp="$(mktemp -d)";trap 'rm -rf "$tmp"' EXIT
cd "$here"
sha256sum -c SHA256SUMS
xz -dc short13.12.loops.xz > "$tmp/loops"
for NAME in base18 raw18; do
 extra=();if [[ "$NAME" == raw18 ]];then extra+=(--no-minimize);fi
 python3 -B trie_chart.py "$tmp/loops" "$tmp/$NAME.graph" --n 18 --depth 3 --partial "${extra[@]}" >/dev/null
 cmp "$NAME.graph" "$tmp/$NAME.graph"
 cmp "$NAME.graph.json" "$tmp/$NAME.graph.json"
done
for N in 18 40 80 225; do
 python3 -B trie_chart.py "$tmp/loops" "$tmp/bcap$N.graph" --n "$N" --branch-only --block-cap .02 --no-minimize --partial --merge-partials .04 --depth 2 --digit-limit 9 >/dev/null
 cmp "bcap$N.graph" "$tmp/bcap$N.graph"
 cmp "bcap$N.graph.json" "$tmp/bcap$N.graph.json"
done
for f in base18.graph raw18.graph bcap18.graph bcap40.graph bcap80.graph bcap225.graph;do
 python3 -B trie_audit.py short13-bans.json "$f"
done | diff -u graph-audit.jsonl -
python3 -B clock_language_audit.py base18.graph raw18.graph bcap18.graph bcap40.graph bcap80.graph bcap225.graph | diff -u clock-language.jsonl -
python3 -B clock_dimension.py bcap18.graph bcap40.graph bcap80.graph bcap225.graph | diff -u clock-dimension.jsonl -
python3 -B bind_inputs.py | diff -u binding.json -
python3 -B polygon_exact.py subset18.graph tri18.mask.initial --audit-initial | diff -u tri18-exact-initial.json -
for t in 0 1;do
 python3 -B polygon_exact.py subset18.graph tri18.mask.r0 --root 1 7 54 "$t" --span 6 | diff -u "poly-1-7-54-$t.json" -
 python3 -B polygon_exact.py subset18.graph tri18.mask.r0 --root 1 7 54 "$t" --rect-only --span 16 | diff -u "rect-1-7-54-$t.json" -
done
python3 -B direct_slope_audit.py subset18.graph tri18.mask.r0 rect-1-7-54-0.json rect-1-7-54-1.json | diff -u slope-direct.json -
python3 -B hull_local_audit.py | diff -u hull-local.jsonl -
python3 -B hull_check.py toy.graph toy.closed toy.proof --affine-toy | diff -u toy-hull.check.json -
if python3 -B hull_check.py toy.graph toy.closed toy.mutation.proof --affine-toy > "$tmp/mutation.log" 2>&1; then echo "Mutation unexpectedly passed"; exit 1; fi
echo VERIFIED GRAPH, CORRELATED LOCAL COVER, AND AFFINE CONTROL
