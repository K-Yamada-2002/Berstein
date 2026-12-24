"""Refine S6 physical shape contexts (memory1 -> memory2), leaving the
continued-fraction tail language unchanged. The copied masks are candidates,
not a proof; independently replay every adopted final row.
"""
from pathlib import Path
import json,sys,os
from fractions import Fraction as F
from itertools import product
ROOT=Path(os.environ['BERSTEIN_REPO']).resolve()
sys.path.insert(0,str(ROOT/'research/2026-12-20-width'))
from chart import Chart,shape_image,digits,cf_matrix,UNIT
from verify import Binding,inward
base=Path(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
oldrows_path=Path(sys.argv[3]);mode=sys.argv[4];preserve=mode.endswith("-menu");mode=mode.removesuffix("-menu")
if mode.startswith("split"):
 mem=1;split=tuple(mode[5:]);assert all(c in "123"for c in split)
else:mem=int(mode);split=()
N,W,D,T,Q=map(int,(base/'chart').read_text().splitlines()[0].split())
bans=tuple((base/'bans').read_text().split())
old=Chart(bans,W,D,'2.42',memory=1,group='23+12')
class MenuChart(Chart):
 # A separate restriction state for each ordinary state. Its shape hull
 # is not merged with other parents sharing the same continuation.
 def add_partial_states(self,group):
  assert group in ('12','23')
  partial=[-1]*len(self.edges)
  first,last=digits(group)
  for i in range(self.n):
   edges=self.edges[i]
   if min(edges)<0:continue
   row=tuple(t if first<=d<=last else -1 for d,t in enumerate(edges,1))
   j=len(self.edges);self.edges.append(row);self.shapes.append(self.shapes[i])
   low=shape_image(self.ends[row[last-1]][2:],last)
   high=shape_image(self.ends[row[first-1]][:2],first)
   assert low[1]<high[0];self.ends.append(low+high)
   partial.append(-1);partial[i]=j
  for i,j in enumerate(partial):
   if j<0:continue
   assert i<self.n<=j and partial[j]==-1
   for a,b in zip(self.edges[i],self.edges[j]):assert b==-1 or a==b
  for i in range(self.n,len(self.edges)):
   for d,t in enumerate(self.edges[i],1):
    if t>=0:
     lo,hi=shape_image(self.shapes[i],d)
     assert self.shapes[t][0]<=lo<hi<=self.shapes[t][1]
  return partial
C=MenuChart if preserve else Chart
new=C(bans,W,D,'2.42',memory=mem,split=split,group='23+12');assert old.n==N
old.write(out/'old.chart',T);assert (out/'old.chart').read_bytes()==(base/'chart').read_bytes()
(out/'bans').write_text(' '.join(bans))
mapping=[-1]*new.n
for i,rep in enumerate(new.reps):mapping[i]=old.index[old.key(rep)]
for i in range(len(new.reps)):
 for key in ('partial','second'):
  a=getattr(new,key)[i];b=getattr(old,key)[mapping[i]]
  assert (a<0)==(b<0)
  if a>=0:
   assert mapping[a]in(-1,b);mapping[a]=b
# The ordinary memory-two interval is invariant for infinite compatible
# histories; a short literal entrance can have a finite continuant ratio
# outside it. Enlarge *only where needed*, close under all shape updates,
# and check against the old memory-one invariant envelope.
r=json.loads((base/'root-binding.json').read_text());u,v=r['pair']
original=list(new.shapes);changes=[]
for w in (u,v):
 i=new.index[new.key(digits(w))]
 _,_,d,q=cf_matrix(digits(w));x,y=q*UNIT//d,-(-q*UNIT//d)
 lo,hi=new.shapes[i];new.shapes[i]=min(lo,x),max(hi,y)
 if new.shapes[i]!=(lo,hi):changes.append(dict(word=w,state=i,old=[lo,hi],expanded=new.shapes[i]))
for iteration in range(1000):
 nxt=list(new.shapes)
 def union(i,interval):
  x,y=nxt[i];l,h=interval;nxt[i]=min(x,l),max(y,h)
 for i,row in enumerate(new.edges):
  for d,j in enumerate(row,1):
   if j>=0:union(j,shape_image(new.shapes[i],d))
  for j in (new.partial[i],new.second[i]):
   if j>=0:union(j,new.shapes[i])
 if nxt==new.shapes:break
 new.shapes=nxt
else:raise RuntimeError("transient propagation did not stabilize")
for i,row in enumerate(new.edges):
 for d,j in enumerate(row,1):
  if j>=0:
   l,h=shape_image(new.shapes[i],d)
   assert new.shapes[j][0]<=l<h<=new.shapes[j][1]
 for j in (new.partial[i],new.second[i]):
  if j>=0:assert new.shapes[j][0]<=new.shapes[i][0]<new.shapes[i][1]<=new.shapes[j][1]
new.write(out/'chart',T)
for i,j in enumerate(mapping):
 assert j>=0 and new.ends[i]==old.ends[j]
 assert old.shapes[j][0]<=new.shapes[i][0]<new.shapes[i][1]<=old.shapes[j][1]
 for a,b in zip(new.edges[i],old.edges[j]):
  assert (a<0)==(b<0)
  if a>=0:assert mapping[a]==b
oldrows=oldrows_path.read_text().splitlines();assert len(oldrows)==2*N*N*W
rows=[]
for i,j,p,k in product(range(new.n),range(new.n),range(2),range(W)):
 row=((mapping[i]*N+mapping[j])*2+p)*W+k
 rows.append(oldrows[row])
(out/'candidate.rows').write_text('\n'.join(rows)+'\n')
def bind(c,rows):
 b=Binding(c,rows);x,y=b.side(u),b.side(v)
 if x[4][0]<y[4][0]:x,y=y,x
 i,p,m,M,s=x;j,q,a,A,t=y
 lo,hi=t[0]/s[1],t[1]/s[0];idx,k,runs=b.cell(i,p,j,q,lo,hi)
 l,h=r['atom'];assert any(a<=l<h<=b for a,b in runs)
 l0,h0=(D-h,D-l)if p else(l,h)
 lower=3+((D-l0)*(m[1]+a[1])+l0*(M[1]+A[1]))/D
 upper=3+((D-h0)*(m[0]+a[0])+h0*(M[0]+A[0]))/D
 return dict(row=idx,atom=[l,h],D=D,pair=[u,v],bin=k,band=[inward(lower,True,24),inward(upper,False,24)])
root=bind(new,rows);assert root['band']==r['band']
(out/'root-binding.json').write_text(json.dumps(root,indent=2))
def count(rows):
 n=0
 for row in rows:
  a=list(map(int,row.split()));n+=sum(y-x for x,y in zip(a[::2],a[1::2]))
 return n
report=dict(memory=mem,split=split,preserve_menu_shape=preserve,old_states=N,new_states=new.n,old_ordinary=len(old.reps),new_ordinary=len(new.reps),mapping=mapping,
 old_rows=len(oldrows),new_rows=len(rows),old_atoms=count(oldrows),new_atoms=count(rows),root=root,
 entrance_shape_expansions=changes,propagation_iterations=iteration,expanded_state_count=sum(a!=b for a,b in zip(original,new.shapes)),
 old_width_sum=sum(h-l for l,h in old.shapes),new_width_sum=sum(h-l for l,h in new.shapes),
 refined_average_mapped_width_ratio=str(F(sum(h-l for l,h in new.shapes),sum(old.shapes[j][1]-old.shapes[j][0]for j in mapping))))
(out/'map.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
