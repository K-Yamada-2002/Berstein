"""Try an actual right-rewind donor after the proved fixed-right fiber hole.
Exact physical target interval, full chart menus and monitor rank budget,
strict integer weight increase, every possible ratio bin and cell.
Pointwise/local neighborhood only; no global source-box closure."""
from pathlib import Path
from fractions import Fraction as F
from bisect import bisect_left,bisect_right
from functools import lru_cache
from collections import defaultdict
from math import ceil,floor
from hashlib import sha256
import json,sys,time
Q=1<<40;D=208;N=42;W=419
p=Path('../rescache/state/chart')
assert sha256(p.read_bytes()).hexdigest()=='8ebf9c3df98756f5f58741be21344aa61a2c9217ef153b046f2f0f9d34a775fd'
S=p.read_text().splitlines();chart=[list(map(int,l.split()))for l in S[1:43]]
partial=list(map(int,S[44].split()));cuts=[F(int(x),Q)for x in S[43].split()[::64]];assert len(cuts)==W+1
P=Path('../obstruction-main');T=[F(x)-3 for x in json.load(open(P/'physical_binding.json'))['actual_physical_height_enclosure']]
orig=json.load(open('bad-context-physical-pair.json'))['pair'];roots=[orig['left']['root'],orig['right']['root']];words=[orig['left']['word'],orig['right']['word']]
prefixes=[('111111','1231')[r]for r in roots]
G=[(1,()),(32,())];idx={v:i for i,v in enumerate(G)};E={}
cores={17:('11312112',),21:('21311231',)}
for v,(i,live) in enumerate(G):
 for d,j in enumerate(chart[i][:3],1):
  if j<0:continue
  w=tuple(sorted({x[1:]for x in live+cores.get(i,())if x[0]==str(d)}))
  if ''in w:continue
  z=(j,w)
  if z not in idx:idx[z]=len(G);G.append(z)
  E[v,d]=idx[z]
assert len(G)==47 and len(E)==117
mask=list(map(int,Path('pair-live.plan').read_text().splitlines()[0].split()))
corepairs=[(17,'11312112'),(21,'21311231')]
def weight(v,d):
 return 1+30*(d==2 and G[v][0] in [4,5,6,15,16,17,24])
def follow(side,w):
 v=roots[side];mass=0
 for d in map(int,w):
  mass+=weight(v,d);v=E[v,d]
 return v,mass
old_mass=sum(follow(side,w)[1]for side,w in enumerate(words))
@lru_cache(None)
def allowance(v,i):
 cost=19
 for w in sorted(set(G[v][1]+cores.get(G[v][0],()))):
  if chart[i][int(w[0])-1]<0:continue
  j=i;run=0
  for d in map(int,w):
   if not mask[j]&(1<<d):break
   j=chart[j][d-1];assert j>=0;run+=1
  if run:
   found=False
   for s,c in corepairs:
    for k,z in enumerate(c):
     if (s==i or partial[s]==i)and w[:run]==c[k:]:found=True
     s=chart[s][int(z)-1];assert s>=0
   if not found:return 0
  cost=min(cost,run)
 return cost
def matrix(w):
 a,b,c,d=1,0,0,1
 for z in map(int,w):a,b,c,d=b,a+b*z,d,c+d*z
 return a,b,c,d
@lru_cache(None)
def ends(side,w,i):
 u=prefixes[side]+w;a,b,c,d=matrix(u)
 m0,m1,M0,M1=[F(x,Q)for x in chart[i][5:9]]
 f=lambda x:(a*x+b)/(c*x+d)
 L=tuple(sorted(f(x)for x in (m0,m1)));H=tuple(sorted(f(x)for x in (M0,M1)))
 if len(u)%2:L,H=H,L
 return L,H
