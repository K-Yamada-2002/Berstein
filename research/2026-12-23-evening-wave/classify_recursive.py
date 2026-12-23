"""Explore safe symmetric strongly connected supergraphs of Wave at 7-memory.
Every proper strongly connected supergraph has a simple excursion of new
edges from the current live vertex set back to it. Recursing through ALL
safe excursions is exhaustive if the queue empties. Negative sets are
monotone: a supergraph containing a negative set has the same witness.
"""
import sys,json,time
from pathlib import Path
from itertools import product
from fractions import Fraction as F
from collections import deque
# Import pure definitions of the discovery script (no main execution).
p=Path(__file__).with_name('classify_wave7.py');src=p.read_text().split('# Enumerate paths which leave')[0]
# expected argv: repo,7,threshold,out,seed,L
exec(compile(src,str(p),'exec'))
initial=compact(old);assert initial==old
outside=sorted(ALL-initial);index={w:i for i,w in enumerate(outside)}
def mask(words):
 z=0
 for w in words:
  if w in index:z|=1<<index[w]
 return z
def edges(z):return [w for i,w in enumerate(outside)if (z>>i)&1]
def graph(z):return initial|set(edges(z))
def excursions(E):
 V={w[:-1] for w in E};ans=set()
 def visit(v,P,seen):
  for d in ALPH:
   w=v+d
   if w in E:continue
   u=w[1:];Q=P+(w,)
   if u in V:ans.add(mask(Q+tuple(w[::-1]for w in Q)))
   elif u not in seen:visit(u,Q,seen|{u})
 for v in sorted(V):visit(v,(),{v})
 return ans
source=json.loads(output.with_name('classify-wave7.json').read_text());assert set(source['base'])==BASE and F(source['target'])==T
no={mask(r['add']):r['witness']for r in source['rejections']};yes={mask(r['add'])for r in source['steps'][0]['accepted']};seen={0}|yes
# Maximal current accepted masks and obligations. Descending size-first later
# ensures useful maxima become available early.
Q=deque(sorted(yes,key=lambda z:-z.bit_count()));done={0};leaves=set()
neg_checks=0;path_checks=0;new_no=0;start=time.monotonic();cap=float(sys.argv[7]);
# Index obstructions by one edge so subset checks can skip most blockers.
# Test only blockers that can fit into union via bit-mask comparisons.
no_index={}
for b in no:
 key=(b&-b).bit_length()-1;no_index.setdefault(key,[]).append(b)
def blocked(z):
 u=z
 while u:
  k=(u&-u).bit_length()-1;u&=u-1
  if any(b&z==b for b in no_index.get(k,())):return True
 return False
while Q and time.monotonic()-start<cap:
 z=Q.popleft();E=graph(z);any_safe=False;paths=excursions(E);capped=False
 for a in sorted(paths,key=lambda x:(x.bit_count(),x)):
  y=z|a;assert y!=z;path_checks+=1
  if y in seen:any_safe=True;continue
  if blocked(y):continue
  ans=audit(graph(y),T);neg_checks+=1
  if ans['safe']:
   seen.add(y);Q.append(y);any_safe=True
  else:
   assert 'witness'in ans,ans
   no[y]=ans['witness'];key=(y&-y).bit_length()-1;no_index.setdefault(key,[]).append(y);new_no+=1
  if time.monotonic()-start>=cap:capped=True;break
 if capped:Q.appendleft(z);break
 done.add(z)
 if not any_safe:leaves.add(z)
 if len(done)%10==0:print('done',len(done),'queued',len(Q),'seen',len(seen),'leaves',len(leaves),'audits',neg_checks,'paths',path_checks,'new_no',new_no,'elapsed',round(time.monotonic()-start,1),flush=True)
record=dict(base=sorted(BASE),target=str(T),complete=not Q,seen=[edges(z)for z in sorted(seen)],done=[edges(z)for z in sorted(done)],queue=[edges(z)for z in Q],leaves=[dict(edges=len(initial)+z.bit_count(),extra=edges(z),bans=mins(graph(z)),safety=audit(graph(z),T)) for z in sorted(leaves)],additional_negative=[dict(add=edges(z),witness=w)for z,w in no.items()if z.bit_count() and z not in {mask(r['add']) for r in source['rejections']}],elapsed=time.monotonic()-start,stats=dict(path_checks=path_checks,audits=neg_checks,new_no=new_no))
output.write_text(json.dumps(record,indent=2)+'\n');print('finished',record['complete'],len(done),len(Q),len(leaves),record['stats'],record['elapsed'],flush=True)
