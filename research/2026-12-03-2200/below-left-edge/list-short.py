from pathlib import Path
from itertools import combinations
from collections import Counter
import json
B={'1313','21312','311131213','312131113','3131','131212131','2121311131212'}
G=json.loads(Path('audit/W13-guard-bellman.json').read_text())
R=['111321','121331']
A=[]
for _,x,y in G['maxima']:
 a,b=(x[0]+x[1]*18)[:34],(y[0]+y[1]*18)[:34]
 A.append(a[::-1]+'3'+b)
hits=Counter()
for a in A:
 H=set()
 for n in range(3,8):
  for i in range(len(a)-n+1):
   p=a[i:i+n];q=p[::-1];z=tuple(sorted({p,q}))
   if any(b in v for b in B for v in z):continue
   if any(v in r for v in z for r in R):continue
   H.add(z)
 hits.update(H)
V=sorted((len(z[0]),-count,z) for z,count in hits.items() if count==len(A))
Path('below-w13/short.json').write_text(json.dumps([z for _,_,z in V],indent=2)+'\n')
print(len(V),Counter(n for n,_,_ in V))
print([z for n,_,z in V if n<=4])
