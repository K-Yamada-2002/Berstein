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
g=Path(sys.argv[1]);target=F(sys.argv[2]);root=sys.argv[3].split('/');depth=int(sys.argv[4]);stem=sys.argv[5];families=tuple(map(int,sys.argv[6].split(',')));assert len(families)==2 and families[0]!=families[1]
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
key_index={tuple(k):j for j,k in enumerate(meta['geometry'])}
FAM=meta['forbidden_by_side'];suffixes=[sorted({s[:i] for s in B for i in range(len(s))},key=lambda s:(-len(s),s)) for B in FAM]
def key(w,j):
 return (j,next(s for s in suffixes[j] if w.endswith(s)),len(w)%2,w[-2:])
@cache
def mat(w):
 if not w:return 1,0,0,1
 a,b,c,d=mat(w[:-1]);v=int(w[-1]);return b,a+b*v,d,c+d*v
def cyl(mat,x):
 a,b,c,d=mat;return tuple(sorted((a*t+b)/(c*t+d) for t in x))
@cache
def side(w,j):
 s=key_index.get(key(w,j));m=mat(w)
 if s is None:return None
 _,shape,x,y=S[s];_,_,c,d=m
 if not shape[0]<=F(c,d)<=shape[1]:return None
 return s,cyl(m,x),cyl(m,y),tuple((d+c*t)**2 for t in x)
allwidth=H-L+1
lowgrid=[z[0] for z in grid]
big=F('3')
def aff(a,b,t):return a+(b-a)*t
def root_row(a,b):
 if not (a and b):return None
 i,u,v,r=a;j,w,z,s=b
 R=r[0]/s[1],r[1]/s[0]
 k=bisect_right(lowgrid,R[0])-1
 if not 0<=k<len(grid)-1 or R[0]<grid[k][1] or R[1]>grid[k+1][0]:return None
 lower=tuple(big+x+y for x,y in zip(u,w));upper=tuple(big+x+y for x,y in zip(v,z))
 if lower[1]>=upper[0]:return None
 if not lower[1]<target<upper[0]:return None
 geometry=i*N+j
 for t,(x,y) in enumerate(bands):
  lo=aff(lower[1],upper[1],x);hi=aff(lower[0],upper[0],y)
  if lo<target<hi:
   index=(geometry*allwidth+k)*T+t
   return (index,geometry,k+L,t,lo,hi)
 return None

assert all(not any(b in w for b in FAM[j]) for j,w in zip(families,root))
X=(F(1,4),F(4,5))
fin={};Q=deque([tuple(root)]);n=0;seen=0
while Q:
 l,r=Q.popleft();n+=1
 if n>450000:break
 ml,mr=mat(l),mat(r);lx,rx=cyl(ml,X),cyl(mr,X)
 if lx[0]+rx[0]+3>target or lx[1]+rx[1]+3<target:continue
 seen+=1
 o=root_row(side(l,families[0]),side(r,families[1]))
 if o:
  index,gid,k,t,lo,hi=o
  gap=min(target-lo,hi-target)
  if index not in fin or gap>fin[index][0]:
   fin[index]=(gap,l,r,lo,hi,gid,k,t)
 if len(l)+len(r)>=depth:continue
 e=0 if ml[3]<=mr[3] else 1
 for d in '123':
  nl,nr=(l+d,r) if e==0 else (l,r+d);w=(nl,nr)[e]
  if not any(w.endswith(x) for x in FAM[families[e]]):Q.append((nl,nr))
ans=[]
def rational(x):return str(x)
for index,(gap,l,r,lo,hi,g,k,t) in sorted(fin.items(),key=lambda q:(-q[1][0],q[0])):
 low=target-gap/2;high=target+gap/2
 ans.append(dict(graft=[l,r],idx=index,margin=float(gap),chart=[g,k,t],candidate=[str(low),str(high)],band=[str(lo),str(hi)],
                chain=dict(guard_floor=str(low),upper=str(high),chain=[[str(low),str(high),l,r,g,k,t,index,t]])))
out=dict(target=str(target),root=root,forbidden=[FAM[j] for j in families],depth=depth,visits=n,admissible_prefixes=seen,probes=ans,total_atoms=N*N*allwidth*T,states=N)
Path(stem).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:(len(v) if k=='probes' else v) for k,v in out.items()}))
