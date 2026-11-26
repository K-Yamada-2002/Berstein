"""Exact set differences of two monotone steps, not numerical exclusion."""
from pathlib import Path
from collections import Counter
import json,sys
G=json.loads(Path(sys.argv[1]).read_text());N=len(G['geometry']);W=G['width'];T=G['grid'];B=2*W+1
def test(a,b):
 hi,lo=map(lambda p:Path(p).read_bytes(),(a,b))
 assert len(hi)==len(lo)==N*N*B*T
 bins=Counter();geo=Counter();ts=Counter();resurrect=0;joint=0
 for i,(o,n) in enumerate(zip(hi,lo)):
  if (o and not n):
   g,v=divmod(i,B*T);k,t=divmod(v,T)
   k-=W;bins[k]+=1;geo[g]+=1;ts[t]+=1
  elif n and not o:resurrect+=1
  elif o and n:joint+=1
 assert not resurrect
 edges=lambda q:sum(v for k,v in bins.items() if abs(k)>=q)
 print(dict(fromRows=hi.count(1),toRows=lo.count(1),lost=sum(bins.values()),outer10=edges(W-9),
            outer30=edges(W-29),binRange=(min(bins),max(bins)),binsMost=bins.most_common(6),
            geomsMost=geo.most_common(6),bandMost=ts.most_common(6),joint=joint))
test(*sys.argv[2:4])
