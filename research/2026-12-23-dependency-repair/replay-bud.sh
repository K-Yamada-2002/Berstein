#!/usr/bin/env bash
set -euo pipefail
D=$(cd -- "$(dirname -- "$0")" && pwd)
ROOT=$(cd "$D/../.." && pwd)
WORK=$(realpath -m "${1:?new work directory}")
python3 -B - "$ROOT" "$WORK" <<'PY'
from pathlib import Path
import json,lzma,sys
root,work=map(Path,sys.argv[1:]);work.mkdir()
width=root/'research/2026-12-20-width'
sys.path.insert(0,str(width))
from chart import Chart
cfg=json.loads((width/'bud.json').read_text())
c=Chart(tuple(cfg['bans']),cfg['width'],cfg['grid'],cfg['scale'],memory=cfg.get('memory',2),split=tuple(cfg.get('split',())),group=cfg.get('group',''))
c.write(work/'chart',cfg['ratio_parts'])
(work/'known.rows').write_bytes(lzma.decompress((width/'bud.txt.xz').read_bytes()))
(work/'full.rows').write_text(f'0 {c.grid} \n'*(2*c.n*c.n*c.width))
PY
CC=${CXX:-c++}
"$CC" -std=c++17 -O3 "$D/incremental_split.cpp" -o "$WORK/repair"
"$CC" -std=c++17 -O3 "$ROOT/research/2026-12-20-width/verify.cpp" -o "$WORK/verify"
printf '1593 2 3\n' | "$WORK/repair" "$WORK/chart" "$WORK/known.rows" 16 7 300 "$WORK/known.result"
"$WORK/verify" "$WORK/chart" "$WORK/known.result" 16 7 | diff -u "$D/bud-fixed-verify.json" -
printf '1593 2 3\n' | "$WORK/repair" "$WORK/chart" "$WORK/full.rows" 16 7 600 "$WORK/full.result"
"$WORK/verify" "$WORK/chart" "$WORK/full.result" 16 7 | diff -u "$D/bud-from-full-verify.json" -
