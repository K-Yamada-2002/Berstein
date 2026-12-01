"""Exact minimum-weight chain of overlapping bands via a range-minimum tree."""
from bisect import bisect_left
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import sys,json
R,M,lo,hi,policy,out=sys.argv[1:]
lo,hi=F(lo),F(hi)
by=defaultdict(list)
for x in json.load(open(R)):
 a,b=F(x[0]),F(x[1])
 if a<hi and lo<b:by[min(hi,b)].append((a,x))
C=sorted({lo,hi}|set(by));N=1
while N<len(C):N*=2
INF=(10**18,10**18,-1)
tree=[INF]*(2*N);prev={}
def upd(i,k):
 i+=N;tree[i]=k
 while i>1:i//=2;tree[i]=min(tree[2*i],tree[2*i+1])
def query(i,j):
 i+=N;j+=N;k=INF
 while i<j:
  if i%2:k=min(k,tree[i]);i+=1
  if j%2:j-=1;k=min(k,tree[j])
  i//=2;j//=2
 return k
upd(0,(0,0,0))
for k,y in enumerate(C[1:],1):
 u=INF; back=None
 for x,r in by[y]:
  p=bisect_left(C,x);d,h,ix=query(p,k)
  if ix<0:continue
  n=r[8]-r[6]+1
  w=dict(cheap=n,greedy=1,balanced=n+abs(r[5])//5,central=n+abs(r[5])//2)[policy]
  v=d+w,h+1,k
  if v<u:u=v;back=(ix,r)
 if back is not None:upd(k,u);prev[k]=back
k=len(C)-1
if k not in prev:
 print(json.dumps(dict(ok=False,front=str(C[max(prev,default=0)]),target=str(hi))));sys.exit(3)
chain=[];c,k0,i=query(k,k+1)
while k:
 k,r=prev[k];chain.append(r)
chain.reverse()
for row in chain:
 row[0]=str(max(lo,F(row[0])));row[1]=str(min(hi,F(row[1])))
P=Path(M).read_bytes();done=bytearray(len(P))
for r in chain:
 for i in range(r[7],r[7]+r[8]-r[6]+1):
  assert P[i];done[i]=1
Path(out+'.bin').write_bytes(done)
Path(out+'.json').write_text(json.dumps(chain,indent=2)+'\n')
print(json.dumps(dict(ok=True,rows=k0,atoms=done.count(1),policy=policy,max_bin=max(abs(x[5])for x in chain))))
