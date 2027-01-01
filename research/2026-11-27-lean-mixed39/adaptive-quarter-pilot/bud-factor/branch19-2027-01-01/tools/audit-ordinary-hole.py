"""Independent exact rational outer census at one abstract ordinary row parameter.
It does not import or call the C++ axis, projection, or row-selection code.
All radical enclosures come from the pinned quadratic literal chart.
This is an obstruction for the finite local sufficient model, NOT an L/M gap.
"""
from fractions import Fraction as F
from pathlib import Path as P
from collections import defaultdict
import re,bisect,hashlib,json,sys
root=P('.')
base=root/'rank127/state'
raw=(base/'chart').read_text().splitlines()
N,W,D,T,Q=map(int,raw[0].split())
assert (N,W,D,T,Q)==(42,419,208,64,2**40)
st=[list(map(int,line.split()))for line in raw[1:N+1]]
adj=[r[:3]for r in st]
rest=' '.join(raw[N+1:]).split();C=list(map(int,rest[:W*T+1]));restrict=list(map(int,rest[W*T+1:]))
assert len(restrict)==42
lean=(root/'leanrepo/research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/HazelChart.lean').read_text()
ext=[]
for line in lean.splitlines():
 if not line.startswith('  ⟨['):continue
 q=re.findall(r'⟨\(([^()]*)\), \(([^()]*)\), (\d+), \(([^()]*)\), \(([^()]*)\)⟩',line)
 assert len(q)==2
 bb=[]
 for a,b,r,l,h in q:
  a,b,l,h=map(F,(a,b,l,h));r=int(r)
  assert 0<=l<=h and l*l<=r<=h*h
  bb.append(tuple(sorted((a+b*l,a+b*h))))
 ext.append(bb)
