"""Bounded depth-first concrete corridor repair with disjoint target interiors.

This differs from greedy descent: try further physical prefixes before
splitting the target. Both arms must grow on every retained descent.
"""
from literal_descent import *
import time,sys

def solve(rounds,total,split,candidate_limit,cap,out=None,segments=1):
 count=Counter()
 trace=[]
 @lru_cache(maxsize=80000)
 def check(w,z,lo,hi,n,s):
  count['calls']+=1
  if count['calls']>cap:raise RuntimeError('call cap')
  if n==0:return ('leaf',)
  out=menu(w,z,total,1,lo,hi,'both')
  candidates=[(min(lo-a,b-hi),-(b-a),p,q) for a,b,p,q in out if a<=lo and hi<=b]
  candidates.sort(reverse=True)
  for _,_,a,b in candidates[:candidate_limit]:
   root=check(a,b,lo,hi,n-1,s)
   if root:return ('move',a,b,root)
  if s and hi-lo>=2:
   m=(hi+lo)//2
   left=check(w,z,lo,m,n,s-1)
   if left:
    right=check(w,z,m,hi,n,s-1)
    if right:return ('split',m,left,right)
  return None

 def check_certificate(w,z,lo,hi,n,tree):
  if tree[0]=='leaf':
   assert not n
   count['cert_leaves']+=1;return
  if tree[0]=='split':
   _,m,a,b=tree
   assert lo<m<hi
   check_certificate(w,z,lo,m,n,a);check_certificate(w,z,m,hi,n,b)
  else:
   _,a,b,next_node=tree
   assert a.startswith(w) and b.startswith(z) and len(a)>len(w) and len(b)>len(z)
   assert 2<=len(a)+len(b)-len(w)-len(z)<=total
   assert not any(t in a or t in b for t in B)
   l,u,v,h=heights(make(a,80),make(b,80))
   assert 63*u+h<=64*lo and 64*hi<=l+63*v
   count['cert_moves']+=1
   check_certificate(a,b,lo,hi,n-1,next_node)

 W,Z="1221111332322","1113211322323"
 a,b=map(lattice,V)
 def presplit(a,b,m):
  if m==1:return check(W,Z,a,b,rounds,split)
  at=(a+b)//2
  left=presplit(a,at,m//2)
  if left:
   right=presplit(at,b,m-m//2)
   if right:return ('split',at,left,right)
  return None
 try:answer=presplit(a,b,segments)
 except RuntimeError:
  return (False,True,dict(count))
 if answer:
  check_certificate(W,Z,a,b,rounds,answer)
  if out:
   Path(out).write_text(json.dumps(dict(root=(W,Z),band=V,rounds=rounds,total=total,
    scale=S,tree=answer),separators=(',',':'))+'\n')
 return (bool(answer),False,dict(count))

if __name__=='__main__':
 d,t,s,n,c=map(int,sys.argv[1:6])
 t0=time.monotonic()
 x=solve(d,t,s,n,c,sys.argv[6] if len(sys.argv)>6 else None,int(sys.argv[7]) if len(sys.argv)>7 else 1)
 print(dict(rounds=d,total=t,splits=s,beam=n,ok=x[0],capped=x[1],counts=x[2],seconds=round(time.monotonic()-t0,3)),flush=True)
