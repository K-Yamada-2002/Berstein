"""Find a small set of shorter active-word restrictions with a useful guard.
Numerical ranking uses outward dyadic cap, independently exact replay later.
No row or protection certificate is established."""
import sys,json,time,itertools
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
p=Path('../berstein/research/2026-12-25-unranked-four-guard').resolve();sys.path.insert(0,str(p));import check as c
adj=c.chart_data();base=tuple((17,'11213112313'),) if False else ((17,'11213112313'),(17,'11312112313'),(32,'32113121123'),(32,'321121311231'))
c.WORDS=base;nodes,edges=c.machine(adj)
A=10**28
active10=[(str(s),w)for s,w,t in json.load(open('active10.json'))]
# Pre-index which retained nodes contain a completed length-10 path as suffix.
bad={}
for s,w in active10:
 ww=tuple(map(int,w));s=int(s);bad[s,w]={k for k,(_,v,h)in enumerate(nodes)if len(v)>=10 and v[-10:]==ww and h[len(v)-10]==s}
# Cap of kept graph: exact outward dyadic DP, 58 steps; may overbound by tiny truncation error.
def cap(banned):
 removed=set().union(*(bad[x]for x in banned)) if banned else set()
 e=[(i,d,j)for i,d,j in edges if i not in removed and j not in removed]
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
# Keep the other two reductions; replace the largest flag contributor.
fixed=[(32,'3231323132'),(17,'1131211231')]
old=(17,'1121311231')
keys=sorted(k for k,v in bad.items()if v and k not in fixed)
ref=cap(fixed+[old]);results=[];start=time.monotonic()
for w in keys:
 y=cap(fixed+[w]);results.append(dict(word=w,lower=str(F(y[0],A)),upper=str(F(y[1],A)),removed=y[2],strictly_above_reference=y[0]>ref[1]))
 if len(results)%16==0:print(len(results),time.monotonic()-start,flush=True)
Path('one-replacement-exact.json').write_text(json.dumps(dict(fixed=fixed,reference=old,reference_interval=[str(F(ref[0],A)),str(F(ref[1],A))],results=sorted(results,key=lambda r:F(r['lower']))),indent=2)+'\n')
print([r for r in results if not r['strictly_above_reference']],flush=True)
