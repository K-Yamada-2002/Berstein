#!/usr/bin/env python3
"""Independent direct vertex and witness replay of the strict sloped donor example.
No polygon clipping or discovery code. Frozen candidate table is NOT closed.
"""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import json,sys
G=Path(sys.argv[1]).read_text().splitlines();n,U=map(int,G[0].split());n0,a,b,r,s,m=G[1].split()
a,b,r,s=map(lambda x:F(int(x),U),(a,b,r,s))
pl=r*(b-a)/(2+r*(b+a));ph=s*(b-a)/(2+s*(b+a))
def multiply(A,B):
 return [[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def transpose(A):return list(map(list,zip(*A)))
def W(w):
 M=[[F(1),F(0)],[F(0),F(1)]]
 for d in map(int,w):M=multiply(M,[[0,1],[1,d]])
 return M
def normalized(w):
 return multiply(multiply([[2,-a-b],[0,b-a]],W(w)),[[b-a,b+a],[0,2]])
words={}
for row in G[2:2+int(m)]:
 i,w,*v=row.split();v=list(map(int,v))
 if i=='0' and w!='~':
  assert W(w)==[v[:2],v[2:]] and w not in words
  words[w]=normalized(w)
words['']=[[1,0],[0,1]]
assert len(words)==19
with open(sys.argv[2],'rb') as f:
 Q,Z,q0,z0=f.readline().decode().split();Q,Z=int(Q),int(Z);q0,z0=F(q0),F(z0);M=f.read()
assert Q==16 and Z==96 and len(M)==4*Q*Z and set(M)<={0,1}
dx=(1-2*q0)/Q;dz=2*z0/Z
def bit(s,x,y,t):return M[(((s*Q+x)*Z+y)*2+t)]
def physicalH(r,t,q,z,sign):
 e=(-1)**sign
 A=(t*(1-q)+r*e*q-r*t*z)/(1-e*r*t)
 return [[A,1-q],[e*q,z-e*A]]
def mapstate(H,w,v,sign):
 g=multiply(multiply(transpose(words[w]),H),words[v]);e=(-1)**len(w);eps=(-1)**(len(w)+len(v)+sign)
 A,B=g[0];C,D=g[1];den=e*(B+eps*C)
 if den<=0:return None
 X=(e*eps*C/den-q0)/dx
 Y=(e*(D+eps*A)/den+z0)/dz
 return int(eps<0),X,Y
def strips(s,x):
 run=[];b=None
 for i in range(2*Z+1):
  v=i<2*Z and bit(s,x,i//2,i%2)
  if v and b is None:b=i
  if not v and b is not None:
   # Lower and upper endpoints linear on each slab
   # at u=0 and u=1: (floor(k/2),ceil(k/2)) for triangle boundary index.
   run.append(((F(b//2),F((b+1)//2)),(F(i//2),F((i+1)//2))))
   b=None
 return run
R=[[strips(s,x) for x in range(Q)] for s in range(2)]
# Chosen child strip: sign0, X in [2,7], X+59 <=Y<=X+81.
for x in range(2,7):assert any(l[0]<=x+59<=x+81<=h[0] and l[1]<=x+1+59<=x+1+81<=h[1] for l,h in R[0][x])
# Parent rectangle (sign1, X-grid=7..8, Y-grid=54..55), both triangles present.
assert bit(1,7,54,0) and bit(1,7,54,1)
qbox=(q0+7*dx,q0+8*dx);zbox=(-z0+54*dz,-z0+55*dz)
margins=[]
for r,t,q,z in product((pl,ph),(pl,ph),qbox,zbox):
 H=physicalH(r,t,q,z,1)
 assert abs(H[0][0])<min(H[0][1],abs(H[1][0]))
 c,x,y=mapstate(H,'','2',1);assert c==0
 margins.append((x-2,7-x,y-x-59,x+81-y))
assert min(a for row in margins for a in row)>0
# The ratio and projected coordinates are fractional linear in each variable
# after clearing positive 1-e*r*t. 16-corner inequalities prove them over box.
# Independently check negative at a short rational witness, enumerating all
# ordered word/identity pairs and every possible minimal integer q rectangle.
def check_rect(X,Y,t):
 x0,x1=min(X),max(X);y0,y1=min(Y),max(Y)
 if not(0<=x0<=x1<=Q and 0<=y0<=y1<=Z):return False
 # If X is constant on an integer boundary, either adjacent slab may supply it.
 ll=(x0).__floor__();hh=(x1).__ceil__()
 choices=[(ll,hh)] if ll<hh else [(ll-1,ll),(ll,ll+1)]
 for q0_,q1_ in choices:
  if 0<=q0_<q1_<=Q and all(any(max(l)<=y0 and y1<=min(h) for l,h in R[t][i]) for i in range(q0_,q1_)):return True
 return False
def fail_rect(q,z):
 assert qbox[0]<=q<=qbox[1] and zbox[0]<=z<=zbox[1]
 counts=[0,0,0];total=0
 for w,v in product(words,repeat=2):
  if not w and not v:continue
  total+=1
  V=[mapstate(physicalH(r,t,q,z,1),w,v,1) for r,t in product((pl,ph),repeat=2)]
  if any(p is None for p in V):counts[0]+=1;continue
  ss={t for t,x,y in V};assert len(ss)==1
  X=[x for t,x,y in V];Y=[y for t,x,y in V];t=ss.pop()
  if check_rect(X,Y,t):return None
  if min(X)<0 or max(X)>Q or min(Y)<0 or max(Y)>Z:counts[1]+=1
  else:counts[2]+=1
 assert sum(counts)==total==360
 return counts
# Exact witness coordinates rounded from independent polygon residual centroid;
# round until all 360 uniform rectangular donors fail by direct corner test.
witnesses=[]
for p in sys.argv[3:]:
 data=json.load(open(p));q,z=map(F,data['parts'][0]['witness_qz'])
 assert not data['covered'];res=None
 for pow in range(4,16):
  d=10**pow;u=F(round(q*d),d);v=F(round(z*d),d)
  if qbox[0]<u<qbox[1] and zbox[0]<v<zbox[1]:
   counts=fail_rect(u,v)
   if counts:
    res={'q':str(u),'z':str(v),'q_decimal':float(u),'z_decimal':float(v),'uniform_rectangular_donors':0,
         'failure_counts':[counts[0],counts[1],counts[2]]}
    break
 assert res is not None
 witnesses.append(res)
print(json.dumps({'parent_sign':1,'parent_q':[str(x) for x in qbox],'parent_z':[str(x) for x in zbox],
 'child_move':['','2'],'child_sign':0,'child_grid_strip':[2,7,1,59,1,81],
 'minimum_vertex_margins':[str(min(x[i] for x in margins)) for i in range(4)],
 'margin_decimal':[float(min(x[i] for x in margins)) for i in range(4)],
 'witnesses':witnesses},indent=2))
