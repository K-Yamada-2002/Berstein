"""Independently use active suffix-prefix sets rather than longest-prefix lookup;
check whether the most restrictive 8-digit donor filter is itself realized."""
from pathlib import Path
from collections import deque
import sys,json
x=json.load(open(sys.argv[1]));raw=list(map(int,Path(sys.argv[2]).read_text().split()))
N,W,D,T,Q=raw[:5];assert N==x['states'];S=[raw[5+9*i:5+9*i+3]for i in range(N)];part=raw[5+9*N+W*T+1:];assert len(part)==N
B=set(x['bans']);prefix={''}|{w[:i]for w in B for i in range(1,len(w))}
def step(active,d):
 extended={p+d for p in active}
 if extended&B:return None
 return frozenset({''}|(extended&prefix))
def scan(w):
 a=frozenset({''})
 for d in w:a=step(a,d);assert a is not None
 return a
# Pair states use independently supplied physical entry old states from
# generated chart + prefix context, bound to raw entry word by scan.
roots=[(i,scan(w))for (i,p),w in zip(x['roots'],('111111','1231'))]
assert [max(a,key=len)for i,a in roots]==[p for i,p in x['roots']]
todo=list(roots);seen=set(roots);edgecount=0
for i,a in todo:
 for j,d in zip(S[i],'123'):
  if j<0:continue
  b=step(a,d)
  if b is None:continue
  edgecount+=1
  if (j,b)not in seen:seen.add((j,b));todo.append((j,b))
 if part[i]>=0:
  j=part[i];edgecount+=1
  if (j,a)not in seen:seen.add((j,a));todo.append((j,a))
p=[sorted(max(a,key=len)for j,a in seen if j==i)for i in range(N)]
assert p==x['contexts'] and len(seen)==x['context_pairs'] and edgecount==x['edges']
def words(i,n):
 out=['']
 if n:
  for j,d in zip(S[i],'123'):
   if j>=0:out.extend(d+w for w in words(j,n-1))
 return out
records=[]
for i in range(N):
 ws=words(i,8)
 bad=[{w for w in ws if any(v in pp+w for v in B)}for pp in p[i]]
 union=set().union(*bad);actual=[pp for pp,s in zip(p[i],bad)if s==union]
 records.append(dict(state=i,contexts=len(bad),distinct_bad=len({frozenset(z)for z in bad}),ordinary_words=len(ws),union_bad=len(union),realizes_universal=actual))
print(json.dumps(dict(bans=sorted(B),state_count=N,context_pairs=len(seen),edges=edgecount,affected_states=sum(bool(r['union_bad'])for r in records),unrealized_universal_states=[r['state']for r in records if not r['realizes_universal']],records=records),indent=2))
