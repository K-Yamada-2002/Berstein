"""Verify a nontrivial finite split at the W13 root with a linear certificate.
It does not assert any successor cone is recursively closed.
"""
from cone import *
from pathlib import Path
import json,sys
B=['1313','3131','21312','311131213','312131113','131212131','2121311131212']
lo,hi=F(1,4),F(4,5)
initial=('111321','121331')
def row(t,p):return follow((F(0),F(1),F(1),3-t),*p)
def legal(w):return not any(b in w for b in B)
def corner(w,sense):return (lo if (len(w)%2==sense) else hi)
def cb(L,R):return (corner(L,0),corner(R,0)),(corner(L,1),corner(R,1))
def get_height(w,x):
 for d in reversed(w):x=1/(int(d)+x)
 return x
def exact_bounds(l,r):
 left=sorted([get_height(l,x)for x in (lo,hi)])
 right=sorted([get_height(r,x)for x in (lo,hi)])
 return 3+left[0]+right[0],3+left[1]+right[1]
chain=json.loads(Path(sys.argv[1]).read_text())['chain']
# Select the adjacent middle grafts, both grow each arm. Use balanced
# bisection at an exact shared cut, not an assumed floating-point overlap.
out=[]
for left,right in zip(chain[1:],chain[2:]):
 L,R=left[2:4];P,Q=right[2:4]
 m=max(F(left[0]),F(right[0]));M=min(F(left[1]),F(right[1]))
 if m>=M:continue
 cut=(m+M)/2
 a,b=exact_bounds(L,R);c,d=exact_bounds(P,Q)
 # A central band that each chosen move cannot cover on its own,
 # even by these generous residual hulls.
 z=min(b,d)-max(a,c)
 if not z>0:continue
 if a<c and b<d:lo2=(a+c)/2;hi2=(b+d)/2
 elif c<a and d<b:lo2=(a+c)/2;hi2=(b+d)/2;L,R,P,Q=P,Q,L,R;a,b,c,d=c,d,a,b
 else:continue
 cut=(max(a,c)+min(b,d))/2
 # Make the bisection midpoint exact in the root coefficient line.
 rr=min(cut-lo2,hi2-cut)
 if not rr>0:continue
 p0,p1=cut-rr,cut+rr
 if not(p0<c and p1>b):continue
 rays=[row(p0,initial),row(p1,initial)]
 w=mid(*rays)
 child=[(L,R),(P,Q)]
 dest=[[follow(v,L[len(initial[0]):],R[len(initial[1]):])for v in (rays[0],w)],
       [follow(v,P[len(initial[0]):],Q[len(initial[1]):])for v in (w,rays[1])]]
 assert signs(rays,*cb(*initial))
 for v,lr in zip(dest,child):assert signs(v,*cb(*lr))
 moves=[[l[len(initial[0]):],r[len(initial[1]):]]for l,r in child]
 cert={'split':[0,1],'left':{'move':moves[0],'dest':0},'right':{'move':moves[1],'dest':1}}
 assert replay(cert,rays,dest,lambda l,r,j: all(legal(s)for s in child[j]))==2
 assert not in_cone(follow(rays[1],*moves[0]),dest[0])
 assert not in_cone(follow(rays[0],*moves[1]),dest[1])
 out.append({'root':initial,'window':[str(p0),str(p1)],'point':str(cut),'float':[float(p0),float(cut),float(p1)],'children':child,'certificate':cert})
# General adjacent selector from counted contexts, if two original
# chain entries happened to be contained at this coarse residual bound.
if not out:
 from itertools import combinations
 def grow(w):return [s for k in (1,2,3)for a in product('123',repeat=k)if legal(s:=w+''.join(a))]
 q0,q1=tuple(grow(x)for x in initial);target=F('4.37366')
 Z=sorted([(a,b,l,r)for l in q0 for r in q1 for a,b in [exact_bounds(l,r)]if a<=target<=b])
 for (a,b,L,R),(c,d,P,Q) in combinations(Z,2):
  if not a<c<b<d:continue
  cut=(b+c)/2
  room=min(cut-a,d-cut)
  if room<=(b-c)/2:continue
  k=(room+(b-c)/2)/2
  lo2,hi2=cut-k,cut+k
  rays=[row(lo2,initial),row(hi2,initial)];w=mid(*rays)
  child=[(L,R),(P,Q)]
  moves=[[l[len(initial[0]):],r[len(initial[1]):]]for l,r in child]
  dest=[[follow(v,*move)for v in a]for move,a in zip(moves,[(rays[0],w),(w,rays[1])])]
  cert={'split':[0,1],'left':{'move':moves[0],'dest':0},'right':{'move':moves[1],'dest':1}}
  assert signs(rays,*cb(*initial))
  for v,lr in zip(dest,child):assert signs(v,*cb(*lr))
  assert replay(cert,rays,dest,lambda l,r,j:all(legal(s)for s in child[j]))==2
  assert not in_cone(follow(rays[1],*moves[0]),dest[0]);assert not in_cone(follow(rays[0],*moves[1]),dest[1])
  # Exact negative controls: neither single move even keeps its own
  # coarse residual test at the furthest endpoint.
  assert not signs([follow(rays[1],*moves[0])],*cb(*child[0]))
  assert not signs([follow(rays[0],*moves[1])],*cb(*child[1]))
  out.append({'root':initial,'window':[str(lo2),str(hi2)],'point':str(cut),'float':[float(lo2),float(cut),float(hi2)],
              'children':child,'certificate':cert})
  break
assert out
print(json.dumps({'one_step_only':True,'no_verified_interval':True,'pilot':out},indent=2))
