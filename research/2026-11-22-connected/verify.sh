#!/usr/bin/env bash
# Replay the new certificates, then combine with the separately pinned earlier result.
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
research=$(cd -- "$here/.." && pwd)
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
for part in length4 reuse twofour; do
  bash "$research/2026-11-22-$part/verify.sh" | tee "$work/$part.log"
done
python3 -B -S "$here/verify-union.py" "$work/length4.log" "$work/reuse.log" "$work/twofour.log"
