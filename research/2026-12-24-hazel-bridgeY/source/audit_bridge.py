"""Direct audit of unchanged old chart geometry and enlarged labeled graph.
No candidate-mask or discovery routine used."""
from pathlib import Path
import json,itertools,os
p=Path(os.environ['P_BASE']);b=Path('out')
def parse(path):
 v=list(map(int,path.read_text().split()));N,W,D,T,Q=v[:5];return (N,W,D,T,Q),[v[5+9*i:5+9*(i+1)]for i in range(N)],v[5+9*N:5+9*N+W*T+1],v[-N:]
(h,A,cuts,pa),(j,B,newcuts,pb)=parse(p/'chart'),parse(b/'chart')
N,W,D,T,Q=h;NN,*rest=j;assert rest==[W,D,T,Q]and cuts==newcuts and pa==pb[:N]
oldg=(p/'geometry.mask').read_text().split()[1:];newg=(b/'geometry.mask').read_text().split()[1:];assert oldg==newg[:N]
oldm=(p/'shape.mask').read_text().split()[2:];newm=(b/'shape.mask').read_text().split()[2:];assert oldm==newm[:N]
edges=0
for i,row in enumerate(A):
 assert row[3:]==B[i][3:]
 for d,t in enumerate(row[:3]):
  if t>=0:assert B[i][d]==t;edges+=1
  elif B[i][d]>=0:assert i==35 and d==0 and B[i][d]==53
def forward(S,w):
 for d in map(lambda x:int(x)-1,w):S={B[i][d]for i in S if B[i][d]>=0}
 return S
def accept(w):return bool(forward(set(range(NN)),w))
X=json.load(open(os.environ['X_CONFIG']))['bans']
assert all(not accept(w)for w in X)
assert accept('32112131')
root=json.load(open(b/'root-bindings.json'))[0]
i,j=divmod(root['row']//W//2,NN)
root_checks=[]
for w,t in zip(root['pair'],(i,j)):
 sources=[s for s in range(NN)if t in forward({s},w)];assert sources
 root_checks.append(dict(word=w,landing=t,starts=sources))
print(json.dumps(dict(preserved_old_states=N,preserved_old_edges=edges,new_states=NN,
    old_shape_masks_identical=True,old_geometry_flags_identical=True,
    all_X_bans_absent=True,strict_witness='32112131',root_checks=root_checks),indent=2))
