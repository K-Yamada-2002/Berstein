"""Find a small set of shorter active-word restrictions with a useful guard.
Numerical ranking uses outward dyadic cap, independently exact replay later.
No row or protection certificate is established."""
import sys,json,time,itertools
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
p=Path(sys.argv[1]).resolve()/'2026-12-25-unranked-four-guard';sys.path.insert(0,str(p));import check as c
adj=c.chart_data();base=tuple((17,'11213112313'),) if False else ((17,'11213112313'),(17,'11312112313'),(32,'32113121123'),(32,'321121311231'))
c.WORDS=base;nodes,edges=c.machine(adj)
A=10**28
active10=[(str(s),w)for s,w,t in json.load(open('active10.json'))]
# Pre-index which retained nodes contain a completed length-10 path as suffix.
bad={}
for s,w in active10:
 ww=tuple(map(int,w));s=int(s);bad[s,w]={k for k,(_,v,h)in enumerate(nodes)if len(v)>=10 and v[-10:]==ww and h[len(v)-10]==s}
# Cap of kept graph: exact outward dyadic DP, 58 steps; may overbound by tiny truncation error.
def cap(banned,edge_bans=()):
 removed=set().union(*(bad[x]for x in banned)) if banned else set()
 edge_bans=set(edge_bans);e=[(i,d,j)for i,d,j in edges if i not in removed and j not in removed and (i,d,j) not in edge_bans]
 out=defaultdict(list)
 for i,d,j in e:
  out[('R',i)].append((d,('R',j)));out[('L',j)].append((d,('L',i)))
 for i,w,j in [(1,'11111131231',32),(32,'13213111111',1)]:
  cur=('L',i)
  for k,d in enumerate(w):
   nxt=('R',j)if k==len(w)-1 else ('S',i,k);out[cur].append((int(d),nxt));cur=nxt
 live=set(out)
 while True:
  z={i for i in live if any(j in live for d,j in out[i])}
  if z==live:break
  live=z
 ix={s:k for k,s in enumerate(sorted(live))};V=[(0,A,0,A)]*len(ix)
 es=[(ix[i],d,ix[j])for i in ix for d,j in out[i]if j in ix]
 for _ in range(64):
  n=[(A,A,0,0)]*len(ix)
  for i,d,j in es:
   ml,mh,ML,MH=V[j];a,b,c0,d0=n[i]
   n[i]=(min(a,A*A//(d*A+MH)),min(b,-(-A*A//(d*A+ML))),max(c0,A*A//(d*A+mh)),max(d0,-(-A*A//(d*A+ml))))
  V=n
 eligible=[(i,j)for i,d,j in e if d==3 and ('L',i)in ix and ('R',j)in ix]
 lo=max(3*A+V[ix['L',i]][2]+V[ix['R',j]][2]for i,j in eligible)
 hi=max(3*A+V[ix['L',i]][3]+V[ix['R',j]][3]for i,j in eligible)
 return lo,hi,len(removed)

# Keep the original long restrictions, the first state17 shortening and
# the new state32 short word. Allow 1131211231, but forbid selected literal
# next digits on that active prefix, including non-active outgoing edges.
fixed=[(17,'1121311231'),(32,'3231323132')]
target=(17,'1131211231')
marked=bad[target]
edges_after=[(i,d,j)for i,d,j in edges if i in marked]
print('target nodes',len(marked),'outgoing',[(i,d,j)for i,d,j in edges_after],flush=True)
res=[]
for k in range(4):
 for subset in itertools.combinations((1,2,3),k):
  bans=[e for e in edges_after if e[1]in subset]
  lo,hi,removed=cap(fixed,bans)
  res.append(dict(digits=subset,removed_edges=len(bans),lower=str(F(lo,A)),upper=str(F(hi,A)),lower_decimal=float(F(lo,A)),upper_decimal=float(F(hi,A))))
ref=cap(fixed+[target])
print('ref',float(F(ref[1],A)),flush=True)
Path('context-next.json').write_text(json.dumps(dict(fixed=fixed,target=target,marked_nodes=sorted(marked),edges=edges_after,reference=[str(F(ref[0],A)),str(F(ref[1],A))],results=res),indent=2)+'\n')
for x in res:print(x,flush=True)
