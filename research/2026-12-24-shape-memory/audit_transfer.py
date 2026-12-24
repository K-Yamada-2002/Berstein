"""Raw chart/row audit of shape-only context refinement (not closure).
Does not import Chart or Language. Verify all dyadic shape and transition
checks, continuation graph morphism, and exact row-mask transfer.
"""
import json,sys
from pathlib import Path
def load(path):
 L=path.read_text().splitlines();N,W,D,T,Q=map(int,L[0].split());assert len(L)==N+4
 sides=[tuple(map(int,x.split()))for x in L[1:1+N]]
 assert all(len(x)==9 for x in sides)
 cuts=list(map(int,L[1+N].split()));p=list(map(int,L[2+N].split()));s=list(map(int,L[3+N].split()))
 assert len(cuts)==W*T+1 and len(p)==len(s)==N
 assert cuts[0]>0 and cuts[-1]==Q and all(a<b for a,b in zip(cuts,cuts[1:]))
 for i,x in enumerate(sides):
  d=x[:3];lo,hi,*_=x[3:]
  assert 0<=lo<hi<=Q
  for digit,j in enumerate(d,1):
   if j>=0:
    a,b=sides[j][3:5];xx=Q*Q//(digit*Q+hi);yy=-(-Q*Q//(digit*Q+lo))
    assert a<=xx<yy<=b
  for j in (p[i],s[i]):
   if j>=0:
    a,b=sides[j][3:5];assert a<=lo<hi<=b
    assert sum(t>=0 for t in sides[j][:3])==2 and all(t<0 or t==u for t,u in zip(sides[j][:3],d))
 return N,W,D,T,Q,sides,cuts,p,s
old_chart,new_chart,old_rows,new_rows,receipt=map(Path,sys.argv[1:])
a=load(old_chart);b=load(new_chart);assert a[1:5]==b[1:5] and a[6]==b[6]
N,W,D,T,Q,sides,*_=a;M=b[0];others=b[5]
r=json.loads(receipt.read_text());g=r['mapping'];assert len(g)==M and set(g)==set(range(N))
for i,j in enumerate(g):
 x,y=sides[j],others[i]
 assert x[5:]==y[5:] and x[3]<=y[3]<y[4]<=x[4]
 for u,v in zip(x[:3],y[:3]):assert (u<0 and v<0)or(u>=0 and v>=0 and u==g[v])
 for p,q in zip(a[7:],b[7:]):
  u,v=p[j],q[i];assert (u<0 and v<0)or(u>=0 and v>=0 and u==g[v])
old=old_rows.read_text().splitlines();new=new_rows.read_text().splitlines()
assert len(old)==2*N*N*W and len(new)==2*M*M*W
for n,line in enumerate(new):
 gg,k=divmod(n,W);i,j,p=gg//2//M,gg//2%M,gg%2
 assert line==old[((g[i]*N+g[j])*2+p)*W+k]
def cnt(rows):
 n=0
 for line in rows:
  a=list(map(int,line.split()));assert all(i<j for i,j in zip(a,a[1:]));assert not a or 0<=a[0]<a[-1]<=D
  n+=sum(j-i for i,j in zip(a[::2],a[1::2]))
 return n
assert cnt(old)==r['old_atoms'] and cnt(new)==r['new_atoms']
print(json.dumps(dict(old_states=N,new_states=M,copied_rows=len(new),old_atoms=r['old_atoms'],new_atoms=r['new_atoms'],transition_and_shape_checks=True)))
