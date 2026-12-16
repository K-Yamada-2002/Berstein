"""Pilot: propagate absolute target pieces, not full abstract atoms or bins.

Every accepted step is an interval cover by inward endpoint hulls of legal
descendants. A completed finite depth proves only containment in these hulls,
not L/M inclusion. The finite policy may fail even if another cover works.
"""
from corridor import *
from itertools import product
from collections import Counter
import argparse

@lru_cache(maxsize=12000)
def prefixes(w,d):
 z=[make(w,64)]
 all=z.copy()
 for _ in range(d):
  z=[t for a in z for t in arms(a,64)]
  all+=z
 return tuple(all)

def menu(w,z,total,trim,lo,hi,rule):
 L=prefixes(w,min(total,4));R=prefixes(z,min(total,4))
 out=[]
 for a,b in product(L,R):
  l=len(a.word)-len(w);r=len(b.word)-len(z)
  if not 0<l+r<=total:continue
  if rule=='both' and not (l and r):continue
  if rule=='balance' and ((L[0].width>=R[0].width and not l) or (R[0].width>L[0].width and not r)):continue
  x,u,v,y=heights(a,b)
  if x>hi or y<lo:continue
  left=((64-trim)*u+trim*y+63)//64
  right=(trim*x+(64-trim)*v)//64
  if left<=right:out.append((left,right,a.word,b.word))
 return sorted(out)

def cover(out,lo,hi):
 ans=[];idx=0
 while lo<hi:
  best=None
  while idx<len(out) and out[idx][0]<=lo:
   t=out[idx];idx+=1
   if t[1]>lo and (best is None or t[1]>best[1]):best=t
  if best is None:return None,lo
  new=min(hi,best[1]);ans.append((best[2],best[3],lo,new));lo=new
 return ans,lo

def main():
 ap=argparse.ArgumentParser()
 ap.add_argument('--total',type=int,default=4)
 ap.add_argument('--rule',choices=['unconstrained','balance','both'],default='balance')
 ap.add_argument('--trim',type=int,default=1)
 ap.add_argument('--levels',type=int,default=10)
 ap.add_argument('--limit',type=int,default=12000)
 o=ap.parse_args()
 nodes=[("1221111332322","1113211322323",*map(lattice,V))]
 rec=[]
 for d in range(o.levels):
  new=[];fail=[];hist=Counter()
  for w,z,a,b in nodes:
   out=menu(w,z,o.total,o.trim,a,b,o.rule)
   jobs,miss=cover(out,a,b)
   if jobs is None:
    fail.append([w,z,dec(a),dec(b),dec(miss),len(out)]);continue
   for p,q,*_ in jobs:hist[len(p)-len(w),len(q)-len(z)]+=1
   new+=jobs
   if len(new)>o.limit:break
  rec.append(dict(d=d+1,nodes=len(nodes),children=len(new),failed=len(fail),
    added_digits={'/'.join(map(str,k)):v for k,v in sorted(hist.items())},
    first_failure=fail[0] if fail else None))
  if fail or len(new)>o.limit:break
  nodes=new
 print(json.dumps(rec,indent=2))
if __name__=="__main__":main()
