#!/usr/bin/env bash
set -euo pipefail
result=$1
jobs=${2:-7}
tool=$(cd "$(dirname "$0")/.." && pwd)/audit-direct
sha256sum -c pins.log
python3 - "$result" <<'PY'
import json,sys
a=json.load(open(sys.argv[1]))
assert a['closed_family_found'] and a['surviving_states']>0
PY
read -r magic sides rest < candidate.dat
[[ $magic == FREIMAN_DYADIC_GRAPH_V1 ]]
geoms=$((sides*sides))
stride=$(((geoms+jobs-1)/jobs))
dir="$result.independent"
mkdir "$dir"
cp "$result.alive.bin" "$dir/frozen.bin"
sha256sum candidate.dat "$dir/frozen.bin" > "$dir/pins.log"
date -u > "$dir/start.log"
export TOOL="$tool" AUDIT_DIR="$dir" GEOMS="$geoms" STRIDE="$stride"
seq 0 "$stride" "$((geoms-1))" | xargs -P "$jobs" -I{} bash -c '
 a=$1; b=$((a+STRIDE)); if ((b>GEOMS)); then b=$GEOMS; fi
 "$TOOL" candidate.dat "$AUDIT_DIR/frozen.bin" "$a" "$b" > "$AUDIT_DIR/slice-$a.log" 2>&1
' _ '{}'
python3 - "$dir" "$result" "$geoms" "$stride" <<'PY'
import json,sys
from pathlib import Path
d=Path(sys.argv[1]); r=json.load(open(sys.argv[2])); n,s=map(int,sys.argv[3:5])
slices=[json.loads((d/f'slice-{i}.log').read_text().splitlines()[-1])for i in range(0,n,s)]
assert [a['geometry_range']for a in slices]==[[i,min(n,i+s)]for i in range(0,n,s)]
assert all(a['passed'] and a['failed_cells']==0 for a in slices)
assert sum(a['adopted_rows']for a in slices)==r['surviving_states']==(d/'frozen.bin').read_bytes().count(1)
out=dict(geometries=n,rows=r['surviving_states'],comparisons=sum(a['endpoint_tests']for a in slices),slices=slices)
(d/'aggregate.json').write_text(json.dumps(out,indent=2)+'\n')
print({k:out[k]for k in ('geometries','rows','comparisons')})
PY
date -u > "$dir/end.log"
