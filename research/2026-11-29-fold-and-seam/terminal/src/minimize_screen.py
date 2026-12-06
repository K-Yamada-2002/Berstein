from pathlib import Path
import json,sys
from collections import defaultdict
def test(path):
 a=json.loads(Path(path).read_text())
 F=a['forbidden'];P={s[:i]for s in F for i in range(len(s))};S=a['live_contexts']
 def Q(w):return max((p for p in P if w.endswith(p)),key=len)
 def t(s,d):
  if any(f in s+d for f in F):return None
  r=Q(s+d);return r if r in S else None
 def refine(A,L,T):
  while True:
   values={(L(s),tuple(None if (r:=T(s,d)) is None else A[r] for d in '123')) for s in A}
   M={x:i for i,x in enumerate(sorted(values,key=str))}
   B={s:M[L(s),tuple(None if (r:=T(s,d)) is None else A[r] for d in '123')] for s in A}
   if len(set(A.values()))==len(M):return B
   A=B
 B=refine(dict.fromkeys(S,0),lambda x:0,t)
 side=defaultdict(list)
 for p,j,m in a['geometry']:side[B[p],j,m].append(p)
 eq=defaultdict(list)
 for p,i in B.items():eq[i].append(p)
 return dict(forbidden=F,contexts=len(S),minimized_contexts=len(eq),sides=len(a['geometry']),merged_sides=len(side),context_equivalences=[sorted(x)for x in eq.values()if len(x)>1])
print(json.dumps([test(x)for x in sys.argv[1:]],indent=2))
