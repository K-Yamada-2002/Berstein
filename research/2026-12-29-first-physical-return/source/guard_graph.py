from fractions import Fraction as F
import json,sys
from collections import deque,defaultdict
from audit_support import mat
q=json.load(open(sys.argv[1]));N=q['labels'].index('*');mem=max(map(len,q['bans']))-1
assert set(q['bans'])=={w[::-1] for w in q['bans']}
# Literal legality check for ordinary quotient. It suffices to
# enumerate suffix contexts of length max_ban-1 plus actual representatives.
todo=deque((i,w) for i,w in enumerate(q['labels'][:N]));seen=set()
while todo:
 i,w=todo.popleft();w=w[-mem:]
 if (i,w) in seen:continue
 seen.add((i,w));assert not any(b in w for b in q['bans'])
 for d,j in enumerate(q['edges'][i],1):
  x=w+str(d);ok=not any(b in x for b in q['bans'])
  assert ok==(j>=0)
  if ok:assert j<N;todo.append((j,x))
contexts_count=len(seen)
# Verify all relevant reverse paths have unlimited continuation.
A=[defaultdict(list) for _ in range(N)];B=[defaultdict(list) for _ in range(N)]
for i,row in enumerate(q['edges'][:N]):
 for d,j in enumerate(row,1):
  if j>=0:A[i][d].append(j);B[j][d].append(i)
assert all(A) and all(B)
def greedy(g,i,n=90):
 states={i};w=[]
 for k in range(n):
  d=(min if k%2==0 else max)(d for i in states for d in g[i])
  states={j for i in states for j in g[i].get(d,())};assert states
  w.append(str(d))
 w=''.join(w);a,b,c,d=mat(w)
 lo,hi=sorted(((a*x+b)/(c*x+d) for x in (F(1,4),F(4,5))))
 return w,lo,hi
cases=[]
for i in range(N):
 for j in A[i].get(3,[]):
  u,l,h=greedy(B,i);v,m,n=greedy(A,j)
  cases.append((3+h+n,3+l+m,i,j,u,v))
cases.sort(reverse=True);hi,lo,i,j,u,v=cases[0]
cap=F(sys.argv[2]);assert hi<cap
# Terminal states can pad to the all-2 ordinary loop.
n=len(q['charts']);loop=next(i for i,row in enumerate(q['edges']) if row[1]==i)
seen={loop};depth=0
while True:
 old=set(seen);seen|={i for i,row in enumerate(q['edges']) if any(j in seen for j in row)}
 if old==seen:break
 depth+=1
assert len(seen)==n
print(json.dumps(dict(cases=len(cases),ordinary_states=N,context_pairs=contexts_count,maximum=[str(lo),str(hi)],cap=str(cap),max_center=[i,j],left=u,right=v,pad=depth),indent=2))
