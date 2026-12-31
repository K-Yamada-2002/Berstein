from audit import *
from itertools import groupby
rows=[json.loads(l)for l in open('witnesses1024.jsonl')]
N=len(rows);assert N==1024
ids=[x['j']for x in rows if x['r']==6]
ranges=[]
for _,g in groupby(enumerate(ids),lambda z:z[1]-z[0]):
 a=[z[1]for z in g];ranges.append((a[0],a[-1]))
L=F('4.126042578828871934106');H=F('4.126042578828871934268')
words=[''.join(w)for w in product('123',repeat=5)]
# All initial pairs using direct rational sums independently constructed,
# and sort once to avoid repeated rational computation.
initial=[(u,v,3+interval(u)[0]+interval(v)[0],3+interval(u)[1]+interval(v)[1])for u,v in product(words,repeat=2)]
results=[]
for j,k in ranges:
 lo=L+(H-L)*j/N;hi=L+(H-L)*(k+1)/N
 queue=[(u,v)for u,v,a,b in initial if a<=hi and b>=lo]
 n0=len(queue);checked=guard=disjoint=maxd=0
 while queue:
  u,v=queue.pop();checked+=1;maxd=max(maxd,len(u),len(v))
  a,b=interval(u);c,d=interval(v)
  if 3+a+c>hi or 3+b+d<lo:disjoint+=1;continue
  w=u[::-1]+'3'+v
  if any(3+interval(w[:i][::-1])[0]+interval(w[i+1:])[0]>hi for i,z in enumerate(w)if z=='3'and i!=len(u)):
   guard+=1;continue
  assert checked<50000 and maxd<90
  if len(u)<=len(v):queue.extend((u+z,v)for z in '12')
  else:queue.extend((u,v+z)for z in '12')
 results.append(dict(indices=[j,k],bounds=[str(lo),str(hi)],initial=n0,visited=checked,guard=guard,disjoint=disjoint,max_prefix=maxd))
print(json.dumps(dict(ranges=results,total_initial_pairs=len(initial),total_visited=sum(r['visited']for r in results),total_guard=sum(r['guard']for r in results),total_disjoint=sum(r['disjoint']for r in results),max_prefix=max(r['max_prefix']for r in results)),indent=2))
