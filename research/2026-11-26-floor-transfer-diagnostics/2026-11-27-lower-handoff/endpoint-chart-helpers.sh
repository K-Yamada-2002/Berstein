# Diagnostic candidates only. Apply after lower-helpers.sh and golden-chart-helpers.sh.
set -euo pipefail
mkdir -p source
cat > stage-endpoint.sh <<'END_ENDPOINT_FILE'
#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
case "${1:?need chart name}" in
  chart-410) bans=131,2312,2313,2132,3132; floor=4.1; cap=41/10; top=4.17184; roots=11/11,12/21,12/22,12/23,133/21 ;;
  chart-41721) bans=131,32312,21323,31322,22313,31323,32313,313211,112313,313212,212313,33132,23133; floor=4.1721; cap=2081/500; top=4.209; roots=11/11,12/2311,12/232,12/233,133/22,133/2311,133/232,133/233 ;;
  chart-4209) bans=1313,3131,2131,1312,1113111,2113111,1113112,2313,3132; floor=4.209; cap=4209/1000; top=4.23353; roots=11/11 ;;
  *) exit 2 ;;
esac
mkdir -p "$1"
cd "$1"
S=../source
ln -sf ../incremental-search.cpp incremental-search.cpp
python3 - "$roots" <<'PY'
from pathlib import Path
import sys
t=Path('../source/generate.py').read_text()
pairs=[tuple(x.split('/')) for x in sys.argv[1].split(',')]
assert "('1221','1332')]" in t
t=t.replace("('1221','1332')]", "('1221','1332'),"+",".join(map(repr,pairs))+"]")
Path('generate-root.py').write_text(t)
PY
for p in ${roots//,/ }; do node "$S/guard-raw-general.mjs" "$bans" "${p%/*}" "${p#*/}" 7 "$cap"; done >raw-guard.log
node "$S/pad-dfa.mjs" "$bans" >padding.log
python3 generate-root.py base "$bans" --memory 2 --depth 4 --spine 10 --width 140 --pitch 51/50 --shape-steps 10 >prep.log
python3 "$S/bands-atomic.py" base atomic >>prep.log
python3 "$S/add-balanced.py" atomic candidate 3/2 >>prep.log
python3 "$S/compact-ratios.py" candidate
python3 "$S/audit-complete-semantics.py" candidate.dat candidate.json >semantics.log
sha256sum candidate.dat candidate.dat.ratio-grid >>prep.log
printf 'ROOTS=%s\nFLOOR=%s\nTOP=%s\n' "$roots" "$floor" "$top" >bounds.txt
END_ENDPOINT_FILE
cat > screen-endpoint.sh <<'END_ENDPOINT_FILE'
#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/$1"
source bounds.txt
python3 -c '_,s,_,l,h,t,*_=open("candidate.dat").readline().split(); open("all-unverified.bin","wb").write(bytes([1])*(int(s)**2*(int(h)-int(l)+1)*int(t)))'
for d in 3 4 5; do
 BIND_ROOTS="$ROOTS" BIND_EXACT_RANGE="$FLOOR,$TOP" python3 ../source/bind-extra-roots.py candidate all-unverified.bin seven "$d" "optimistic-$d.json" | tee "optimistic-$d.log"
done
rm all-unverified.bin
END_ENDPOINT_FILE
cat > source/pad-dfa.mjs <<'END_ENDPOINT_FILE'
import assert from 'node:assert/strict';
const bans=process.argv[2].split(','), rev=w=>[...w].reverse().join(''),A='123',d=Math.max(...bans.map(w=>w.length));
assert(bans.every(w=>bans.includes(rev(w))&&w.includes('3')));
const good=w=>bans.every(b=>!w.includes(b));
const P=[...new Set(bans.flatMap(w=>Array.from({length:w.length},(_,i)=>w.slice(0,i))))].sort((a,b)=>b.length-a.length);
const ctx=w=>P.find(a=>w.endsWith(a)), goal=ctx('2'.repeat(d));
const states=[''];for(const s of states)for(const a of A)if(good(s+a)&&!states.includes(ctx(s+a)))states.push(ctx(s+a));
const table={};for(const s of states){
 const q=[[s,'']],seen=new Set([s]);let done=false;
 for(const [u,w] of q){if(u===goal){table[s]=w;done=true;break;}
  for(const a of '213')if(good(u+a)){const v=ctx(u+a);if(!seen.has(v)){seen.add(v);q.push([v,w+a]);}}
 }assert(done,s);
}
let checks=0;
for(const s of states)for(const t of states){assert(good(s+table[s]+'2'.repeat(d)+rev(table[t])+rev(t)));checks++;}
console.log(JSON.stringify({bans,goal,separator:d,stateCount:states.length,checkedPairs:checks,maxPad:Math.max(...Object.values(table).map(w=>w.length)),table},null,2));
END_ENDPOINT_FILE
cat > source/bridge-controls.py <<'END_ENDPOINT_FILE'
from fractions import Fraction as Q
import json
B=Q(1,3),Q(3,4)
def fold(w,z):
 for c in w[::-1]:z=1/(int(c)+z)
 return z
def bounds(w):return tuple(sorted(fold(w,z) for z in B))
for d in '12':
 assert B[0]<=min(fold(d,z) for z in B)<=max(fold(d,z)for z in B)<=B[1]
controls=[
 ('4.171988566210','4.171988567434','11211321232311','11231321113321'),
 ('4.171988674574','4.171988694012','1121131123221','1123121212123'),
 ('4.171989625198','4.171989846623','11211321233','11231321133'),
 ('4.171990069338','4.171990180008','12121113232','23123212211'),
 ('4.171990810270','4.171990813187','12121121132231','23121132111322'),
]
for lo,hi,a,b in controls:
 W=a[::-1]+'3'+b
 def test(i):
  L,R=bounds(W[:i][::-1]),bounds(W[i+1:])
  return tuple(int(W[i])+x+y for x,y in zip(L,R))
 v=test(len(a))
 u=max(test(i)[1]for i,x in enumerate(W) if x=='3' and i!=len(a))
 assert Q(lo)<v[0]<=v[1]<Q(hi) and max(Q(18,5),u)<min(v[0],Q('4.171207'))
 print(json.dumps(dict(window=[lo,hi],arms=[a,b],exact=list(map(str,v)),peak=str(u),height=list(map(float,v)),peak_decimal=float(u))))
END_ENDPOINT_FILE
cat > source/exact-410-point.py <<'END_ENDPOINT_FILE'
from fractions import Fraction as Q
def fold(w,z):
 a,b=z
 for c in w[::-1]:
  a+=int(c); k=a*a-11*b*b
  a,b=a/k,-b/k
 return a,b
bans='131,2312,2313,2132,3132'.split(',')
arms=[('12122','2311',(Q(-2,3),Q(1,3))),('2122','1111112221',(Q(-39,98),Q(30,98)))]
heights=[]
for p,w,x in arms:
 assert not any(b in p+w*3 for b in bans)
 assert fold(w,x)==x
 # The chosen fixed points are in (0,1), using rational brackets for sqrt(11).
 assert Q('3.3166')**2<11<Q('3.3167')**2
 assert 0<x[0]+x[1]*Q('3.3166')<x[0]+x[1]*Q('3.3167')<1
 heights.append(fold(p,x))
assert tuple(sum(c)for c in zip(*heights))==(Q(11,10),Q(0))
print([[str(c)for c in q]for q in heights])
END_ENDPOINT_FILE