source_t=F(json.load(open(P/'witness.json'))['witness']['normalized_height'])
assert (len(words[0])^len(words[1]))&1==1
s=1-source_t if len(words[0])%2 else source_t
X,Y=ends(0,words[0],20),ends(1,words[1],22)
T=[(1-s)*(X[0][0]+Y[0][0])+s*(X[1][0]+Y[1][0]),(1-s)*(X[0][1]+Y[0][1])+s*(X[1][1]+Y[1][1])]
def req(side0,side1):
 x,v,m=side0;y,w,n=side1
 if m+n<=old_mass:return []
 candidates=[]
 for i in (G[v][0],partial[G[v][0]]):
  if i<0:continue
  for j in (G[w][0],partial[G[w][0]]):
   if j<0:continue
   cost=min(allowance(v,i),allowance(w,j))
   if cost<=0:continue
   X,Y=ends(0,x,i),ends(1,y,j)
   lo,lh=X[0][0]+Y[0][0],X[0][1]+Y[0][1]
   hl,hi=X[1][0]+Y[1][0],X[1][1]+Y[1][1]
   if not lh<T[0]<=T[1]<hl:continue
   # Source physical widths; every true ratio enclosed.
   dx=(X[1][0]-X[0][1],X[1][1]-X[0][0]);dy=(Y[1][0]-Y[0][1],Y[1][1]-Y[0][0])
   assert min(dx)>0 and min(dy)>0
   r=(dy[0]/dx[1],dy[1]/dx[0])
   if r[0]<cuts[0] or r[1]>1/cuts[0]:continue
   # Irrespective of unknown endpoints, target fraction lies inside this
   # outward normalized interval in actual physical ascending orientation.
   B=( (T[0]-lh)/(hi-lo), (T[1]-lo)/(hl-lh) )
   assert 0<B[0]<=B[1]<1
   sx=len(x)%2;sy=len(y)%2;sign=sx^sy
   required=set()
   def add(a,b,rr,flip):
    l,h=rr
    if l>h:return
    k0=max(0,bisect_left(cuts,l)-1);k1=min(W-1,bisect_right(cuts,h)-1)
    z0,z1=(1-B[1],1-B[0])if flip else B
    for k in range(k0,k1+1):
     row=(2*(a*N+b)+sign)*W+k
     for z in range(max(0,ceil(D*z0)-1),min(D-1,floor(D*z1))+1):required.add((row,z))
   if r[0]<=1:add(i,j,(r[0],min(r[1],F(1))),sx)
   if r[1]>=1:add(j,i,(1/r[1],min(1/r[0],F(1))),sy)
   if required:candidates.append(dict(words=[x,y],chart=[i,j],live=[tuple(sorted(set(G[v][1]+cores.get(G[v][0],())))),tuple(sorted(set(G[w][1]+cores.get(G[w][0],()))))],mass=m+n,cost=cost,ratio=list(map(str,r)),normalized_ascending=list(map(str,B)),cells=sorted(required)))
 return candidates
kL,kR,K=map(int,sys.argv[1:4]);limit=int(sys.argv[4])if len(sys.argv)>4 else 500000
base=[words[0][:len(words[0])-kL],words[1][:len(words[1])-kR]]
root=[(w,*follow(i,w))for i,w in enumerate(base)]
seen=set();stack=[(*root,0)];C=[];nodes=pruned=0;bounded=False;start=time.monotonic()
while stack:
 X,Y,k=stack.pop();nodes+=1
 if nodes>limit:bounded=True;break
 # Canonical order: left may extend only while right is at its ancestor.
 x,v,m=X;y,w,n=Y
 if (x,y)in seen:continue
 seen.add((x,y))
 A,B=ends(0,x,G[v][0]),ends(1,y,G[w][0])
 if A[0][0]+B[0][0]>T[1]or A[1][1]+B[1][1]<T[0]:
  pruned+=1;continue
 C.extend(req(X,Y))
 if k==K:continue
 # Larger physical arm splits; also permit alternate order as a
 # separate deterministic pilot. This is not exhaustive candidate search.
 left=A[1][1]-A[0][0];right=B[1][1]-B[0][0]
 swap=left<right
 if swap:
  for d in (1,2,3):
   u=E.get((w,d))
   if u is not None:stack.append((X,(y+str(d),u,n+weight(w,d)),k+1))
 else:
  for d in (1,2,3):
   u=E.get((v,d))
   if u is not None:stack.append(((x+str(d),u,m+weight(v,d)),Y,k+1))
print('enumeration',nodes,pruned,len(C),bounded,time.monotonic()-start,file=sys.stderr,flush=True)
# All required rank cells loaded from old checked tables, no omitted bin.
R={};exec(Path('rank-query.py').read_text().split("if __name__=='__main__'")[0])
for c in C:
 for i,z in c['cells']:R[i,z]=ranks(i)[z]
# Pair plan has no unconditional deletion. Check rather than assume.
compulsory=set()
with Path('pair-live.plan').open()as f:
 for _ in range(5):next(f)
 for l in f:
  i,z,h,a,j=map(int,l.split())
  if j==-1:compulsory.add((i,z))
assert not compulsory
success=[];rankfree=0
for c in C:
 rc=[(i,z,R[i,z])for i,z in c['cells']]
 if all(r>0 for i,z,r in rc):rankfree+=1
 if not all(0<r<=c['cost'] for i,z,r in rc):continue
 c['cells']=rc
 c['additional_digits']=sum(len(w)-len(a)for w,a in zip(c['words'],base))
 c['right_changed']=not c['words'][1].startswith(words[1])
 success.append(c)
success.sort(key=lambda c:(c['additional_digits'],c['words'],c['chart']))
print(json.dumps(dict(rewind=[kL,kR],depth=K,limit=limit,old_weight=old_mass,nodes=nodes,pruned=pruned,bounded=bounded,eligible=len(C),rankfree=rankfree,successes=len(success),best=success[:20],
 scope='nonexhaustive balanced pointwise exact physical target, finite donor with strict weight growth; not a uniform all-parent proof or interval'),indent=2))
