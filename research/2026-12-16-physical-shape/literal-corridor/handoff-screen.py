"""Check necessary normalized handoff conditions for the lifted forest."""
from reuse_tree import chart
from collections import defaultdict,Counter
from functools import cache
from pathlib import Path
import json,sys

def load(fn):
 return json.loads(Path(fn).read_text())
def main():
 T=load(sys.argv[1]);B=defaultdict(set);G=set();result=Counter();skipped=0
 @cache
 def get(w,z,a,b):
  try:return chart(w,z,a,b)
  except AssertionError:return None
 for l,r,a,b,P in T:
  for w,z in P:
   q=get(w,z,a,b)
   if q is None:skipped+=1;continue
   g,x,y=q
   G.add(g[:2]);B[g].add((x,y))
 for l,r,a,b,P in T:
  q=get(l,r,a,b)
  if q is None:result['undecided_ratio_edge']+=1;continue
  g,x,y=q
  R=B[g]
  result['labels']+=int(g[:2] in G)
  result['bin']+=int(bool(R))
  result['optimistic_containment']+=int(any(p[0]<=x[1] and y[0]<=q[1] for p,q in R))
  result['inward_containment']+=int(any(p[1]<=x[0] and y[1]<=q[0] for p,q in R))
 print(len(T),'known geometry bins',len(B),'skipped ancestor requests',skipped,dict(result))
if __name__=='__main__':main()
