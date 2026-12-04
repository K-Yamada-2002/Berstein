#!/usr/bin/env bash
set -euo pipefail
unset PYTHONOPTIMIZE
cd -- "$(dirname -- "$0")"
base='1313,21312,311131213,312131113,3131,131212131'
check() {
 python3 -B finite-guard.py "$@"
 node check-directed.mjs "$@"
}
check 4373476835167/1000000000000 20 11133/12132 "$base,3121213"
check 4373637185009/1000000000000 20 111321/121331 "$base,2121311131212"
if python3 -B finite-guard.py 4373476835167/1000000000000 16 11133/12132 "$base,3121213" >/dev/null; then
 echo "R7 radius-16 negative control failed to fail" >&2; exit 1
fi
if python3 -B finite-guard.py 4373637185009/1000000000000 15 111321/121331 "$base,2121311131212" >/dev/null; then
 echo "W13 radius-15 negative control failed to fail" >&2; exit 1
fi
if node check-directed.mjs 4373476835166500/1000000000000000 20 11133/12132 "$base,3121213" >/dev/null 2>&1; then
 echo "R7 height mutation failed to fail" >&2; exit 1
fi
