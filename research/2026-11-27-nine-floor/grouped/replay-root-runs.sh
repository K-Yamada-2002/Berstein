#!/usr/bin/env bash
# Recheck the shorter physical graft on the already verified #35 mask.
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
prev=$(cd -- "$here/../../2026-11-26-atomic-floor" && pwd)
nine=$(cd -- "$here/.." && pwd)
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cd "$work"
python3 -B "$prev/generate.py" base 313,312131213 --memory 2 --depth 4 --spine 10 --width 140 --pitch 51/50 --shape-steps 10
python3 -B "$prev/bands-atomic.py" base atomic
python3 -B "$prev/add-balanced.py" atomic candidate 3/2
printf '%s  %s\n' 944dea7b67cc989cf7884a56826ede15f3339ae0167bad50cd5579c0b3344bcb candidate.dat | sha256sum -c -
python3 -B "$prev/pack.py" unpack "$nine/adopted.bits.xz.b64" frozen.bin c937277b8bb7b18ab4f26ef05d9c06b609939799de9ae4b3612144f6c741738d
python3 -B - "$here/grouped-roots.json" <<'PY'
import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text());assert len(d['chain'])==8
d['chain']=[x[:8] for x in d['chain']]
Path('roots-semantics.json').write_text(json.dumps(d))
PY
python3 -B "$prev/audit-complete-semantics.py" candidate.dat candidate.json roots-semantics.json
node "$here/audit-roots-runs.mjs" candidate.dat candidate.json frozen.bin "$here/grouped-roots.json"
python3 -B "$nine/roots-to-guards.py" roots-semantics.json | while read -r l r v; do
  node "$nine/guard-raw-rational.mjs" 313,312131213 "$l" "$r" 14 "$v"
done
