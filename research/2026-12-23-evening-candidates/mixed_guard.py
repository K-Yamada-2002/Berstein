"""Independently bound every unmarked 3 by finite windows only.
Unseen digits use the unrestricted J tail bound, never an infinite-language optimum.
Each marked patch is separated by more than two window radii in an L approximant.
"""
from fractions import Fraction as F
from functools import cache
from collections import deque
import argparse,json,sys
arg=argparse.ArgumentParser()
arg.add_argument('threshold',type=F);arg.add_argument('radius',type=int)
arg.add_argument('root');arg.add_argument('bans_left');arg.add_argument('bans_right')
arg.add_argument('--node-cap',type=int,default=400000)
arg.add_argument('--bulk-only',action='store_true')
arg.add_argument('--single',type=int)
o=arg.parse_args(); T,N=o.threshold,o.radius; A='123';J=F(1,4),F(4,5)
L,R=o.root.split('/');BL=o.bans_left.split(',');BR=o.bans_right.split(',')
assert all(set(B)=={b[::-1]for b in B} for B in (BL,BR))
assert 2+2*J[1]<T and all(J[0]<=1/(d+J[1])<=1/(d+J[0])<=J[1]for d in (1,2,3))
@cache
def box(w):
 a,b=J
 for d in reversed(w):a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
def legal(w,B):return not any(b in w for b in B)
def run(j=None,BulkB=None):
 known={} if j is None else {0:'3',**{-i:d for i,d in enumerate(L,1)},**{i:d for i,d in enumerate(R,1)}}
 def good(w,z):
  if j is None:return legal(w,BulkB)
  for l,d in enumerate(w,z):
   if l in known and known[l]!=d:return False
  m=-z
  if m<0:return legal(w,BR)
  if m>=len(w):return legal(w,BL)
  return legal(w[:m],BL)and legal(w[m+1:],BR)
 if j is not None and known.get(j,'3')!='3':return dict(position=j,cases=0,passed=True)
 todo=[('','')];result=0;cases=0;leaves=0; depth=[0,0];unresolved=[]
 while todo:
  p,q=todo.pop();cases+=1
  X=box(p);Y=box(q);u=3+X[1]+Y[1]
  if u<=T:
   leaves+=1;result=max(result,u);depth=[max(depth[0],len(p)),max(depth[1],len(q))];continue
  if len(p)==len(q)==N:
   unresolved.append((p,q,str(u),float(u)))
   if len(unresolved)>=100:break
   continue
  if cases>=o.node_cap:
   return dict(position=j,passed=False,capped=True,cases=cases,leaves=leaves,unresolved=unresolved[:6])
  if len(q)==N or (len(p)<N and X[1]-X[0]>=Y[1]-Y[0]):
   z=(0 if j is None else j)-1-len(p)
   seq=known.get(z,A)
   todo.extend((p+d,q) for d in seq if good(d+p[::-1]+'3'+q,z))
  else:
   j0=0 if j is None else j
   pos=j0+len(q)+1; start=j0-len(p);seq=known.get(pos,A)
   todo.extend((p,q+d)for d in seq if good(p[::-1]+'3'+q+d,start))
 return dict(position=j,passed=not unresolved,cases=cases,leaves=leaves,max_needed_radii=depth,
             max_accepted=str(result),unresolved=unresolved[:8],unresolved_count=len(unresolved))
assert legal(L,BL) and legal(R,BR)
def padding(B):
 states={p[:i]for p in B for i in range(len(p)) if legal(p[:i],B)}
 m=max(map(len,B));sep='2'*m
 def st(w):return max((s for s in states if w.endswith(s)),key=len)
 def find(s):
  todo=deque([(s,'')]);seen={s}
  while todo:
   u,v=todo.popleft()
   if legal(u+sep,B):return v
   for d in A:
    x=st(u+d)
    if legal(u+d,B)and x not in seen:
     seen.add(x);todo.append((x,v+d))
  raise AssertionError(('no pad',s))
 pads={s:find(s)for s in sorted(states)}
 assert all(legal(a+pads[a]+sep+pads[b][::-1]+b[::-1],B)for a in states for b in states)
 return dict(pairs=len(states)**2,separator=m,pads=pads)
bulk=[run(BulkB=BL),run(BulkB=BR)]
if o.bulk_only:R0=[]
elif o.single is not None:R0=[run(o.single)]
else:R0=[run(j)for j in range(-N,N+1)if j]
data=dict(threshold=str(T),radius=N,root=[L,R],bans_left=BL,bans_right=BR,bulk=bulk,near=R0,padding=[padding(BL),padding(BR)],passed=all(r['passed']for r in bulk+R0))
print(json.dumps(data,indent=2))
if not data['passed']:sys.exit(1)
