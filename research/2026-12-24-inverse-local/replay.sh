#!/usr/bin/env bash
set -euo pipefail
# Usage: bash replay.sh [path/to/earlier/shape18.state]
checkpoint=${1:-}
cd "$(dirname "$0")"
python3 -B trie_audit.py short13-bans.json clock18.graph | diff -u clock18-audit.json -
python3 -B inverse_compact_audit.py clock18.graph one-natural.inverse | diff -u one-natural.compact-audit.json -
python3 -B inverse_projection.py clock18.graph one-natural.inverse one-natural.projection.json | diff -u one-natural.projection-audit.json -
if python3 -B inverse_compact_audit.py clock18.graph one-natural.inverse --mutate >/dev/null 2>&1; then
 echo 'ERROR: missing polygon accepted' >&2; exit 1
fi
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
python3 -B inverse_fragment_check.py clock18.graph sample-first.inverse --local-output "$tmp"
diff -u sample-first.audit.json "$tmp"
if [ -n "$checkpoint" ]; then
 test "$(sha256sum "$checkpoint" | cut -d' ' -f1)" = c2a46ae15c8e9e53bc0f62bcec4c5b19c0a773ab10fddcf8080d5f55b04b6d67
 python3 -B inverse_frozen_audit.py clock18.graph "$checkpoint" one-natural.inverse --bad 73133651975 0 0 2 1636 | diff -u one-natural.full-audit.json -
 python3 -B inverse_projection.py clock18.graph one-natural.inverse "$tmp" --extract "$checkpoint" | diff -u one-natural.projection-audit.json -
 cmp "$tmp" one-natural.projection.json
fi
python3 -B hybrid_exact.py toy.graph toy-shape.closed toy-mixed.proof toy-mixed.inverse --affine-toy | diff -u toy-mixed.log -
if python3 -B hybrid_exact.py toy.graph toy-shape.closed toy-mixed.proof toy-empty.inverse --affine-toy >/dev/null 2>&1; then
 echo "ERROR: omission of inverse row accepted" >&2;exit 1
fi

# Projection is a guarded finite oracle, not a permissive default-zero mask.
python3 -B - "$tmp" <<'PY2'
import json,sys
p=json.load(open('one-natural.projection.json'))
p['base'].pop()
with open(sys.argv[1],'w') as f:json.dump(p,f)
PY2
if python3 -B inverse_projection.py clock18.graph one-natural.inverse "$tmp" >/dev/null 2>&1; then
 echo "ERROR: missing projection query accepted" >&2;exit 1
fi
