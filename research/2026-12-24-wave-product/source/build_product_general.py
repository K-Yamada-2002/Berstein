"""Reusable candidate builder: a new continuation language in an old exact envelope.
Usage: build_product_general.py OLD_CONFIG NEW_CONFIG OUT W D
  [--old-rows OLD_ROWS_XZ] [--shape NEW_SHAPE_MASK] [--intersect]
The output mask is heuristic; replay closure independently.
"""
from pathlib import Path
import argparse,json,sys,lzma,os
from collections import deque
from fractions import Fraction as F
from bisect import bisect_right
P=argparse.ArgumentParser()
P.add_argument('old_config',type=Path);P.add_argument('new_config',type=Path);P.add_argument('out',type=Path)
P.add_argument('W',type=int);P.add_argument('D',type=int)
P.add_argument('--old-rows',type=Path);P.add_argument('--shape',type=Path);P.add_argument('--intersect',action='store_true')
arg=P.parse_args();out=arg.out;out.mkdir(parents=True,exist_ok=True)
sys.path.insert(0,str(arg.old_config.resolve().parent))
from chart import Chart,UNIT,ratio_cuts,digits
from verify import Binding
old=json.loads(arg.old_config.read_text());new=json.loads(arg.new_config.read_text())
assert old['scale']==new.get('scale',old['scale'])
assert all(any(v in w for v in new['bans'])for w in old['bans'])
def make(c):return Chart(tuple(c['bans']),c.get('width',arg.W),c.get('grid',arg.D),old['scale'],
 memory=c.get('memory',2),split=tuple(c.get('split',())),group=c.get('group',''))
a,b=make(old),make(new)
assert a.group==b.group=='23','currently group 23 only'
seen=set();todo=deque([()]);ordinary=set()
while todo:
 w=todo.popleft();x,y=a.key(w),b.key(w)
 if y is None or x is None or (x,y) in seen:continue
 seen.add((x,y))
 if x in a.index and y in b.index:ordinary.add((b.index[y],a.index[x]))
 for d in (1,2,3):todo.append(w+(d,))
states=sorted(ordinary);n0=len(states)
for i,j in states[:]:
 if b.partial[i]>=0:
  assert a.partial[j]>=0
  states.append((b.partial[i],a.partial[j]))
states=states[:n0]+sorted(set(states[n0:]))
idx={v:i for i,v in enumerate(states)};N=len(states);W,D=arg.W,arg.D
assert N<=100
edges=[];partial=[]
for i,j in states:
 row=[]
 for k,t in enumerate(b.edges[i]):
  if t<0:row.append(-1);continue
  u=a.edges[j][k];assert u>=0 and (t,u) in idx;row.append(idx[t,u])
 edges.append(row);partial.append(-1 if b.partial[i]<0 else idx[b.partial[i],a.partial[j]])
with (out/'chart').open('w') as f:
 print(N,W,D,64,UNIT,file=f)
 for k,(i,j) in enumerate(states):print(*edges[k],*b.shapes[i],*a.ends[j],file=f)
 print(*ratio_cuts(W,64,old['scale']),file=f);print(*partial,file=f)
with (out/'geometry.mask').open('w')as f:
 print(N,file=f)
 for i,j in states:print(''.join('1' if t>=0 else '0' for t in a.edges[j]),file=f)
if arg.shape:
 s=arg.shape.read_text().split();assert int(s[0])==b.n
 with (out/'shape.mask').open('w')as f:
  print(N,s[1],file=f)
  for i,j in states:print(s[2+i],file=f)
