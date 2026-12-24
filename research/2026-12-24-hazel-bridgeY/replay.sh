#!/usr/bin/env bash
set -euo pipefail
export BERSTEIN_REPO=$(realpath "$1")
here=$(dirname "$(realpath "$0")")
out=$(realpath -m "$2")
test ! -e "$out";mkdir -p "$out/P"
export P_BASE="$out/P" X_CONFIG="$here/receipts/X.json" Y_CONFIG="$here/receipts/Y.json"
p="$BERSTEIN_REPO/research/2026-12-24-hazel-ratio-support"
xz -dc "$p/chart.xz" > "$P_BASE/chart"
cp "$p"/{shape.mask,geometry.mask,state-map.json} "$P_BASE/"
cp "$here"/source/* "$out/"
cd "$out"
python3 -B build_bridge.py > bridge.json
python3 -B shape_mask.py out 16 6 > out/shape-summary.json
python3 - "$P_BASE/shape.mask" out/shape.mask out/changed-shapes.json <<'PY'
from pathlib import Path
import sys,json
a,b,c=map(Path,sys.argv[1:]);old=a.read_text().split()[2:];new=b.read_text().split()[2:]
z=[];changed=[]
for i,(x,y)in enumerate(zip(old,new)):
 m=''.join('1'if '1'in(s,t)else'0'for s,t in zip(x,y));z.append(m)
 if m!=x:changed.append((i,x,m))
z+=new[len(old):];assert not changed;b.write_text(f'{len(z)} 16\n'+'\n'.join(z)+'\n');c.write_text(json.dumps(changed,indent=2))
PY
python3 -B build_Y_bridge.py > bridgeY.json
python3 -B shape_mask.py outY 16 6 > outY/shape-summary.json
python3 - out/shape.mask outY/shape.mask outY/changed-shapes.json <<'PY'
from pathlib import Path
import sys,json
a,b,c=map(Path,sys.argv[1:]);old=a.read_text().split()[2:];new=b.read_text().split()[2:]
z=[];changed=[]
for i,(x,y)in enumerate(zip(old,new)):
 m=''.join('1'if '1'in(s,t)else'0'for s,t in zip(x,y));z.append(m)
 if m!=x:changed.append((i,x,m))
z+=new[len(old):];assert not changed;b.write_text(f'{len(z)} 16\n'+'\n'.join(z)+'\n');c.write_text(json.dumps(changed,indent=2))
PY
python3 -B audit_shape_Y.py outY/chart outY/shape.mask outY/state-map.json > outY/shape-audit.json
B=$(python3 -c 'import os,json;print(",".join(json.load(open(os.environ["Y_CONFIG"]))["bans"]))')
python3 -B -S "$BERSTEIN_REPO/research/2026-12-04-finite-guard/finite-guard.py" 26949/6250 24 111111/1231 "$B" > outY/guard-python.json
node "$BERSTEIN_REPO/research/2026-12-04-finite-guard/check-directed.mjs" 26949/6250 24 111111/1231 "$B" > outY/guard-node.json
cmp bridgeY.json "$here/receipts/bridgeY.json"
for n in chart geometry.mask shape.mask state-map.json root-bindings.json changed-shapes.json shape-summary.json shape-audit.json guard-python.json guard-node.json;do cmp "outY/$n" "$here/receipts/$n";done
# Reconstitute exact fixed wanted row table of the previous P checkpoint.
cat "$here"/inputs/wanted.rows.xz.* > wanted.rows.xz
test "$(sha256sum wanted.rows.xz|cut -d' ' -f1)" = "$(cat "$here/inputs/wanted-xz.sha")"
xz -dc wanted.rows.xz > wanted.rows
g++ -O3 -std=c++17 local-check-original.cpp -o check
export HAZEL_GEOMETRY_MASK="$P_BASE/geometry.mask" WAVE_SHAPE_MASK="$P_BASE/shape.mask"
./check "$P_BASE/chart" wanted.rows 16 8 < "$here/inputs/initial-missing.txt" | awk '{print $1,$2,$3}' > probe-P.txt
for suffix in '' Y; do
 if test -z "$suffix";then N=57;else N=58;fi
 python3 -B transport_rows_any.py "out$suffix" "$P_BASE/chart" wanted.rows "probe$suffix" > "probe$suffix-summary.json"
 python3 -B remap_text_any.py --old-n 53 --new-n "$N" < "$here/inputs/initial-missing.txt" > "missing$suffix.txt"
 python3 - "$N" "probe$suffix/rows" "probe$suffix/oldonly.rows" <<'PY'
import sys
N=int(sys.argv[1]);W=419
with open(sys.argv[2])as f,open(sys.argv[3],'w')as g:
 for i,line in enumerate(f):
  a,b=divmod(i//W//2,N)
  g.write(line if a<53 and b<53 else '\n')
PY
 export HAZEL_GEOMETRY_MASK="$PWD/out$suffix/geometry.mask" WAVE_SHAPE_MASK="$PWD/out$suffix/shape.mask"
 ./check "out$suffix/chart" "probe$suffix/oldonly.rows" 16 8 < "missing$suffix.txt" | awk '{print $1,$2,$3}' > "probe-oldonly$suffix.txt"
 ./check "out$suffix/chart" "probe$suffix/rows" 16 8 < "missing$suffix.txt" | awk '{print $1,$2,$3}' > "probe-withnew$suffix.txt"
done
for n in P oldonly withnew oldonlyY withnewY;do cmp "probe-$n.txt" "$here/receipts/probe-$n.txt";done
echo 'All Y58 static checks and five matched independent original-kernel probe arrays identical.'
