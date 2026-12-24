#!/usr/bin/env bash
set -euo pipefail
checkpoint=${1:-}
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B trie_audit.py x-bans.json x-post-3-.04.graph | diff -u graph-audit.json -
xz -dc dynamic-fixed-projection.json.xz > "$tmp/fixed.json"
python3 -B band_fixed_exhaust.py x-post-3-.04.graph "$tmp/fixed.json" --projection --g 1 --q 7 | diff -u dynamic-fixed-packed.audit.json -
python3 -B band_projection.py x-post-3-.04.graph x-dynamic-local-1-7.band.proof dynamic-positive.projection.json | diff -u dynamic-positive.audit.jsonl -
python3 -B band_projection.py x-post-3-.04.graph two-bands.proof two-bands.projection.json | diff -u two-bands.audit.jsonl -
# Guard that an unrecorded queried row is not interpreted as zero.
python3 -B - "$tmp/fixed.json" "$tmp/bad.json" <<'PY2'
import json,sys
p=json.load(open(sys.argv[1]));p['rows'].pop()
with open(sys.argv[2],'w')as f:json.dump(p,f)
PY2
if python3 -B band_fixed_exhaust.py x-post-3-.04.graph "$tmp/bad.json" --projection --g 1 --q 7 >/dev/null 2>&1; then
 echo 'ERROR: missing projection row accepted' >&2;exit 1
fi
if [ -n "$checkpoint" ]; then
  python3 -B band_fixed_exhaust.py x-post-3-.04.graph "$checkpoint" --g 1 --q 7 --out "$tmp/rebuilt.json" | diff -u dynamic-fixed-packed.audit.json -
  cmp "$tmp/rebuilt.json" "$tmp/fixed.json"
  python3 -B band_projection.py x-post-3-.04.graph x-dynamic-local-1-7.band.proof "$tmp/positive.json" --extract "$checkpoint" | diff -u dynamic-positive.audit.jsonl -
  cmp "$tmp/positive.json" dynamic-positive.projection.json
  python3 -B band_projection.py x-post-3-.04.graph two-bands.proof "$tmp/two.json" --extract "$checkpoint" | diff -u two-bands.audit.jsonl -
  cmp "$tmp/two.json" two-bands.projection.json
fi
