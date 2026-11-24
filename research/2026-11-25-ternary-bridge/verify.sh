#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
base="$here/../2026-11-22-length4"
reuse="$here/../2026-11-22-reuse"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
printf '%s  %s\n' \
  dc5f273b822c15c59266e52a2c34cf92b050b7330bdc94b8aa4b3addf4d4464e "$base/prepare.cjs" \
  1bc0cecf3919d246a92831f686c54b96a02194c737856e5798291af0c5f68186 "$base/unpack.py" \
  4f115194c9dfae5d54726917657c51f2550fe7ec0364d6fe73f9c2fd7ba38674 "$reuse/verify-noncentral.cjs" | sha256sum -c -
node "$base/prepare.cjs" "$work/geometry"
printf '%s  %s\n' e04ef560bc3146c423ab55188ce318bf8167b3840eda1526fe8a8c6dcfa0006c "$work/geometry.dat" | sha256sum -c -
python3 -B -S "$base/unpack.py" "$base/adopted.bits.xz.b64" "$work/adopted.bin"
node "$reuse/verify-noncentral.cjs" 1212 >"$work/cap.json"
python3 -B -S - "$work/cap.json" <<'PY'
from pathlib import Path
import json
import sys
r = json.loads(Path(sys.argv[1]).read_text())
if (r.get("strictlyBelowCandidate") is not True
    or int(r["max"][1]) > 4507210928046
    or int(r["far"][1]) > 4507208813515):
    raise SystemExit("Inherited bound not verified")
PY
node "$here/bridge.mjs" "$work/adopted.bin" "$work/geometry.meta.json"
