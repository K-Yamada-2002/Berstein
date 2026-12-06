#!/usr/bin/env python3
"""Search exact initial atomic intervals around a fixed physical height.
An output row only binds a putative table atom; it does not check successors.
"""
from pathlib import Path
from fractions import Fraction as F
from functools import cache
from bisect import bisect_right
import json,sys
from itertools import product
from collections import deque
g=Path(sys.argv[1]);lo_target,hi_target=map(F,sys.argv[2].split(','));root=sys.argv[3].split('/');depth=int(sys.argv[4]);stem=sys.argv[5];alive=Path(sys.argv[6]).read_bytes();cap=int(sys.argv[7])
from hashlib import sha256
assert set(alive)<=set((0,1))
meta=json.loads((g/'candidate.json').read_text());tokens=iter((g/'candidate.dat').read_text().split())
assert next(tokens)=='FREIMAN_DYADIC_GRAPH_V1'
read=lambda:int(next(tokens))
N,E,L,H,T,P,_=[read() for _ in range(7)]
D=1<<48
interval=lambda:(F(read(),D),F(read(),D))
bands=[interval() for _ in range(T)]
for _ in range(3*P):read()
grid=[interval() for _ in range(H-L+2)]
S=[]
for i in range(N):
 interval();par=read();shape=interval();anchor=read()
 tails=[interval() for _ in range(read())];xx=tails[anchor]
 assert read()==i
 for _ in range(8):read()
 assert tails[read()]==xx
 yy=tails[read()]
 S.append((par,shape,xx,yy))
 for _ in range(E-1):
  if read()>=0:
   for _ in range(10):read()
assert next(tokens,None) is None
key_index={(*k,meta.get('copied_base_states',[(0,'')]*N)[j][1]):j for j,k in enumerate(meta['geometry'])}
B0=meta['forbidden'];E=meta.get('additional_bans',[]);B=B0+E
suffixes=sorted({s[:i] for s in B0 for i in range(len(s))},key=lambda s:(-len(s),s))
extras=sorted({s[:i]for s in E for i in range(len(s))}|{''},key=lambda s:(-len(s),s))
def key(w):
 return (next(s for s in suffixes if w.endswith(s)),len(w)%2,w[-2:],next(s for s in extras if w.endswith(s)))
@cache
def mat(w):
 if not w:return 1,0,0,1
 a,b,c,d=mat(w[:-1]);v=int(w[-1]);return b,a+b*v,d,c+d*v
def cyl(mat,x):
 a,b,c,d=mat;return tuple(sorted((a*t+b)/(c*t+d) for t in x))
@cache
def side(w):
 s=key_index.get(key(w));m=mat(w)
 if s is None:return None
 _,shape,x,y=S[s];_,_,c,d=m
 if not shape[0]<=F(c,d)<=shape[1]:return None
 return s,cyl(m,x),cyl(m,y),tuple((d+c*t)**2 for t in x)
allwidth=H-L+1
lowgrid=[z[0] for z in grid]
big=F('3')
def aff(a,b,t):return a+(b-a)*t
def root_rows(a,b):
 if not (a and b):return
 i,u,v,r=a;j,w,z,s=b
 R=r[0]/s[1],r[1]/s[0]
 k=bisect_right(lowgrid,R[0])-1
 if not 0<=k<len(grid)-1 or R[0]<grid[k][1] or R[1]>grid[k+1][0]:return
 lower=tuple(big+x+y for x,y in zip(u,w));upper=tuple(big+x+y for x,y in zip(v,z))
 if lower[1]>=upper[0] or lower[1]>=hi_target or upper[0]<=lo_target:return
 geometry=i*N+j
 start=(geometry*allwidth+k)*T
 row=alive[start:start+T]
 i=0
 while i<T:
  if row[i]==0:i+=1;continue
  j=i
  while j+1<T and row[j+1] and bands[j][1]==bands[j+1][0]:j+=1
  lo=aff(lower[1],upper[1],bands[i][0]);hi=aff(lower[0],upper[0],bands[j][1])
  if lo<hi and lo<hi_target and hi>lo_target:
   yield (lo,hi,geometry,k+L,i,start+i,j)
  i=j+1
X=(F(1,4),F(4,5))
Q=deque([tuple(root)]);seen=set();visits=0;out=[]
while Q:
 l,r=Q.popleft()
 if (l,r) in seen:continue
 seen.add((l,r))
 ml,mr=mat(l),mat(r);lx,rx=cyl(ml,X),cyl(mr,X)
 if lx[0]+rx[0]+3>=hi_target or lx[1]+rx[1]+3<=lo_target:continue
 visits+=1
 if visits>cap:break
 for u,v,*row in root_rows(side(l),side(r)):out.append([str(u),str(v),l,r,*row])
 if len(l)+len(r)>=depth:continue
 for e in range(2):
  qs=(ml[3],mr[3])
  if qs[e]>2*qs[1-e]:continue
  for d in '123':
   nl,nr=(l+d,r) if e==0 else (l,r+d);w=(nl,nr)[e]
   if not any(w.endswith(x) for x in B):Q.append((nl,nr))
Path(stem).write_text(json.dumps(out))
print(json.dumps(dict(kept=len(out),visits=visits,all_seen=len(seen),remaining=len(Q))))
