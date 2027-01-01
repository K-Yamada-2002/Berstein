#!/usr/bin/env python3
"""Independent bilinear-form history pressure. Different read policy
(test derivative ratio at 5/7), separate suffix automaton and forms.
Weights use actual retained suffix (longer of graph context and
explicit digit history), independent exact integer power test."""
from fractions import Fraction as F
from functools import lru_cache
from fiber_context_blocks import build,ratio,certify,S
from pathlib import Path
import sys,json,time

@lru_cache(maxsize=None)
def factor(h,d,power,upper):
 lo,hi=ratio(h)
 q=1/(int(d)+(lo if upper else hi))
 n=power.denominator;m=power.numerator
 target_num=S**n*q.numerator**m
 target_den=q.denominator**m
 # Integer search on floor scale; no evaluating a transcendental power.
 l,r=0,S+1
 while r-l>1:
  mid=(l+r)//2
  if mid**n*target_den<=target_num:l=mid
  else:r=mid
 assert l**n*target_den<=target_num<r**n*target_den
 return r if upper else l

def expand(base,contexts,m,power,upper,limit):
 todo=[(0,'','')];idx={todo[0]:0};G=[]
 for i,l,r in todo:
  H,s,t=contexts[i]
  # Both stored contexts are exact suffixes of the actual same arm.
  ls=max((s,l),key=len);rs=max((t,r),key=len)
  row=[]
  for j,left,d in base[i]:
   h=ls if left else rs
   k=(j,(h+d)[-m:],r)if left else(j,l,(h+d)[-m:])
   if k not in idx:idx[k]=len(todo);todo.append(k)
   row.append((idx[k],factor(h,d,power,upper)))
  assert row
  G.append(row)
  if len(todo)>limit:raise RuntimeError("budget, no proof")
 print("alt history",len(todo),factor.cache_info(),file=sys.stderr,flush=True)
 return G

if __name__=='__main__':
 q=F(sys.argv[1]);bans=Path(sys.argv[2]).read_text().split();arms=sys.argv[3:5]
 m=int(sys.argv[5]);upper=bool(int(sys.argv[6]));limit=int(sys.argv[7]);powers=sys.argv[8:]
 base,ctx,st=build(q,bans,arms,limit)
 out=[]
 for d in powers:
  s=F(d);G=expand(base,ctx,m,s,upper,limit)
  r=dict(power=str(s),history=m,upper=upper,vertices=len(G),**certify(G,s,upper));out.append(r);print(r,file=sys.stderr,flush=True)
 print(json.dumps(dict(q=str(q),bans=sorted(bans),arms=arms,base=st,tests=out),indent=2))
