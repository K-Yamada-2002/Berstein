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
l,r=root
i,u,v,lr=side(l);j,w,z,rr=side(r)
R=lr[0]/rr[1],lr[1]/rr[0]
k=bisect_right(lowgrid,R[0])-1
assert 0<=k<len(grid)-1 and grid[k][1]<=R[0]<R[1]<=grid[k+1][0]
g=i*N+j;start=(g*allwidth+k)*T
lower=tuple(big+x+y for x,y in zip(u,w));upper=tuple(big+x+y for x,y in zip(v,z))
options=[]
for s,(x,_) in enumerate(bands):
 for t,(_,y) in enumerate(bands):
  if s>t or not all(alive[start+s:start+t+1]):continue
  a=aff(lower[1],upper[1],x);b=aff(lower[0],upper[0],y)
  if a<=lo_target<hi_target<=b:options.append((t-s+1,s,t,a,b))
p=Path(stem);n,a,b,x,y=min(options);d=bytearray(len(alive));d[start+a:start+b+1]=b'\1'*n
p.with_suffix('.bin').write_bytes(d)
p.with_suffix('.json').write_text(json.dumps(dict(guard_floor=str(lo_target),upper=str(hi_target),
 chain=[[str(lo_target),str(hi_target),l,r,g,k+L,a,start+a,b]]),indent=2)+'\n')
print(json.dumps(dict(atoms=n,first=a,last=b,geometry=g,ratio_bin=k+L,
 enclosure=[str(x),str(y)],margin_approx=[float(lo_target-x),float(y-hi_target)])))
