"""Tighten only the invariant shape coordinate of the frozen W13 split.
All relative height coordinates, ratio cut data and atom IDs are unchanged.
The donor chart is regenerated with the actual seven-word language.
"""
from pathlib import Path
from fractions import Fraction as F
from math import floor,ceil
from functools import cache
from itertools import product
import sys,json
old,donor,out,old_ex,donor_ex=sys.argv[1:]
meta=lambda stem:json.loads(Path(stem+'.json').read_text())
s,n=meta(old),meta(donor)
P=s['forbidden'];E=s['additional_bans']
K=[sorted({w[:i]for w in t for i in range(len(w))}|{''},key=len,reverse=True)for t in (P,E)]
def cx(w,M):return next(u for u in M if w.endswith(u))
D=1<<48
def load(stem):
 z=Path(stem+'.dat').read_text().splitlines();N,E,L,H,T,P,M=map(int,z[0].split()[1:])
 k=1+T+P+H-L+2;Q=[]
 for i in range(N):
  w=z[k];par,a,b,anc,cnt=map(int,z[k+1].split())
  A=[tuple(map(int,u.split())) for u in z[k+2:k+2+cnt]]
  step=k+2+cnt
  Q.append(dict(header=k+1,first=step,shape=(a,b),anchor=A[anc],tails=A,rows=[tuple(map(int,x.split()))for x in z[step:step+E]]))
  k=step+E
 assert k==len(z)
 return z,Q
p,A=load(old);_,B=load(donor)
OLD=[tuple(map(F,r))for r in meta(old_ex)["exact_shape"]]
DONOR=[tuple(map(F,r))for r in meta(donor_ex)["exact_shape"]]
mapped={}
for j,w in enumerate(n['prototypes']):
 key=(cx(w,K[0]),len(w)%2,w[-2:],cx(w,K[1]))
 assert key not in mapped;mapped[key]=DONOR[j]
new=[];exact=[]
for j,x in enumerate(s['geometry']):
 key=(*x,s['copied_base_states'][j][1]);a,b=A[j]['shape']
 u,v=mapped[key];x,y=OLD[s['copied_base_states'][j][0]]
 t=(max(x,u),min(y,v));assert t[0]<t[1];exact.append(t)
 r=(floor(D*t[0]),ceil(D*t[1]));assert r[0]<r[1] and a<=r[0]<r[1]<=b
 new.append(r)
 h=A[j]['header'];z=p[h].split();z[1:3]=str(r[0]),str(r[1]);p[h]=' '.join(z)
@cache
def mat(w):
 a,b,c,d=1,0,0,1
 for q in map(int,w):a,b,c,d=b,a+b*q,d,c+q*d
 return a,b,c,d
def qbox(pair):return tuple(F(v,D)for v in pair)
def cf(x,w):
 for a in reversed(w):x=1/(int(a)+x)
 return x
checked=0;smaller=0
for q,row in enumerate(A):
 r=qbox(new[q])
 for j,o in enumerate(row['rows']):
  if o[0]<0:continue
  w=s['ext'][j];dst=o[0];u,v=exact[dst]
  z=[cf(a,w[::-1])for a in exact[q]]
  assert u<=min(z)<=max(z)<=v,(q,w,r,z,u,v)
  checked+=1
  if not w or o[2]:continue
  a,b,c,d=mat(w);X=qbox(row['anchor']);Y=qbox(A[dst]['anchor'])
  valid=[((1+r*x)/(d+r*b+(c+r*a)*y))**2 for r,x,y in product(r,X,Y)]
  ol,oh=o[3:5];lo,hi=max(ol,floor(D*min(valid))),min(oh,ceil(D*max(valid)))
  assert 0<ol<=lo<=hi<=oh;smaller+=(lo,hi)!=(ol,oh)
  x=list(o);x[3:5]=lo,hi;p[row['first']+j]=' '.join(map(str,x))
stats=dict(states=len(A),new_shape_count=sum(x!=a['shape']for x,a in zip(new,A)),invariant_transitions=checked,derivative_narrowed=smaller,
           old_shapes=[a['shape']for a in A],new_shapes=new)
s['shape_lift']=stats
s['exact_shape_lift']=[list(map(str,a)) for a in exact]
Path(out+'.dat').write_text('\n'.join(p)+'\n')
Path(out+'.json').write_text(json.dumps(s,indent=2)+'\n')
print(json.dumps({k:v for k,v in stats.items()if not isinstance(v,list)}))
