"""Independent finite rejecting graph for a rational projectivity.
The checker uses no bounded-state estimate: strict corner signs and an
acyclic one-side branching certificate alone prove no infinite contact.
"""
from fractions import Fraction as F
from pathlib import Path
from math import gcd
import json,sys
B=Path(__file__).with_name('bans.txt').read_text().splitlines()
P={w[:i] for w in B for i in range(len(w))}
def state(s):return max((p for p in P if s.endswith(p)),key=len)
def move(s,d):
 t=s+str(d)
 return None if any(t.endswith(w) for w in B) else state(t)
def mat(A,B):
 a,b,c,d=A;e,f,g,h=B
 return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def norm(H):
 return H if next(z for z in H if z)>0 else tuple(-z for z in H)
def det(H):a,b,c,d=H;return a*d-b*c
def corner_strict(H):
 a,b,c,d=H;v=[a*x+b-y*(c*x+d) for x in [F(1,4),F(4,5)] for y in [F(1,4),F(4,5)]]
 if min(v)>0:return 1
 if max(v)<0:return -1
 return 0
def child(key,side,d):
 H,s,t=key;M=(0,1,1,d)
 if side==0:
  q=move(s,d);return None if q is None else (norm(mat(H,M)),q,t)
 q=move(t,d);return None if q is None else (norm(mat((-d,1,1,0),H)),s,q)
def build(H):
 root=(norm(H),state('222'),state('222'))
 cert=[];done={};live=set()
 def visit(key,p,q):
  strict=corner_strict(key[0])
  if strict:return ['sign',strict]
  if key in done:return ['node',done[key]]
  if key in live:raise RuntimeError('contact cycle, not a rejection')
  live.add(key);side=int(p[1]>q[1]);children=[]
  for d in (1,2,3):
   nxt=child(key,side,d)
   if nxt is None:children.append(['illegal']);continue
   r,s=p,q
   if side==0:r=(p[1],p[0]+d*p[1])
   else:s=(q[1],q[0]+d*q[1])
   children.append(visit(nxt,r,s))
  live.remove(key);i=len(cert);done[key]=i;cert.append(dict(key=key,side=side,children=children));return ['node',i]
 top=visit(root,(0,1),(0,1))
 return dict(matrix=H,root=top,nodes=cert)
def verify(out):
 H=tuple(out['matrix']);assert det(H)>0 and gcd(*H)==1
 root=(norm(H),state('222'),state('222'))
 nodes=out['nodes'];seen=set()
 def decode(x):return tuple(x[0]),x[1],x[2]
 def ref(key,r,upper):
  if r[0]=='node':
   assert 0<=r[1]<upper and decode(nodes[r[1]]['key'])==key
   seen.add(r[1])
  else:assert r[0]=='sign' and r[1] in (-1,1) and corner_strict(key[0])==r[1]
 for i,n in enumerate(nodes):
  key=decode(n['key']);assert n['side'] in (0,1)
  assert len(n['children'])==3
  assert len(key[0])==4 and abs(det(key[0]))==det(H)
  for d,r in enumerate(n['children'],1):
   nxt=child(key,n['side'],d)
   if nxt is None:assert r==['illegal']
   else:ref(nxt,r,i)
 ref(root,out['root'],len(nodes))
 assert seen==set(range(len(nodes)))
 return len(nodes)
if __name__=='__main__':
 if sys.argv[1]=='--verify':
  out=json.load(open(sys.argv[2]));print(verify(out))
 else:
  H=tuple(map(int,sys.argv[1:5]));out=build(H);verify(out);print(json.dumps(out,indent=2))
