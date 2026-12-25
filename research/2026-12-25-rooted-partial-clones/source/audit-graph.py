"""Independent raw graph/state-projection check, including zero moves."""
from pathlib import Path
import json
def read(p):
 x=list(map(int,Path(p).read_text().split()))
 N,W,D,T,Q=x[:5];s=[x[5+9*i:5+9*(i+1)]for i in range(N)]
 a=5+9*N+W*T+1
 return x[:5],s,x[5+9*N:a],x[a:]
(h,A,cut,p),(g,B,c2,q)=read('old.chart'),read('chart')
N,W,D,T,Q=h;K=g[0];assert h[1:]==g[1:] and cut==c2
m=json.loads(Path('map.json').read_text());mp=m['old'];src=m['source']
assert len(mp)==len(src)==K
oldG=Path('old.geometry.mask').read_text().split()[1:]
newG=Path('geometry.mask').read_text().split()[1:]
assert len(oldG)==N and len(newG)==K
for i,r in enumerate(B):
 j=mp[i];a=A[j]
 assert r[5:]==a[5:] and newG[i]==oldG[j]
 assert a[3]<=r[3]<r[4]<=a[4]
 assert [mp[k] if k>=0 else -1 for k in r[:3]]==a[:3]
 assert (mp[q[i]] if q[i]>=0 else -1)==p[j]
 for d,k in enumerate(r[:3],1):
  if k>=0:
   assert B[k][3]*(d*Q+r[4])<=Q*Q<=B[k][4]*(d*Q+r[3])
 if q[i]>=0:
  assert src[q[i]]==j and B[q[i]][3:5]==r[3:5]
 if src[i]>=0:
  assert p[src[i]]==j and r[3:5]==A[src[i]][3:5]
  assert q[i]<0
 else:
  assert r[3:5]==a[3:5]
P=set(x for x in p if x>=0)
assert sorted(j for i,j in enumerate(mp)if src[i]<0)==sorted(set(range(N))-P)
assert sorted(s for s in src if s>=0)==sorted(i for i,j in enumerate(p)if j>=0)
assert all(not any(t in P for t in r[:3])for r in A)
old=json.loads(Path('old.root-bindings.json').read_text())
new=json.loads(Path('root-bindings.json').read_text())
for a,b in zip(old,new):
 i,j=divmod(a['row']//W//2,N);x,y=divmod(b['row']//W//2,K)
 assert mp[x]==i and mp[y]==j and a['pair']==b['pair'] and a['row']%W==b['row']%W and a['row']//W%2==b['row']//W%2
print(json.dumps(dict(old_states=N,new_states=K,old_zero_partials=len(P),source_local_clones=sum(s>=0 for s in src),all_digit_edges_project=True,all_zero_edges_project=True,shape_invariance=True,root_entries=new)))
