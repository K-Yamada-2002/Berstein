# Supplemental guarded charts, not certificates. Apply after lower-helpers.sh in reconstructed scratch.
set -euo pipefail
mkdir -p source
cat > stage-golden.sh <<'END_GOLDEN_FILE'
#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
case "${1:?need chart name}" in
  chart-435126) bans=1313,3131,21312,1113121,1213111; floor=4.35126; cap=217563/50000; top=4.3775; roots=11/12,11/133; pad=2131 ;;
  chart-423353) bans=1313,3131,2131,1312,1113111; floor=4.23353; cap=423353/100000; top=4.35126; roots=11/11,11/12; pad=131 ;;
  *) exit 2 ;;
esac
mkdir -p "$1"
cd "$1"
S=../source
ln -sf ../incremental-search.cpp incremental-search.cpp
sed "s/('1221','1332')]/('1221','1332'),('11','11'),('11','12'),('11','132'),('11','133')]/" "$S/generate.py" >generate-root.py
for p in ${roots//,/ } 11/132; do node "$S/guard-raw-general.mjs" "$bans" "${p%/*}" "${p#*/}" 7 "$cap"; done >raw-guard.log
python3 generate-root.py base "$bans" --memory 2 --depth 4 --spine 10 --width 140 --pitch 51/50 --shape-steps 10 >prep.log
python3 "$S/bands-atomic.py" base atomic >>prep.log
python3 "$S/add-balanced.py" atomic candidate 3/2 >>prep.log
python3 "$S/compact-ratios.py" candidate
python3 "$S/audit-complete-semantics.py" candidate.dat candidate.json >semantics.log
sha256sum candidate.dat candidate.dat.ratio-grid >>prep.log
python3 -c '_,s,_,l,h,t,*_=open("candidate.dat").readline().split(); open("all-unverified.bin","wb").write(bytes([1])*(int(s)**2*(int(h)-int(l)+1)*int(t)))'
for d in 3 4 5; do BIND_ROOTS="$roots" BIND_EXACT_RANGE="$floor,$top" python3 "$S/bind-extra-roots.py" candidate all-unverified.bin seven "$d" "optimistic-$d.json" >"optimistic-$d.log"; done
node "$S/check-join-pad.mjs" "$bans" "$pad" >padding.log
rm all-unverified.bin
END_GOLDEN_FILE
cat > source/check-join-pad.mjs <<'END_GOLDEN_FILE'
import assert from 'node:assert/strict';
const [lang,at]=process.argv.slice(2), ban=lang.split(','),reverse=x=>[...x].reverse().join('');
const good=w=>ban.every(x=>!w.includes(x)), depth=Math.max(...ban.map(w=>w.length))-1;
assert(ban.every(x=>ban.includes(reverse(x))&&x.includes('3')));
let back=[''];for(let i=0;i<depth;i++)back=back.flatMap(w=>[...'123'].map(d=>w+d).filter(good));
const pad=w=>w.endsWith(at)?'1':'';
for(const x of back)for(const y of back)
 assert(good(x+pad(x)+'2'.repeat(depth+1)+reverse(pad(y))+reverse(y)));
console.log(JSON.stringify({lang,at,depth,contexts:back.length,pairs:back.length**2,separator:depth+1}));
END_GOLDEN_FILE
cat > source/bind-narrow.py <<'END_GOLDEN_FILE'
"""Census of physically attachable rows. Partial donor masks are diagnostic."""
from roots import read,cfmat
from fractions import Fraction as F
from functools import cache
import sys, bisect,itertools,json,os
from pathlib import Path
name,mask,mode,deep=sys.argv[1:5];deep=int(deep)
m,lo,hi,bands,cuts,rows=read(name);n=len(rows);B=hi-lo+1;nt=len(bands)
raw=Path(mask).read_bytes();assert len(raw)==n*n*B*nt
bad=m['forbidden'];P={w[:k] for w in bad for k in range(len(w))}
keylist={tuple(k):i for i,k in enumerate(m['geometry'])};memory=len(m['geometry'][0][-1])
def key(s):return max((p for p in P if s.endswith(p)),key=len),len(s)%2,s[-memory:]
def cfw(w,A):
 a,b,c,d=cfmat(w);return sorted((a*x+b)/(c*x+d) for x in A)
def valid(w):return all(f not in w for f in bad)
@cache
def physical(w):
 i=keylist.get(key(w))
 if i is None:return None
 r,X,Y=rows[i];a,b,c,d=cfmat(w)
 if not r[0]<=F(c,d)<=r[1]:return None
 return i,cfw(w,X),cfw(w,Y),(1/(c*X[1]+d)**2,1/(c*X[0]+d)**2)
def words(w):
 all=[w]
 for a in all:
  if len(a)>=len(w)+deep:continue
  all.extend(a+d for d in '123' if valid(a+d))
 return all
J=(F(5,19),F(19,24))
if mode=='golden':
 outer=[('1111111','1111111')];low,top,high=map(F,('4.235975','4.236318','4.236318'))
else:
 outerwords=[''.join(w) for w in itertools.product('123',repeat=4)]
 H=[(w,*cfw(w,J)) for w in outerwords if valid(w)]
 low,top,high=map(F,('4.46467619','4.468395306','4.4685') if mode=='five' else ('4.44537','4.468395306','4.4685') if mode=='seven' else ('4.4577','4.4582','4.45925') if mode=='seven-focus' else ('4.45827','4.4583','4.45832') if mode=='seven-narrow' else ('4.468395306','4.47197','4.472135955'))
 if os.environ.get('BIND_EXACT_RANGE'):
  low,high=map(F,os.environ['BIND_EXACT_RANGE'].split(','));top=high
 outer=[(u,v) for (u,a,b),(v,c,d) in itertools.product(H,H) if u<=v and 3+a+c<=high and 3+b+d>=low]
if os.environ.get("BIND_ROOTS"):
 outer=[tuple(pair.split("/")) for pair in os.environ["BIND_ROOTS"].split(",")]
@cache
def raw_box(w):return cfw(w,J)
def filter_pairs(L,R):
 groups={}
 for b in words(R):
  x,y=raw_box(b);groups.setdefault(len(b),[]).append((x,y,b))
 for k,group in groups.items():
  group.sort()
  lowends=[a for a,b,w in group];highends=[b for a,b,w in group]
  assert highends==sorted(highends)
  groups[k]=(group,lowends,highends)
 for a in words(L):
  x,y=raw_box(a)
  for group,lowends,highends in groups.values():
   p=bisect.bisect_left(highends,low-3-y)
   q=bisect.bisect_right(lowends,high-3-x)
   for i in range(p,q):yield a,group[i][2]
upper_cuts=[b for a,b in cuts]
cur=set()
for L,R in outer:
 for a,b in filter_pairs(L,R):
  if L==R and a>b:continue
  u,v=physical(a),physical(b)
  if u is None or v is None:continue
  i,x,y,s=u;j,z,w,t=v;g=i*n+j
  X=[3+p+q for p,q in zip(x,z)];Y=[3+p+q for p,q in zip(y,w)]
  if X[0]>high or Y[1]<low:continue
  r,t=(F(1),F(1)) if a==b else (t[0]/s[1],t[1]/s[0])
  k=bisect.bisect_right(upper_cuts,r)-1
  bins=[k]
  if k>=1 and r==t==cuts[k][0]==cuts[k][1]:bins.append(k-1)
  for k in bins:
   if not 0<=k<B or t>cuts[k+1][0]:continue
   p=(g*B+k)*nt
   e=0
   while e<nt:
    if not raw[p+e]:
     e+=1;continue
    f=e
    while f+1<nt and raw[p+f+1] and bands[f][1]==bands[f+1][0]:f+=1
    h,l=bands[e][0],bands[f][1]
    A=X[1]*(1-h)+Y[1]*h;Z=X[0]*(1-l)+Y[0]*l
    if A<Z and A<=high and Z>=low:cur.add((max(A,low),min(Z,high),a,b,g,k+lo,e,p+e,f))
    e=f+1

components=[]
for piece in sorted(cur):
 a,b,*_=piece
 if components and a<=components[-1][1]:components[-1][1]=max(b,components[-1][1])
 else:components.append([a,b])
rank=sorted(components,key=lambda x:x[1]-x[0],reverse=True)
print(json.dumps(dict(mode=mode,deep=deep,pieces=len(cur),components=len(components),largest=[[float(a),float(b)]for a,b in rank[:10]],touch=[[float(a),float(b)] for a,b in rank if a<=top<=b])))
if len(sys.argv)>5:
 Path(sys.argv[5]).write_text(json.dumps([[str(a),str(b),*p]for a,b,*p in sorted(cur)],indent=2)+'\n')
END_GOLDEN_FILE
cat > source/audit-root-families.mjs <<'END_GOLDEN_FILE'
import fs from "node:fs";
import assert from "node:assert/strict";
const [data,meta,mask,chain]=process.argv.slice(2),S=JSON.parse(fs.readFileSync(meta)),B=JSON.parse(fs.readFileSync(chain)),rows=B.chain;
const A=fs.readFileSync(mask),Z=fs.readFileSync(data,"utf8").trim().split(/\s+/),D=2n**48n;
assert(Z.shift()==="FREIMAN_DYADIC_GRAPH_V1");
let pos=0;
const b=()=>BigInt(Z[pos++]), i=()=>Number(b()), qt=()=>[b(),D], box=()=>[qt(),qt()];
const n=i(),e=i(),L=i(),H=i(),t=i(),P=i();i();
assert(t===32&&A.length===n*n*(H-L+1)*t);
const bands=Array.from({length:t},box);pos+=3*P;
const grid=Array.from({length:H-L+2},box),geometry=[];
for(let s=0;s<n;s++){
 box();const parity=i(),r=box(),anc=i(),rlen=i(),tails=Array.from({length:rlen},box);
 assert(i()===s);i();i();box();box();box();
 const a=i(),z=i();assert(a===anc);geometry.push({parity,r,x:tails[a],y:tails[z]});
 for(let k=1;k<e;k++){if(i()<0)continue;pos+=10;}
}
assert(pos===Z.length);
const q=(s)=>{const [a,b]=s.split("/");return [BigInt(a),b?BigInt(b):1n];};
const add=([a,b],[c,d])=>[a*d+b*c,b*d];
const sub=([a,b],[c,d])=>[a*d-b*c,b*d];
const mul=([a,b],[c,d])=>[a*c,b*d];
const div=([a,b],[c,d])=>[a*d,b*c];
const sq=x=>mul(x,x),cmp=([a,b],[c,d])=>a*d-b*c;
const inside=(p,[l,r])=>cmp(p,l)>=0n&&cmp(p,r)<=0n;
const rev=w=>[...w].reverse().join('');
const order=(x,y)=>cmp(x,y)<0n?-1:cmp(x,y)>0n?1:0;
const evalCF=(w,x)=>[...w].reduceRight(([a,b],d)=>[b,a+BigInt(d)*b],x);
const cfmat=w=>[...w].reduceRight(([a,b,c,d],x)=>[c,d,a+BigInt(x)*c,b+BigInt(x)*d],[1n,0n,0n,1n]);
const suffixes=[...new Set(S.forbidden.flatMap(x=>Array.from({length:x.length},(_,i)=>x.slice(0,i))))].sort((a,b)=>b.length-a.length);
const key=w=>[suffixes.find(k=>w.endsWith(k)),w.length%2,w.slice(-2)];
const mix=(a,b,t)=>add(mul(a,sub([1n,1n],t)),mul(b,t));
const legal=w=>!S.forbidden.some(x=>w.includes(x));
function side(w,index){
 const v=geometry[index];assert(JSON.stringify(key(w))===JSON.stringify(S.geometry[index]));
 // These marked-root branch prefixes themselves are legal in this language.
 assert(legal(w));const [,,c,d]=cfmat(w);assert(inside([c,d],v.r));
 const Z=(X)=>X.map(x=>evalCF(w,x)).sort(order);
 const Q=v.x.map(x=>sq(add([d,1n],mul([c,1n],x)))).sort(order);
 return [Z(v.x),Z(v.y),Q];
}
const [floor,ceiling,rootSpec]=process.argv.slice(6);
const pairs=rootSpec.split(",").map(x=>x.split("/"));
let previous=q(B.upper);
assert(cmp(previous,q(ceiling))===0n);
const lo=q(B.guard_floor); assert(cmp(lo,q(floor))===0n);
for(const [x,y,a,b,g,k,w,index,end=w] of rows){
 assert([[a,b],[b,a]].some(([a,b])=>pairs.some(([u,v])=>a.startsWith(u)&&b.startsWith(v))));
 assert(index===(g*(H-L+1)+k-L)*t+w && 0<=w&&w<=end&&end<t);
 for(let j=w;j<=end;j++){
  assert(A[index+j-w]===1);
  if(j>w)assert(cmp(bands[j-1][1],bands[j][0])===0n);
 }
 const [al,ar,p]=side(a,Math.floor(g/n)),[bl,br,z]=side(b,g%n);
 const R=a===b?[[1n,1n],[1n,1n]]:[div(p[0],z[1]),div(p[1],z[0])];
 if(a===b)assert(Math.floor(g/n)===g%n);
 assert(cmp(R[0],grid[k-L][1])>=0n&&cmp(R[1],grid[k-L+1][0])<=0n,JSON.stringify({a,b,g,k}));
 const u=al.map((x,i)=>add([3n,1n],add(x,bl[i]))),v=ar.map((x,i)=>add([3n,1n],add(x,br[i])));
 const lower=mix(u[1],v[1],bands[w][0]),upper=mix(u[0],v[0],bands[end][1]);
 assert(cmp(lower,q(x))<=0n&&cmp(q(y),upper)<=0n&&cmp(q(x),previous)<0n&&cmp(previous,q(y))<=0n);
 assert(cmp(q(x),lo)>=0n);
 previous=q(x);
}
assert(rows.length>0&&cmp(previous,lo)===0n);
console.log(JSON.stringify({root_rows:rows.length,interval:[B.guard_floor,B.upper],exact:true,
 admissible_mask_bytes:A.length,pinned_old_overlap:true}));
END_GOLDEN_FILE
