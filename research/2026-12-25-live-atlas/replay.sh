#!/bin/bash
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd);R=$(realpath "$1");O=$(realpath -m "$2");mkdir -p "$O";cd "$O"
A="$R/research/2026-12-24-atlas-diagnosis"
W="$R/research/2026-12-20-width"
cp "$A/petal/chart" chart;cp "$A/petal/atlas" support.atlas
xz -dc "$W/petal.txt.xz" > rows
python3 -B "$A/source/audit_atlas.py" chart support.atlas "$A/petal/root.json" 5 3 4 > atlas.audit.json
cmp atlas.audit.json "$A/petal/atlas.audit.json"
python3 - <<'PY'
from pathlib import Path
v=list(map(int,Path('chart').read_text().split()));N,W,D,T,Q=v[:5]
Path('geometry').write_text(str(N)+'\n'+'\n'.join(''.join('1'if q>=0 else'0' for q in v[5+9*i:8+9*i])for i in range(N))+'\n')
PY
python3 -B "$D/make_atlas_focus.py" "$R/research/2026-12-24-run-mask/source" source
python3 -B "$D/make_order.py" source order-source
python3 -B "$D/make_live.py" order-source live-source
g++ -O3 -std=c++17 live-source/sparse-focus.cpp -o focus
export WAVE_SHAPE_ATLAS="$O/support.atlas" HAZEL_GEOMETRY_MASK="$O/geometry" HAZEL_TIERED=1 HAZEL_PREFERRED="$O/rows"
set +e
HAZEL_MAX_POPS=1000 HAZEL_CHECKPOINT="$O/seed.state" ./focus chart rows 16 5 120 seed.rows <<'ROOT' > seed.log
1036 2 33
ROOT
rc=$?;set -e;test "$rc" = 2
export HAZEL_MIN_CAPTURE=8 HAZEL_MIN_CAPTURE_TWO=1 HAZEL_TRIM=1 HAZEL_PRIORITY=1 HAZEL_RESTART="$O/seed.state"
HAZEL_CHECKPOINT="$O/base.state" ./focus chart rows 16 5 120 base.rows seed.rows.deletions <<'ROOT' > base.log
1036 2 33
ROOT
HAZEL_LIVE_WANTED=1 HAZEL_RELINK_WANTED=1 HAZEL_EARLY_RELINK=1024 HAZEL_CHECKPOINT="$O/live.state" ./focus chart rows 16 5 120 live.rows seed.rows.deletions <<'ROOT' > live.log
1036 2 33
ROOT
sha256sum -c "$D/table-sha256.txt"
python3 -B "$D/summarise.py" > search-summary.json;cmp search-summary.json "$D/search-summary.json"
g++ -O3 -std=c++17 "$W/verify.cpp" -o original
python3 -B "$A/source/make_verifier.py" "$W/verify.cpp" verify-atlas.cpp
g++ -O3 -std=c++17 verify-atlas.cpp -o atlas
for mode in base live;do
 ./original chart "$mode.rows" 16 5 > "$mode.original.json";cmp "$mode.original.json" "$D/$mode.original.json"
 ./atlas chart "$mode.rows" support.atlas 5 > "$mode.verify.json";cmp "$mode.verify.json" "$D/$mode.verify.json"
 python3 - "$mode.rows" <<'PY'
from pathlib import Path
import sys
z=list(map(int,Path(sys.argv[1]).read_text().splitlines()[1036].split()))
assert any(a<=2 and b>=33 for a,b in zip(z[::2],z[1::2]))
PY
done
