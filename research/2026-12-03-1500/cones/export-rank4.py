"""Genuine rank-4 W13 pilot, with exact bounded-depth continuation.
No invariant family or returned spectral interval.
"""
from cone import *
from itertools import product
from pathlib import Path
import json,sys
B=['1313','3131','21312','311131213','312131113','131212131','2121311131212']
J=(F(1,4),F(4,5))
def corners(w,z):
 i,j=len(w)%2,len(z)%2
 return (J[i],J[j]),(J[1-i],J[1-j])
def legal(w):return not any(b in w for b in B)
def rays_rank4(R):return solve_rays(R[0],R) is not None
def unit(x):return tuple(F(v)/max(map(abs,x)) for v in x)
def lower(v,c):return -max(value(x,*c[0]) for x in v)
def upper(v,c):return min(value(x,*c[1]) for x in v)
def bisections(rays,i,j):
 m=mid(rays[i],rays[j]);a=list(rays);b=list(rays);a[i]=m;b[j]=m
 return a,b
def make(d):
 lo,hi=map(F,d['window']);l,r=d['root'];children=d['children']
 row=lambda t:follow((F(0),F(1),F(1),3-t),l,r)
 a,b=row(lo),row(hi);v=mid(a,b)
 def shift(i,k):return tuple(x+(F(1,2**k)if i==j else F(0))for j,x in enumerate(v))
 for k in range(1,38):
  for i,j in product(range(4),repeat=2):
   if i>=j:continue
   R=[a,b,shift(i,k),shift(j,k)]
   if not rays_rank4(R):continue
   try:nondegenerate(R)
   except AssertionError:continue
   V=bisections(R,0,1)
   for (p,q),Vv in zip(children,V[::-1]):
    W=[follow(x,p[len(l):],q[len(r):]) for x in Vv]
    if not signs(W,*corners(p,q)):break
    try:nondegenerate(W)
    except AssertionError:break
   else:
    assert not signs([follow(R[1],children[0][0][len(l):],children[0][1][len(r):])],*corners(*children[0]))
    assert not signs([follow(R[0],children[1][0][len(l):],children[1][1][len(r):])],*corners(*children[1]))
    return R,k,(i,j)
 raise RuntimeError('could not thicken target line')
def evaluate(rays,l,r,depth,split,stats):
 stats['visits']+=1
 if stats['visits']>12000:
  stats['capped']=True;return None
 if not depth:
  stats['leaves']+=1;return {'leaf':True}
 # Rank stays full: replacing one primitive ray by a midpoint or
 # applying an invertible integer digit map preserves rank.
 P=[]
 if not signs(rays,*corners(l,r)):return None
 for a,b in product(['1','2','3','11','12','13','21','22','23','31','32','33'],repeat=2):
  if not legal(l+a)or not legal(r+b):continue
  if len(a)+len(b)>4:continue
  v=[unit(follow(x,a,b))for x in rays]
  co=corners(l+a,r+b)
  f=min(lower(v,co),upper(v,co))
  if f<0:continue
  P.append((f,a,b,v))
 for _,a,b,v in sorted(P,key=lambda o:o[0],reverse=True)[:3]:
  child=evaluate(v,l+a,r+b,depth-1,3,stats)
  if child is not None:return {'move':[a,b],'child':child}
 if not split:return None
 # Midpoint in the conic section is valid even when ray scales differ.
 i,j=max(((i,j)for i in range(4)for j in range(i+1,4)),key=lambda p:sum(abs(a-b)for a,b in zip(rays[p[0]],rays[p[1]])))
 a,b=bisections(rays,i,j)
 stats['splits']+=1
 left=evaluate([unit(v)for v in a],l,r,depth,split-1,stats)
 if left is None:return None
 right=evaluate([unit(v)for v in b],l,r,depth,split-1,stats)
 if right is None:return None
 return {'split':[i,j],'left':left,'right':right}
d=json.loads(Path('pilot.json').read_text())['pilot'][0];R,k,ij=make(d)
print(json.dumps({'rank':4,'perturbation':'1/'+str(2**k),'directions':ij,'source_sign_witness':True,'full_rank_one_step_verified':True}),flush=True)
stats={'visits':0,'splits':0,'leaves':0,'capped':False}
root=[unit(r)for r in R]
ans=evaluate(root,*d['root'],2,3,stats)
assert ans is not None
out={'root':d['root'],'rays':[[str(c)for c in r]for r in root],'depth':2,'finite_only':True,
     'forbidden':B,'target_line':d['window'],'certificate':ans,'search_stats':stats}
Path('rank4-certificate.json').write_text(json.dumps(out,indent=2)+'\n')
