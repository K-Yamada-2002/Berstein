from fractions import Fraction as F
from functools import cache
from itertools import product
from pathlib import Path
import json,sys
J=F(5,19),F(19,24)
assert all(J[0]<=1/(n+J[1])<=1/(n+J[0])<=J[1] for n in [1,2,3])
l,h=map(F,sys.argv[1:3]);limit=int(sys.argv[3])
rows=[('','')]
@cache
def box(w):
 a,b=J
 for d in reversed(w):a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
out=[]
def valid(a,b):
 x,y=box(a);u,v=box(b);gate=min(h,3+y+v)
 if max(l,3+x+u)>gate:return False
 word=a[::-1]+'3'+b
 return all(3+box(word[:i][::-1])[0]+box(word[i+1:])[0]<=gate
            for i,c in enumerate(word) if c=='3' and i!=len(a))
for i in range(1,limit+1):
 rows=[(a+x,b+y) for a,b in rows for x,y in product('123',repeat=2) if valid(a+x,b+y)]
 out.append(len(rows))
 print(i,len(rows),flush=True)
if len(sys.argv)>4:
 raw=[json.loads(x)for x in Path(sys.argv[4]).read_text().splitlines() if '"nodes"' in x]; expect=[x['nodes']for x in raw[:limit]]
 assert expect==out,(expect,out)
