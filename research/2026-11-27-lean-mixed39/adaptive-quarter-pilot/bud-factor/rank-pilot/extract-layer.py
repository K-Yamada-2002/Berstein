"""Reconstruct cumulative accepted bands from the numerical residual
output of a fully completed layer. This is an untrusted input emitter;
the independent rank-aware checker must accept the resulting masks."""
from pathlib import Path
import sys,json
rows,residual,out,layer=Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]),int(sys.argv[4])
mon={17,30,32,33,36,41}
def tracked(i):
 g=i//419//2
 return g//42 in mon or g%42 in mon
def pairs(xs):
 a=list(map(int,xs));assert len(a)%2==0
 r=list(zip(a[::2],a[1::2]))
 assert all(0<=x<y<=208 for x,y in r) and all(r[i][1]<r[i+1][0]for i in range(len(r)-1))
 return r
def subtract(r,d):
 out=[];pos=0
 for a,b in r:
  while pos<len(d) and d[pos][0]<b:
   l,h=d[pos];assert a<=l<h<=b
   if a<l:out.append((a,l))
   a=h;pos+=1
  if a<b:out.append((a,b))
 assert pos==len(d)
 return out
r1={};rnext={}
with residual.open()as f:
 for l in f:
  a=l.split()
  if not a:continue
  if int(a[0])==layer:
   i=int(a[1]);assert i not in r1 and tracked(i);r1[i]=pairs(a[2:])
  if int(a[0])==layer+1:
   i=int(a[1]);assert i not in rnext and tracked(i);rnext[i]=pairs(a[2:])
original_count=0;earned_count=0;tracked_rows=0;missing=sum(b-a for v in r1.values()for a,b in v)
with rows.open()as f,out.open('w')as o:
 for i,l in enumerate(f):
  if not tracked(i):o.write('\n');continue
  src=pairs(l.split())
  if src:
   tracked_rows+=1;original_count+=sum(b-a for a,b in src)
  earned=subtract(src,r1.get(i,[]));earned_count+=sum(b-a for a,b in earned)
  o.write(' '.join(f'{a} {b}'for a,b in earned)+'\n')
assert i+1==1478232 and original_count==71423449 and tracked_rows==392184
assert earned_count+missing==original_count
print(json.dumps(dict(layer=layer,tracked_rows=tracked_rows,original_atoms=original_count,earned_atoms=earned_count,missing_atoms=missing,missing_rows=len(r1),newly_complete_next=len(set(r1)-set(rnext)))))
if len(sys.argv)>5:
 Path(sys.argv[5]).write_text(''.join(f'{i}\n'for i in sorted(set(r1)-set(rnext))))
