"""Exact actual activated-monitor classification for the full-box
one-right-digit repair. All nonexceptional predecessors use the same
destination chart and weight increase; exceptional predecessor remains
a separate proof obligation."""
from pathlib import Path
import json
A=json.load(open('pair-literal.json'))['edges'];trig={i:['211312112']for i in(8,11,13,22,27,30,31,33)}
trig.update({i:['121311231']for i in(7,18,19,20)})
V=[(1,()),(32,())];E={}
for v in V:
 i,live=v
 for d,j in enumerate(A[i],1):
  if j<0:continue
  r=tuple(sorted({s[1:]for s in set(live).union(trig.get(i,()))if s[0]==str(d)}))
  if ''in r:continue
  u=(j,r);E[v,d]=u
  if u not in V:V.append(u)
assert len(V)==47 and len(E)==117
left=[v for v in V if v[0]==20]
assert left==[(20,('1312112',))]
assert E[left[0],3]==(27,())
def weight(v,d):return 1+30*(d==2 and v[0] in(4,5,6,15,16,17,24))
out=[]
for (v,d),u in E.items():
 if u[0]!=22:continue
 assert d==3
 z=E.get((v,2))
 if z is not None:
  assert z[0]==15 and z[1] in((),('1311231',))
  assert weight(v,2)==weight(v,3)==1 and weight(left[0],3)==1
 out.append(dict(previous=v,source=u,replacement=z,weight_increase=1 if z else None))
assert len(out)==4 and sum(x['replacement'] is None for x in out)==1
bad=next(r for r in out if r['replacement'] is None)
assert bad['previous']==(26,('2',))
S=Path('../rescache/state/chart').read_text().splitlines()
C=[list(map(int,l.split()))for l in S[1:43]]
partial=list(map(int,S[44].split()))
assert partial[15]==36 and C[36][0]==-1
assert all(a==b or b==-1 for a,b in zip(C[15][:3],C[36][:3]))
assert json.load(open('right-rewind-fullbox.json'))['results'][0]['passes']
print(json.dumps(dict(left=left,edges=out,donor_chart=[27,36],scope='all three nonexceptional incoming contexts of right state22; exceptional context separate'),indent=2))
