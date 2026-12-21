"""Necessary-condition screen for reuse of a literal tree as abstract rows."""
from corridor import *
from slice0 import denom
from collections import Counter
from fractions import Fraction as F
import math,sys

def chart(w,z,a,b):
 L,R=make(w,72),make(z,72)
 A,B=denom(L),denom(R)
 q=((A[0]/B[1])**2,(A[1]/B[0])**2)
 if q[0]>1:
  L,R=R,L;q=1/q[1],1/q[0]
 p=F(509,500)
 k=math.floor(math.log(float(q[0]),float(p)))
 assert p**k<q[0]<=q[1]<p**(k+1)
 g=lambda x:(x.state,len(x.word)%2,x.word[-2:])
 l,u,v,h=heights(L,R)
 # Outer bound on the location of each target endpoint, in units of hull width.
 def unit(x):
  z=[F(x-y,t-y) for y in (l,u) for t in (v,h)]
  return min(z),max(z)
 return (g(L),g(R),k),unit(a),unit(b)

def main():
 D=json.loads(Path(sys.argv[1]).read_text());assert D['scale']==S
 root=D['root']
 intnodes=[];leaves=[]
 def walk(w,z,a,b,node):
  op,*args=node
  if op=='split':
   m,L,R=args;walk(w,z,a,m,L);walk(w,z,m,b,R)
  elif op=='move':
   intnodes.append(chart(w,z,a,b))
   p,q,n=args;walk(p,q,a,b,n)
  else:leaves.append(chart(w,z,a,b))
 walk(*root,*map(lattice,D['band']),D['tree'])
 hist=Counter()
 for g,a,b in leaves:
  SAME=[(x,y) for h,x,y in intnodes if g==h]
  hist['same_geometry']+=any(g[:2]==h[:2] for h,_,_ in intnodes)
  hist['same_geometry_and_bin']+=bool(SAME)
  hist['also_target_outer_contained']+=any(x[0]<=a[1] and b[0]<=y[1] for x,y in SAME)
  hist['also_target_inward_contained']+=any(x[1]<=a[0] and b[1]<=y[0] for x,y in SAME)
 print(len(intnodes),len(leaves),dict(hist))
if __name__=='__main__':main()
