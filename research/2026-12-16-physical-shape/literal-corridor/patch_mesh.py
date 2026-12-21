"""Refine only holes left by attained witnesses, never assert hull inclusion."""
from corridor import *
from find_donor import witness_cover
import bisect,sys

def input_rows(p):
 for line in Path(p).read_text().splitlines():
  a,b,c,d,w,z=line.split()
  yield int(a),int(b),int(c),int(d),w,z

def witness_neighborhoods(xs,eps):
 return ((q-eps,p+eps) for a,b,c,d,_,_ in xs for p,q in ((a,b),(c,d)) if p+eps>=q-eps)

class Index:
 def __init__(self,xs):
  self.xs=sorted(xs,key=lambda r:r[0])
  self.ls=[x[0] for x in self.xs]
  self.n=1<<(len(self.xs)-1).bit_length()
  self.mx=[0]*(self.n*2)
  for i,x in enumerate(self.xs):self.mx[self.n+i]=x[3]
  for i in range(self.n-1,0,-1):self.mx[i]=max(self.mx[i*2],self.mx[i*2+1])
 def at(self,lo,hi):
  n=bisect.bisect_right(self.ls,hi)
  stack=[(1,0,self.n)]
  while stack:
   k,a,b=stack.pop()
   if a>=n or self.mx[k]<lo:continue
   if b==a+1:
    yield self.xs[a];continue
   mid=(a+b)//2
   stack.append((2*k,a,mid));stack.append((2*k+1,mid,b))

def find_point(index,lo,hi,cap=4500):
 roots=index.at(lo,hi)
 visits=0
 for *_,w,z in roots:
  stack=[(make(w,64),make(z,64))]
  while stack:
   a,b=stack.pop()
   visits+=1
   if visits>cap:return None,visits
   l,u,v,h=heights(a,b)
   if h<lo or l>hi:continue
   if lo<=l<=u<=hi or lo<=v<=h<=hi:return (l,u,v,h,a.word,b.word),visits
   if max(len(a.word),len(b.word))>=40:continue
   if a.width>=b.width:
    stack.extend((t,b) for t in reversed(arms(a,64)))
   else:stack.extend((a,t) for t in reversed(arms(b,64)))
 return None,visits

def main():
 eps=lattice(sys.argv[2]); lo,hi=map(lattice,V)
 xs=list(input_rows(sys.argv[1])); ix=Index(xs)
 gaps=union(witness_neighborhoods(xs,eps),lo,hi)
 print("initial misses",len(gaps),"largest",max((q-p for p,q in gaps),default=0)/S,flush=True)
 candidates=[]; fails=[]; visits=0
 for p,q in gaps:
  here=p
  while here<q:
   # Both endpoints of the interval returned by find_point are certified
   # real extremes; one of them is in this target. Prefer forward progress.
   x,n=find_point(ix,here,here+eps//2)
   visits+=n
   if x is None:
    x,n=find_point(ix,here-eps//2,here+eps*3//4)
    visits+=n
   if x is None:
    fails.append((here,q));break
   candidates.append(x)
   a,b,c,d,*_=x
   choices=[l+eps for l,h in ((a,b),(c,d)) if h-eps<=here<l+eps]
   assert choices
   here=max(choices)
 print("visits",visits,"added",len(candidates),"failed",len(fails),flush=True)
 rest=union(witness_neighborhoods(xs+candidates,eps),lo,hi)
 print("misses",len(rest),"largest",max((q-p for p,q in rest),default=0)/S,flush=True)
 if not rest and len(sys.argv)>3:
  endpoint,path=witness_cover(xs+candidates,lo,hi,eps)
  assert endpoint>=hi
  Path(sys.argv[3]).write_text("\n".join(f"{w} {z} {e}" for a,b,w,z,e in path)+"\n")
  print("selected endpoint witnesses",len(path),flush=True)

if __name__=="__main__":main()
