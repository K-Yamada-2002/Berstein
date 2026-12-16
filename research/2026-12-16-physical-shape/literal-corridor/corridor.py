"""Sparse directed-rounded scans of a physical CF sum (Python 3 stdlib only)."""
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
import argparse, json, os
S=10**48

def lattice(x):
 from fractions import Fraction
 y=Fraction(x)*S
 assert y.denominator==1
 return y.numerator

B=set(json.loads(Path(os.environ.get("CORRIDOR_BANS",Path(__file__).with_name("ridge.json"))).read_text())["bans"])
P=sorted({b[:i] for b in B for i in range(len(b))}, key=lambda p:(-len(p),p))
def context(w): return next(s for s in P if w.endswith(s))
D={s:[(j,context(s+j)) for j in "123" if not any(b in s+j for b in B)] for s in P}
assert all(D.values())
J=(S//4,4*S//5)
assert all(J[0]*(j*S+J[1])<=S*S<=J[1]*(j*S+J[0]) for j in (1,2,3))
assert all(j*S+J[1]<(j+1)*S+J[0] for j in (1,2))
ROOT=("1221111","1113211")
BAD=("1221111331111","11132113231111")
NEG=("122111133111121213","1113211323111112121")
V=("4.34369025529755","4.34369025529785")

def step(matrix,j):
 a,b,c,d=matrix
 return b,a+j*b,d,c+j*d

def matrix(w):
 m=(1,0,0,1)
 for c in w:m=step(m,int(c))
 return m

def project(m,x,ceil=False):
 a,b,c,d=m
 v=(a*x+b*S)*S
 den=c*x+d*S
 assert den>0
 return (v+(den-1 if ceil else 0))//den

def image(m,x,y):
 a,b,c,d=m
 if a*d<b*c:x,y=y,x
 return project(m,x),project(m,y,True)

@lru_cache(None)
def tail(s,lo,depth):
 m=(1,0,0,1)
 for i in range(depth):
  j,s=D[s][-1 if (i%2==0)==lo else 0]
  m=step(m,int(j))
 return image(m,*J)

@dataclass(frozen=True,slots=True)
class Arm:
 word: str
 state: str
 mat: tuple
 ends: tuple
 @property
 def width(self):return self.ends[3]-self.ends[0]

def arm(w,s,m,n):
 x=image(m,*tail(s,len(w)%2==0,n))
 y=image(m,*tail(s,len(w)%2==1,n))
 assert x[1]<=y[0] or x[0]<=y[1]
 return Arm(w,s,m,x+y)

def make(w,depth):
 assert not any(b in w for b in B)
 return arm(w,context(w),matrix(w),depth)

@lru_cache(maxsize=200000)
def arms(a,n):
 return tuple(arm(a.word+j,s,step(a.mat,int(j)),n) for j,s in D[a.state])

def heights(a,b):
 return tuple(3*S+x+y for x,y in zip(a.ends,b.ends))

def union(xs,lo,hi):
 spans=sorted((max(lo,a),min(hi,b)) for a,b in xs if a<=hi and b>=lo and a<=b)
 top=lo
 missing=[]
 for a,b in spans:
  if a>top:missing.append((top,a))
  top=max(b,top)
 if top<hi:missing.append((top,hi))
 return missing

def scan(root=ROOT,skip=None,band=V,depth=19,tail_depth=64,limit=2500000,width=0):
 lo,hi=map(lattice,band)
 stack=[(make(root[0],tail_depth),make(root[1],tail_depth))]
 found=[]; counts={"nodes":0,"used":0,"pruned":0,"skip":0}
 while stack:
  a,b=stack.pop()
  counts["nodes"]+=1
  if counts["nodes"]>limit:raise RuntimeError("node cap")
  l,u,v,h=heights(a,b)
  if h<lo or hi<l:
   counts["pruned"]+=1;continue
  if skip and a.word.startswith(skip[0]) and b.word.startswith(skip[1]):
   counts["skip"]+=1;continue
  dl,dr=(depth,depth) if isinstance(depth,int) else depth
  aa=(len(a.word)<dl);bb=(len(b.word)<dr)
  if (not aa and not bb) or (width and h-l<=width):
   found.append((l,u,v,h,a.word,b.word))
   continue
  if aa and (not bb or a.width>=b.width):
   stack.extend((t,b) for t in reversed(arms(a,tail_depth)))
  else:stack.extend((a,t) for t in reversed(arms(b,tail_depth)))
 counts["used"]=len(found)
 return counts,found

def nearest_upper_mesh(xs,lo,hi):
 # Both endpoints of every rectangle are sums of greedy, attained extrema.
 # Use outward intervals [a,b], [c,d] for those points and take the largest
 # of the endpoint distances and the half-separation of consecutive points.
 ys=sorted(set((i,j) for a,b,c,d,_,_ in xs for i,j in ((a,b),(c,d))))
 if not ys:return None
 def bound(t):
  return min(max(abs(a-t),abs(b-t)) for a,b in ys)
 defects=[2*bound(lo),2*bound(hi)]
 defects.extend(b1-a0 for (a0,b0),(a1,b1) in zip(ys,ys[1:]) if b1>=lo and a0<=hi)
 return (max(defects)+1)//2

def dec(x):
 return str(x//S)+"."+str(x%S).zfill(48)

def summarize(count,xs,band):
 lo,hi=map(lattice,band)
 outer=union(((i,j) for i,_,_,j,_,_ in xs),lo,hi)
 inner=union(((i,j) for _,i,j,_,_,_ in xs),lo,hi)
 mesh=nearest_upper_mesh(xs,lo,hi)
 near=sorted(xs,key=lambda r:(-min(r[2]-hi,lo-r[1]),r[-2:]))
 return dict(**count,outer_gaps=len(outer),largest_outer_gap=dec(max((b-a for a,b in outer),default=0)),
  inner_misses=len(inner),attained_radius=dec(mesh) if mesh is not None else None,
  hull_covers_entire_band=sum(a<=lo and hi<=b for _,a,b,_,_,_ in xs),
  top=([near[0][-2],near[0][-1]] if near else None))

if __name__=="__main__":
 p=argparse.ArgumentParser()
 p.add_argument("--depth",type=int,default=19)
 p.add_argument("--tail-depth",type=int,default=64)
 p.add_argument("--limit",type=int,default=2500000)
 p.add_argument("--width",default="0")
 p.add_argument("--mode",choices=["regression","other","all","macro"],default="other")
 p.add_argument("--root",nargs=2,default=ROOT)
 p.add_argument("--band",nargs=2,default=V)
 p.add_argument("--save")
 o=p.parse_args()
 root=NEG if o.mode=="regression" else tuple(o.root)
 skip=BAD if o.mode=="other" else None
 c,xs=scan(root,skip,o.band,o.depth,o.tail_depth,o.limit,lattice(o.width))
 print(json.dumps(summarize(c,xs,o.band),indent=2))
 if o.save:Path(o.save).write_text("\n".join(" ".join(map(str,x)) for x in xs)+"\n")