(out/'state-map.json').write_text(json.dumps(dict(states=states,ordinary=n0,old_states=a.n,new_states=b.n,width=W,grid=D),indent=2)+'\n')
# Exact outward bounds for the true-new axis coordinates in the old
# envelopes. These support necessary uniform-row pruning (separate C++ tool).
def norm(z,m,M,r):return (z-m)/(M-m)*(1+r*M)/(1+r*z)
with (out/'axes.bounds').open('w')as f:
 print(N,W,D,UNIT,file=f)
 for i,j in states:
  m0,m1,M0,M1=map(lambda x:F(x,UNIT),a.ends[j])
  l0,l1,h0,h1=map(lambda x:F(x,UNIT),b.ends[i])
  r0,r1=map(lambda x:F(x,UNIT),b.shapes[i])
  lo=max(F(0),norm(l0,m1,M1,r0));hi=min(F(1),norm(h1,m0,M0,r1))
  assert 0<=lo<hi<=1
  print(lo.numerator*UNIT//lo.denominator,-(-hi.numerator*UNIT//hi.denominator),file=f)
 print(*ratio_cuts(W,1,old['scale']),file=f)
# Bind literal entrance(s) in the old envelope, using the new product state.
class Dummy:
 def __len__(self):return a.n*a.n*2*a.width
 def __getitem__(self,i):return f'0 {a.grid}'
B=Binding(a,Dummy());cuts=ratio_cuts(W,1,old['scale'])
roots=[]
for w,v in new.get('roots',[]):
 x,y=B.side(w),B.side(v)
 if x[4][0]<y[4][0]:w,v=v,w;x,y=y,x
 i,p,m,M,u=x;j,q,l,L,t=y
 ni,nj=b.index[b.key(digits(w))],b.index[b.key(digits(v))]
 s,tidx=idx[ni,i],idx[nj,j]
 ratio=(F(1),F(1))if w==v else (t[0]/u[1],t[1]/u[0])
 k=bisect_right(cuts,UNIT*ratio[0])-1
 if k==W:k-=1
 assert 0<=k<W and ratio[1]<=F(cuts[k+1],UNIT)
 row=(2*(s*N+tidx)+(p^q))*W+k
 roots.append(dict(pair=[w,v],row=row,bin=k-W,sign=p,
   lower=[str(3+m[0]+l[0]),str(3+m[1]+l[1])],upper=[str(3+M[0]+L[0]),str(3+M[1]+L[1])]))
(out/'root-bindings.json').write_text(json.dumps(roots,indent=2)+'\n')
# Coordinate-preserving mask resampling, old ratio bins covering each new bin.
rows_path=arg.old_rows or arg.old_config.with_suffix('.txt.xz')
with lzma.open(rows_path,'rt') if rows_path.suffix=='.xz' else open(rows_path) as f:
 source=f.readlines()
assert len(source)==2*a.n*a.n*a.width
if W==a.width and D==a.grid:
 masks=source
else:
 oc=ratio_cuts(a.width,1,old['scale'])
 ranges=[]
 for k in range(W):
  bins=[j for j in range(a.width)if oc[j]<cuts[k+1]and cuts[k]<oc[j+1]]
  assert bins;ranges.append(bins)
 masks=[]
 for base in range(0,len(source),a.width):
  bits=[]
  for row in source[base:base+a.width]:
   vals=list(map(int,row.split()));mask=0
   for l,h in zip(vals[::2],vals[1::2]):
    l=l*D//a.grid;h=-(-h*D//a.grid)
    mask|=((1<<(h-l))-1)<<l
   bits.append(mask)
  for bins in ranges:
   mask=(1<<D)-1 if arg.intersect else 0
   for j in bins:mask=mask&bits[j] if arg.intersect else mask|bits[j]
   runs=[]
   while mask:
    l=(mask&-mask).bit_length()-1;upper=mask>>l
    k=(~upper & (upper+1)).bit_length()-1
    assert k>0
    h=l+k;runs.extend([l,h]);mask&=~(((1<<k)-1)<<l)
   masks.append(' '.join(map(str,runs))+'\n')
with (out/'candidate.rows').open('w')as f:
 for i,j in states:
  for ii,jj in states:
   k=2*(j*a.n+jj)*W;f.writelines(masks[k:k+2*W])
print('states',N,'ordinary',n0,'rows',2*N*N*W,'roots',roots)
