"""Independent graph-diff audit: no arithmetic changes are permitted."""
from pathlib import Path
from collections import deque,defaultdict
import sys,json,hashlib
o,n,x,y=sys.argv[1:]
M=json.load(open(o+'.json'));N=json.load(open(n+'.json'))
assert hashlib.sha256(Path(o+'.dat').read_bytes()).hexdigest()==N['base_graph_sha256']
O,W=M['forbidden'],N['additional_bans']
G=[tuple(s)for s in M['geometry']];U=M['ext']
assert N['ext']==U and N['forbidden']==O
I=[(int(i),a)for i,a in N['copied_base_states']]
assert len(set(I))==len(I)
allowed=lambda text,B:all(q not in text for q in B)
def suf(w,B):
 return max([q[:k]for q in B for k in range(1,len(q))if w.endswith(q[:k])]+[''],key=len)
def key(w):return (suf(w,O),len(w)%2,w[-len(G[0][-1]):],suf(w,W))
# Store a concrete shortest witness for each reached key. The allowed
# next digits only depend on the two contexts, so enumeration is complete.
Q=deque(['']); seen={key('')}; contexts=defaultdict(set)
while Q:
 w=Q.popleft();a,b,c,d=key(w)
 if (a,b,c)in G:contexts[G.index((a,b,c))].add(d)
 for i in '123':
  j=w+i;t=key(j)
  if allowed(j,O+W) and t not in seen:
   seen.add(t);Q.append(j)
split=N['filter_mode']=='split'
assert set(I)==({(g,a)for g,Z in contexts.items()for a in Z}if split else {(g,'')for g in range(len(G))})
def read(p):
 a=Path(p+'.dat').read_text().splitlines();tag,*h=a[0].split();s,e,L,H,t,p=map(int,h[:6]);i=1+t+p+H-L+2;z=[]
 for _ in range(s):
  j=i+2+int(a[i+1].split()[-1]);z.append((a[i:j],a[j:j+e]));i=j+e
 assert i==len(a)
 return tag,h,a[1:1+t+p+H-L+2],z
old=read(o);new=read(n)
assert old[0]==new[0] and old[1][1:]==new[1][1:] and old[2]==new[2] and int(new[1][0])==len(I)
remap={s:k for k,s in enumerate(I)}
removed=kept=0
for j,(g,q)in enumerate(I):
 A,Z=old[3][g];C,E=new[3][j]
 assert A==C
 assert tuple(N['geometry'][j])==G[g]
 for i,(a,b)in enumerate(zip(Z,E)):
  if a=='-1':assert b=='-1';continue
  ar=a.split();d=int(ar[0]);r=U[i]
  candidates=[q]if split else contexts[g]
  ok=bool(candidates) and all(allowed(t+r,W)for t in candidates)
  target=(d,suf(q+r,W)if split else '')
  if i:
   assert (b!='-1')==(ok and target in remap),(j,g,q,i,r)
  else:assert b!='-1';target=(g,q)
  if b=='-1':removed+=1;continue
  br=b.split()
  assert int(br[0])==remap[target] and br[1:]==ar[1:]
  kept+=1
for a in I:assert isinstance(a[1],str)
T,L,H=int(old[1][4]),int(old[1][2]),int(old[1][3]);stride=T*(H-L+1)
B=Path(x).read_bytes();C=Path(y).read_bytes()
assert len(B)==len(G)**2*stride and len(C)==len(I)**2*stride
for i,(l,_)in enumerate(I):
 for j,(r,_)in enumerate(I):
  p=(i*len(I)+j)*stride;q=(l*len(G)+r)*stride
  assert C[p:p+stride]==B[q:q+stride]
print(json.dumps(dict(mode=N['filter_mode'],kept_edges_with_identity=kept,dropped_edges=removed,states=len(I),projected_seed_ones=C.count(1))))
