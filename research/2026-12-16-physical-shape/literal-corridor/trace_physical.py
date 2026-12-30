"""Check whether logged universal dependencies are demanded by one literal-band path.

This audits realized words, measured slice, and absolute target intersections.
It is a diagnostic of the logged traversal only. It neither repairs coverage
with new moves nor asserts that a missing template row is intrinsically false.
"""
from corridor import *
from slice0 import denom
from collections import defaultdict,deque,Counter
from fractions import Fraction as F
import sys

@lru_cache(maxsize=10000)
def pair(w,z):
 a,b=make(w,64),make(z,64)
 A,B=denom(a),denom(b)
 return a,b,((A[0]/B[1])**2,(A[1]/B[0])**2)

def knots(a,b,j,k):
 # Outer bounds, including the exact ends of the closed band.
 l,u,v,h=heights(a,b)
 return ((64-j)*l+j*v)//64,((64-k)*u+k*h+63)//64

def intersect(*boxes):return max(a for a,b in boxes),min(b for a,b in boxes)

def main():
 J=json.loads(Path(sys.argv[1]).read_text());ext=J["ext"];n=len(J["geometry"])
 p=F(J["pitch"])
 edges=defaultdict(set)
 for line in Path(sys.argv[2]).read_text().splitlines():
  g,k,s,t,a,b,i,j,d,q,l,r=map(int,line.split())
  edges[g,k].add((s,t,a,b,i,j,d,q,l,r))
 fail=next(s for s in Path(sys.argv[3]).read_text().splitlines() if s.startswith("uncovered"))
 _,g,k,q,bits,*_=fail.split();failure=tuple(map(int,(g,k,q,bits)))
 L,R="1221111332322","1113211322323"
 stack=deque([(10638,-31,L,R,*map(lattice,V),41,42)])
 seen=set();count=Counter();examples=[]
 while stack:
  g,k,w,z,lo,hi,first,stop=stack.popleft()
  key=(g,k,w,z,lo,hi,first,stop)
  if key in seen:continue
  seen.add(key)
  count['reached']+=1
  if count['reached']>50000 or len(w)+len(z)>120:
   raise RuntimeError('literal replay cap')
  a,b,ratio=pair(w,z)
  gl,gr=divmod(g,n)
  assert J["geometry"][gl]==[a.state,len(w)%2,w[-2:]]
  assert J["geometry"][gr]==[b.state,len(z)%2,z[-2:]]
  if (g,k)==failure[:2] and ratio[0]**16<=p**(16*k+failure[2]+1) and ratio[1]**16>=p**(16*k+failure[2]):
   demand=[j for j in range(first,stop) if (failure[3]>>j)&1 and
    (lambda z:z[0]<=z[1])(intersect((lo,hi),knots(a,b,j,j+1)))]
   if demand:examples.append((w,z,demand,dec(lo),dec(hi)))
  E=edges.get((g,k),())
  if not E:count["unlogged"]+=1
  for s,t,i,j,x,y,c,q,l,r in sorted(E):
   start=max(first,i);end=min(stop,j)
   if start>=end:continue
   if ratio[0]**16>p**t or ratio[1]**16<p**s:
    count["parent_slice_pruned"]+=1;continue
   u,v=w+ext[x],z+ext[y]
   A,B,rat=pair(u,v)
   if rat[0]>p**(q+1) or rat[1]<p**q:
    count["child_bin_pruned"]+=1;continue
   target=intersect((lo,hi),knots(a,b,start,end),knots(A,B,l,r))
   if target[0]>target[1]:
    count["absolute_height_pruned"]+=1;continue
   if q>=0:
    u,v=v,u;c=(c%n)*n+c//n;q=-1-q
   stack.append((c,q,u,v,*target,l,r))
 print(json.dumps(dict(records=sum(map(len,edges.values())),failure=failure,counts=count,
  physically_requested_failure=len(examples),sample=examples[:3]),indent=2))
if __name__=="__main__":main()
