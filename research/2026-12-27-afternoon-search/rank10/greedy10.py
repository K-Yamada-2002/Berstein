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
 ix={s:k for k,s in enumerate(sorted(live))};V=[(0,A)]*len(ix)
 es=[(ix[i],d,ix[j])for i in ix for d,j in out[i]if j in ix]
 for _ in range(64):
  n=[(A,0)]*len(ix)
  for i,d,j in es:
   l,h=V[j];a,b=n[i];n[i]=(min(a,A*A//(d*A+h)),max(b,-(-A*A//(d*A+l))))
  V=n
 v,i,j=max((3*A+V[ix['L',i]][1]+V[ix['R',j]][1],i,j)for i,d,j in e if d==3 and ('L',i)in ix and ('R',j)in ix)
 # fixed noncentral 3 below4.2 for all candidates (base proof).
 return v,i,j,len(removed)
# Greedy prefer reducing maximum; in tie use # removed graph vertices as proxy.
keys=sorted(k for k,v in bad.items()if v)
selected=[];old=cap(selected);start=time.monotonic();rec=[]
for it in range(16):
 if old[0]<int(F('4.31178')*A):break
 pool=[]
 for w in keys:
  if w in selected:continue
  y=cap(selected+[w]);pool.append((y[0],y[3],w,y))
 x=min(pool);selected.append(x[2]);old=x[3]
 print(it,x[2],str(F(old[0],A)),float(F(old[0],A)),old[1:],time.monotonic()-start,flush=True)
 rec.append(dict(add=x[2],selected=selected[:],bound=str(F(old[0],A)),edge=old[1:3],removed=old[3]))
 Path('greedy10.json').write_text(json.dumps(rec,indent=2)+'\n')
