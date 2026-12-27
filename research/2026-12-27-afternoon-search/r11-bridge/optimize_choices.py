"""Discover a small rooted local capture among independently accepted
alternative proof graphs. MILP only chooses alternatives; all chosen
captures and atom obligations are checked exactly before C++ replay."""
import struct,sys,json
from pathlib import Path
from collections import defaultdict
import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint
from scipy.sparse import coo_matrix
def read(path):
 d=Path(path).read_bytes();h=struct.unpack_from('<10I',d);p=40;out=[]
 for _ in range(h[-1]):
  q=p;r,nt,nd=struct.unpack_from('<3I',d,p);p+=12;tr=[];dep=[]
  for _ in range(nt):
   a,b=struct.unpack_from('<2I',d,p);p+=8;tr.append((a,b))
  for _ in range(nd):
   j,a,b=struct.unpack_from('<3I',d,p);p+=12;dep.append((j,a,b))
  out.append(((r,tuple(tr)),tuple(dep),d[q:p]))
 assert p==len(d)
 return h,out
output,*paths=sys.argv[1:]
hs,arr=read(paths[0]);groups={};owners={}
for k,(key,dep,raw) in enumerate(arr):
 groups[key]=k
 for a,b in key[1]:
  for i in range(a,b):assert (key[0],i) not in owners;owners[key[0],i]=k
opts=[];byblock=defaultdict(list);dep_sets=defaultdict(set)
for p in paths:
 h,bs=read(p);assert h[:-1]==hs[:-1]
 for key,dep,raw in bs:
  k=groups[key]
  if dep in dep_sets[k]:continue
  dep_sets[k].add(dep)
  owned=set();miss=set()
  for r,a,b in dep:
   for x in range(a,b):
    owner=owners.get((r,x))
    if owner is None:miss.add((r,x))
    elif owner!=k:owned.add(owner)
  idx=len(opts);opts.append((k,dep,raw,owned,miss,p));byblock[k].append(idx)
root=owners[hs[7],hs[8]]
inc=defaultdict(set)
for i,(_,_,_,_,miss,_) in enumerate(opts):
 for a in miss:inc[a].add(i)
sameinc=defaultdict(list)
for a,v in inc.items():sameinc[tuple(sorted(v))].append(a)
rows=[];cols=[];vals=[];lb=[];ub=[]
def add(terms,l=-np.inf,h=0):
 i=len(lb);lb.append(l);ub.append(h)
 for j,v in terms:rows.append(i);cols.append(j);vals.append(v)
for k,xs in byblock.items():add([(i,1)for i in xs],1 if k==root else -np.inf,1)
for i,(k,_,_,required,_,_) in enumerate(opts):
 for j in required:add([(i,1)]+[(u,-1)for u in byblock[j]])
c=[1.0]*len(opts)
for key,atoms in sameinc.items():
 j=len(c);c.append(1000.*len(atoms))
 for i in key:add([(i,1),(j,-1)])
A=coo_matrix((vals,(rows,cols)),shape=(len(lb),len(c))).tocsr()
res=milp(np.array(c),integrality=np.ones(len(c)),bounds=Bounds(0,1),constraints=LinearConstraint(A,np.array(lb),np.array(ub)),options=dict(time_limit=40))
assert res.x is not None,res.message
selected=[i for i in range(len(opts)) if res.x[i]>.5];bsel={opts[i][0]:i for i in selected}
assert len(bsel)==len(selected) and root in bsel
miss=set();used=defaultdict(int)
for i in selected:
 k,d,raw,owned,m,p=opts[i]
 assert owned<=bsel.keys();miss|=m;used[p]+=1
# Output only truly root reachable (objective already penalizes extras).
reach={root};stack=[root]
while stack:
 k=stack.pop()
 for z in opts[bsel[k]][3]:
  if z not in reach:reach.add(z);stack.append(z)
assert reach==bsel.keys()
with open(output,'wb') as f:
 f.write(struct.pack('<10I',*hs[:-1],len(selected)))
 for i in selected:f.write(opts[i][2])
print(json.dumps(dict(status=int(res.status),message=res.message,options=len(opts),incidence_classes=len(sameinc),constraints=len(lb),selected=len(selected),missing=len(miss),used=dict(used),mip_gap=float(getattr(res,'mip_gap',float('nan'))),replay_required=True)))