assert len(ext)==N
cut=[F(C[j*64],Q)for j in range(W+1)]
cuts=cut+[1/cut[W-j]for j in range(1,W+1)]
assert all(a<b for a,b in zip(cuts,cuts[1:]))
row=1095431; g,bi=divmod(row,W); i,j=divmod(g//2,N); sign=g%2
assert (i,j,sign)==(31,5,0)
S=2**28; fineQ=2**52
Y=136641065
A=F(st[i][3],Q);B=F(st[j][3],Q)+F(((st[j][4]-st[j][3])*(fineQ//Q)*Y)//S,fineQ)
r=F(C[bi*T],Q);at=F(931517943223523007,D*fineQ);eps=F(10**9,D*fineQ)
loTarget,hiTarget=at-eps,at+eps
with (root/'work19/full-flags.txt').open()as f:
 masks=list(map(int,next(f).split()));flags=defaultdict(list)
 for line in f:
  id,z,b,s,o,w=line.split();id,z,b,s,o=map(int,(id,z,b,s,o));flags[id].append((z,b,s,o,''if w=='-'else w))
assert not masks[i] and not masks[j] and sum(map(len,flags.values()))==106158
bank={}
for line in (root/'lean-current/repair/bank-plus8.txt').read_text().splitlines():
 id,z,n,*q=line.split();id,z,n=map(int,(id,z,n));assert len(q)==2*n and (id,z) not in bank
 bank[id,z]={(int(q[2*t]),q[2*t+1])for t in range(n)}
assert len(bank)==4495
def cfbox(w,b):
 for d in reversed(w):b=(1/(d+b[1]),1/(d+b[0]))
 return b
def coord(src,a,u):
 m,M=ext[src]
 # interval arithmetic with a nonnegative and fixed, not assuming the
 # source endpoint is exactly attained. All legal coordinates are in [0,1].
 x=max(F(0),(u[0]-m[1])/(M[1]-m[0]))*(1+a*M[0])/(1+a*u[1])
 y=min(F(1),(u[1]-m[0])/(M[0]-m[1])*(1+a*M[1])/(1+a*u[0]))
 assert x<=y
 return x,y
def terminal(src,w):
 for k in range(1,len(w)-2):
  st=src
  for d in w[:k]:st=adj[st][d-1];assert st>=0
  active=True
  for d in w[k:]:
   if not (masks[st]>>d)&1:active=False;break
   st=adj[st][d-1];assert st>=0
  if active:return False
 return True
def axis(src,a):
 out=[]
 def add(w,t):
  ml,mh=ext[t];u,v=cfbox(w,ml if len(w)%2==0 else mh),cfbox(w,mh if len(w)%2==0 else ml)
  L,H=coord(src,a,u),coord(src,a,v)
  assert L[1]<H[0]
  out.append((w,t,L,H,terminal(src,w)))
 def rec(w,t):
  add(w,t)
  if restrict[t]>=0:add(w,restrict[t])
  if len(w)<8:
   for d,k in enumerate(adj[t],1):
    if k>=0:rec(w+(d,),k)
 rec((),src)
 assert len({(w,t)for w,t,_,_,_ in out})==len(out)
 return out
L=axis(i,A);R=axis(j,B)
print('axes',len(L),len(R),flush=True)
# interval-search by right-axis lower endpoint and subtree maximum end.
R.sort(key=lambda z:z[2][0])
class Node:
 def __init__(self,a,b):
  self.a,self.b=a,b
  self.minlo=R[a][2][0]
  self.maxhi=max(R[k][3][1]for k in range(a,b))
  self.children=() if b-a<=12 else (Node(a,(a+b)//2),Node((a+b)//2,b))
 def query(self,l,h):
  if self.maxhi<l or self.minlo>h:return
  if self.children:
   for c in self.children:yield from c.query(l,h)
  else:
   for k in range(self.a,self.b):
    if R[k][2][0]<=h and l<=R[k][3][1]:yield R[k]
tree=Node(0,len(R))
# exact selected rows and flags; table index includes reflected/positive bin.
rows=(base/'rows').read_text().splitlines();assert len(rows)==1478232
def walk(src,w):
 for d in w:src=adj[src][d-1];assert src>=0
 return src
def allowed(id,w,v,k):
 rr=list(map(int,rows[id].split()))
 sw=k>=0; blocked=set()
 for z,b,s,o,mark in flags[id]:
  side=b^sw;word=w if not side else v;src=i if not side else j
  fires= s==0 or (s<len(word) and ''.join(map(str,word[-s:]))==mark[:s] and walk(src,word[:-s])==o)
  if fires and (not mark or (b,mark[s:])not in bank.get((id,z),())): blocked.add(z)
 for a,b in zip(rr[::2],rr[1::2]):
  k0=a
  for t in range(a,b):
   if t in blocked:
    if k0<t:yield k0,t
    k0=t+1
  if k0<b:yield k0,b
def mix(x,y):return (x+r*y)/(1+r)
def knot(U,V,k,which):return ((D-k)*U[which]+k*V[which])/D
pairs=rect=bins=hits=0;left=loTarget;right=hiTarget;lw=rw=None
for no,(w,t,U,V,term1) in enumerate(L):
 # Necessary rectangle overlap for the target neighborhood.
 qlo=(loTarget*(1+r)-V[1])/r;qhi=(hiTarget*(1+r)-U[0])/r
 for v,u,S0,S1,term2 in tree.query(qlo,qhi):
  if not w and not v and t==i and u==j:continue
  rect+=1
  if len(w)+len(v)>8 and not (term1 and term2):continue
  wlo,whi=V[0]-U[1],V[1]-U[0];vlo,vhi=S1[0]-S0[1],S1[1]-S0[0]
  a,b=r*vlo/whi,r*vhi/wlo
  k0=max(-W,bisect.bisect_left(cuts,a)-1-W)
  k1=min(W-1,bisect.bisect_right(cuts,b)-1-W)
  for k in range(k0,k1+1):
   assert cuts[k+W]<=b and a<=cuts[k+W+1]
   bins+=1;par=(sign+len(w)+len(v))%2
   c,d=(t,u)if k<0 else(u,t);rid=(2*(c*N+d)+par+1)*W+(k if k<0 else -1-k)
   flip=(len(w)%2+(1 if par==1 and k>=0 else 0))%2
   for z0,z1 in allowed(rid,w,v,k):
    z0,z1=(D-z1,D-z0)if flip else (z0,z1)
    p=mix(knot(U,V,z0,0),knot(S0,S1,z0,0));q=mix(knot(U,V,z1,1),knot(S0,S1,z1,1))
    wit=[list(w),list(v),t,u,k,z0,z1]
    if p<=at<=q:
     hits+=1;print('HIT',wit,flush=True)
    elif q<at and q>left:left=q;lw=wit
    elif p>at and p<right:right=p;rw=wit
pairs=len(L)*len(R)-1
def rat(x):return str(x)
res=dict(scope='optimistic outer union of all legal local normal donors at one abstract parameter, not a spectral gap',axes=[len(L),len(R)],all_pairs=pairs,rectangle_candidates=rect,possible_bins=bins,outer_hits=hits,left=str(left),point=str(at),right=str(right),left_witness=lw,right_witness=rw,width_decimal=float(right-left),parameters=dict(a=rat(A),b=rat(B),r=rat(r)))
P('jan1-fine/ordinary-hole-Fraction.json').write_text(json.dumps(res,indent=2)+'\n')
print(json.dumps({k:v for k,v in res.items()if k not in ['left','point','right']},indent=2))
assert hits==0 and left<at<right
