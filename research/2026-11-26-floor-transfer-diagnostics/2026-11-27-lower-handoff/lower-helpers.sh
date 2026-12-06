# Materialize lower-chart diagnostic helpers inside the reconstructed discovery scratch.
set -euo pipefail
mkdir -p source mixed-43775 postseven-441877
cat > source/guard-raw-general.mjs <<'LOWER_HELPER_EOF'
// Different replay: at each center expand the larger raw cylinder shape;
// reject by an explicit claimed cap, not by greedy maxima or a learned score.
import assert from "node:assert/strict";
const [rule,p,q,n,C]=process.argv.slice(2),ban=rule.split(','),R=Number(n);
const [T,D]=C.split('/').map(BigInt);
assert(R>=Math.max(...ban.map(x=>x.length)));
assert(ban.every(w=>ban.includes(w.split('').reverse().join(''))));
const bad=w=>ban.some(p=>w.includes(p));
const rev=p=>p.split('').reverse().join('');
const S=['1','2','3'];
const cf=(p,f)=>[...p].reduceRight(([n,d],i)=>[d,n+BigInt(i)*d],f);
const ord=([a,b],[c,d])=>a*d-c*b;
const I=[[1n,4n],[4n,5n]];
for(const d of S)for(const f of I){
 const u=cf(d,f);assert(ord(u,I[0])>=0n&&ord(u,I[1])<=0n);
}
const cache=new Map(),hi=w=>{
 let r=cache.get(w);
 if(!r){const f=I.map(z=>cf(w,z));r=ord(f[0],f[1])>0n?f[0]:f[1];cache.set(w,r);}
 return r;
};
const safe=(p,q)=>{
 const [a,b]=hi(p),[c,d]=hi(q);
 return D*(3n*b*d+a*d+b*c)<=T*b*d;
};
const U=I[1]; // universal one-arm enclosure, no 313 assumption
const nearSafe=z=>{
 const [a,b]=hi(z),[c,d]=U;
 return D*(3n*b*d+a*d+b*c)<=T*b*d;
};
let nodes=0,tested=0;
function global(p,q){
 nodes++;
 if(safe(p,q))return;
 if(p.length===R&&q.length===R)throw Error('unsafe background '+p+' '+q);
 const left=p.length<=q.length;
 for(const i of S){
  const u=left?p+i:p,v=left?q:q+i;
  if(!bad(rev(u)+'3'+v))global(u,v);
 }
}
global('','');
function armLegal(core,w){
 const z=core.slice(-(Math.max(...ban.map(w=>w.length))-1));
 return !bad(z+w);
}
const capCore=(l,r,armL,armR)=>{
 const visit=(u,v)=>{
  nodes++;
  if(safe(l+u,r+v))return;
  if(u.length===R&&v.length===R)throw Error('unsafe rooted '+[l,r,u,v]);
  if(l.length+u.length<=r.length+v.length&&u.length<R||v.length===R){
   for(const d of S)if(armLegal(armL,u+d))visit(u+d,v);
  }else for(const d of S)if(armLegal(armR,v+d))visit(u,v+d);
 };
 tested++;visit('','');
};
const W=rev(p)+'3'+q;
for(let i=0;i<W.length;i++)if(W[i]==='3'&&i!==p.length) capCore(rev(W.slice(0,i)),W.slice(i+1),p,q);
for(const [l,r] of [[p,q],[q,p]]){
 const X=rev(l)+'3'+r;
 function near(z,a=''){
  nodes++;
  if(nearSafe(z))return;
  if(armLegal(l,rev(z)+'3')) capCore(z+X,'',r,l+rev(z)+'3');
  if(z.length+1<R)for(const d of S)if(!bad('3'+z+d))near(z+d);
 }
 near('');
}
console.log({rule,root:[p,q],rawRadius:R,rationalBound:C,nodes,tested});
LOWER_HELPER_EOF
cat > source/bind-extra-roots.py <<'LOWER_HELPER_EOF'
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
upper_cuts=[b for a,b in cuts]
cur=set()
for L,R in outer:
 for a,b in itertools.product(words(L),words(R)):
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
LOWER_HELPER_EOF
cat > mixed-43775/mixed-finite.mjs <<'LOWER_HELPER_EOF'
import assert from 'node:assert/strict';
const bans=['1313','3131','21312'],J=[[5n,19n],[19n,24n]],A='123',rev=x=>[...x].reverse().join('');
const good=w=>bans.every(b=>!w.includes(b)),Q=(a,b=1n)=>[a,b], cmp=([a,b],[c,d])=>a*d-b*c;
const F=(w,x)=>[...w].reduceRight(([a,b],d)=>[b,a+BigInt(d)*b],x);
const iv=(w,j)=>j.map(x=>F(w,x)).sort((a,b)=>cmp(a,b)<0n?-1:1);
const S=([a,b],[c,d])=>Q(3n*b*d+a*d+b*c,b*d);
const G=[Q(43952n,10000n),Q(43959n,10000n)];
let explored=0,max=0;
const visit=(l,r)=>{
 explored++;
 max=Math.max(max,Math.min(l.length,r.length));
 const a=iv(l,J),b=iv(r,J);
 if(cmp(S(a[0],b[0]),G[1])>0n||cmp(S(a[1],b[1]),G[0])<0n)return;
 assert(l.length!==8||r.length!==8,'unexcluded depth-eight pair');
 const side=l.length<=r.length;
 for(const d of A){const x=side?l+d:l,y=side?r:r+d;
 if(good(side?x:y))visit(x,y);}
};
visit('12','12');
const p='111232',q='133112',B=[Q(1n,3n),Q(3n,4n)];
for(const d of '12')for(const z of B){const e=F(d,z);assert(cmp(e,B[0])>=0n&&cmp(e,B[1])<=0n);}
for(const x of [p,q]){
 assert(good(x));
 // Every new forbidden occurrence would start within four digits of the cut,
 // would have length at most five and would include a 3 from the known prefix.
 let t=[''];for(let i=0;i<4;i++)t=t.flatMap(w=>[w+'1',w+'2']);
 assert(t.every(w=>good(x+w)));
}
const a=iv(p,B),b=iv(q,B),lo=S(a[0],b[0]),hi=S(a[1],b[1]);
assert(cmp(lo,G[0])>0n&&cmp(hi,G[1])<0n);
const pad=w=>w.endsWith('2131')?'1':'';
let suffixes=[''];for(let j=0;j<4;j++)suffixes=suffixes.concat(suffixes.filter(x=>x.length===j).flatMap(w=>[...A].map(d=>w+d).filter(good)));
for(const x of suffixes)for(const y of suffixes)assert(good(x+pad(x)+'22222'+rev(pad(y))+rev(y)));
console.log(JSON.stringify({model_gap:'[4.3952,4.3959]',explored,max_depth:max,windowed_graft:[p,q],marked_H:[lo,hi].map(v=>v.join('/')),pad_context_pairs:suffixes.length**2}));
LOWER_HELPER_EOF
cat > mixed-43775/exact-join.py <<'LOWER_HELPER_EOF'
from fractions import Fraction as F
from pathlib import Path
import sys,json
floor,top=map(F,sys.argv[1:3]);old=top
M=[(F(r[0]),F(r[1]),r) for f in sys.argv[4:] for r in json.loads(Path(f).read_text())]
chain=[]
while top>floor:
 fits=[(l,h,r) for l,h,r in M if l<top<=h]
 if not fits:raise SystemExit(f'first break at {top} = {float(top):.14f}, joined {len(chain)}')
 l,h,r=min(fits,key=lambda x:(x[0],-x[1]));chain.append(r);top=l
