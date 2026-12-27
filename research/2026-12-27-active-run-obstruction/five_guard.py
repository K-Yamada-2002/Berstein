from pathlib import Path
import sys,json
from collections import defaultdict
from fractions import Fraction as F
p=Path(sys.argv[1]).resolve()/'2026-12-25-unranked-four-guard';sys.path.insert(0,str(p));import check as c
adj=c.chart_data()
families=[[(17,'1121311231'),(17,'1131211231'),(32,'32113121123'),(32,'321121311231'),(32,'3231323132')]]
records=[]
for w in families:
 c.WORDS=tuple(w);nodes,edges=c.machine(adj)
 out=defaultdict(list)
 for i,d,j in edges:
  out[('R',i)].append((d,('R',j)));out[('L',j)].append((d,('L',i)))
 for i,word,j in [(1,'11111131231',32),(32,'13213111111',1)]:
  cur=('L',i)
  for k,d in enumerate(word):
   nxt=('R',j)if k==len(word)-1 else ('S',i,k);out[cur].append((int(d),nxt));cur=nxt
 live=set(out)
 while True:
  n={i for i in live if any(j in live for d,j in out[i])}
  if n==live:break
  live=n
 A=10**45;idx={s:k for k,s in enumerate(sorted(live))};V=[(0,A)]*len(idx)
 ev=[(idx[i],d,idx[j])for i in idx for d,j in out[i]if j in idx]
 for _ in range(95):
  nxt=[(A,0)]*len(idx)
  for i,d,j in ev:
   a,b=V[j];l,h=nxt[i];nxt[i]=(min(l,A*A//(d*A+b)),max(h,-(-A*A//(d*A+a))))
  V=nxt
 val,i,j=max((3*A+V[idx['L',i]][1]+V[idx['R',j]][1],i,j)for i,d,j in edges if d==3 and ('L',i)in idx and ('R',j)in idx)
 def image(w,pair):
  a,b,c0,d=c.matrix(map(int,w));x,y=map(lambda z:F(z,A),pair);v=[(a*z+b)/(c0*z+d)for z in (x,y)];return min(v),max(v)
 fixed=3+image('213111111',V[idx['R',1]])[1]+image('1',V[idx['R',32]])[1]
 top=max(F(val,A),fixed)
 r=dict(words=w,states=len(nodes),edges=len(edges),upper=c.decimal_bound(top,40,True),fixed=c.decimal_bound(fixed,40,True),max_edge=[i,j])
 records.append(r);print(r,flush=True)
Path('five-guard.json').write_text(json.dumps(records,indent=2)+'\n')
