#!/bin/bash
set -euo pipefail
r="$1";start="$2";step="$3";stop="$4"
n=$(printf '%02d' "$r")
p=../rank127/state
source=../data19/first19.txt
for ((a=start;a<stop;a+=step)); do
 b=$((a+step)); if ((b>stop)); then b=$stop;fi
 base="rank$n-$a-$b"
 python3 - "$n" "$a" "$b" "$base" <<'PY'
import sys
from pathlib import Path
n,a,b,base=sys.argv[1:];a,b=map(int,(a,b))
ids=Path(f'rank{n}.ids').read_text().splitlines();assert 0<=a<b<=len(ids)
v='\n'.join(ids[a:b])+'\n';p=Path(base+'.ids')
if p.exists():assert p.read_text()==v
else:p.write_text(v)
PY
 if [ -s "$base.trace.zst" ] && [ -f "$base.emit31.exit" ];then
  grep -qx '0 0' "$base.emit31.exit";continue
 fi
 cap=$((r+3)); [ "$cap" -le 8 ] || cap=8
 echo "BEGIN $base $(date -Iseconds)"
 set +e
 ./emitter "$p/chart" "$p/rows" 16 "$cap" "$base.ids" "$source" "$r" 2>"$base.emitter.log" | zstd -3 -T1 -q -o "$base.trace.zst.tmp"
 codes=("${PIPESTATUS[@]}")
 set -e
 printf '%s\n' "${codes[*]}" > "$base.emit31.exit"
 [ "${codes[*]}" = "0 0" ] || exit 2
 mv "$base.trace.zst.tmp" "$base.trace.zst"
 python3 - "$base" "$a" "$b" <<'PY'
import sys,json
from pathlib import Path
base,a,b=sys.argv[1:];a,b=map(int,(a,b));e=json.loads(Path(base+'.emitter.log').read_text().strip().splitlines()[-1]);assert e['cells']==b-a and e['failures']==0
PY
 echo "DONE $base $(date -Iseconds)"
done