assert top==floor
Path(sys.argv[3]).write_text(json.dumps(dict(upper=str(old),guard_floor=str(floor),chain=chain),indent=2)+'\n')
print(len(chain))
LOWER_HELPER_EOF
cat > mixed-43775/audit-grafts-mixed.mjs <<'LOWER_HELPER_EOF'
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
let previous=q(B.upper);
assert(cmp(previous,q('441877/100000'))===0n);
const lo=q(B.guard_floor); assert(cmp(lo,q('1751/400'))===0n);
for(const [x,y,a,b,g,k,w,index,end=w] of rows){
 assert([[a,b],[b,a]].some(([a,b])=>[['12','12'],['11','132'],['11','133']].some(([u,v])=>a.startsWith(u)&&b.startsWith(v))));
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
LOWER_HELPER_EOF
cat > stage-new.sh <<'LOWER_HELPER_EOF'
#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
dest=$1
cd "$dest"
src=../source
ln -sf ../incremental-search.cpp incremental-search.cpp
if [[ $dest = mixed-43775 ]]; then
  bans=1313,3131,21312
  sed "s/('1221','1332')]/('1221','1332'),('12','12'),('11','132'),('11','133')]/" "$src/generate.py" >generate-root.py
  for p in '12 12' '11 132' '11 133'; do set -- $p; node "$src/guard-raw-general.mjs" "$bans" "$1" "$2" 8 1751/400; done >raw-guard.log
elif [[ $dest = postseven-441877 ]]; then
  bans=313,12131,13121
  sed "s/('1221','1332')]/('1221','1332'),('12','12')]/" "$src/generate.py" >generate-root.py
  node "$src/guard-raw-rational.mjs" "$bans" 12 12 9 441877/100000 >raw-guard.log
else
  exit 2
fi
python3 generate-root.py base "$bans" --memory 2 --depth 4 --spine 10 --width 140 --pitch 51/50 --shape-steps 10 >prep.log
python3 "$src/bands-atomic.py" base atomic >>prep.log
python3 "$src/add-balanced.py" atomic candidate 3/2 >>prep.log
python3 "$src/compact-ratios.py" candidate
python3 "$src/audit-complete-semantics.py" candidate.dat candidate.json >semantics.log
sha256sum candidate.dat candidate.dat.ratio-grid >>prep.log
LOWER_HELPER_EOF
