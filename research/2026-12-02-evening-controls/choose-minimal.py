from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import sys,json
p=Path(sys.argv[1]); n=Path(sys.argv[2]).stat().st_size
ys={int(k):set(map(int,r)) if b=='pass' else None for k,b,*r in (l.split() for l in (p/'first-test.txt').read_text().splitlines())}
z=[]
for r in json.load(open(p/'minimum.json')):
 a,i,b=r[-3:];g,k=r[-5:-3]
 d=[ys[j] for j in range(i,i+b-a+1)]
 if not all(x is not None for x in d):continue
 reach=set().union(*d)
 cost=(len(reach), b-a+1,abs(k),max(map(len,r[2:4])),i,r)
 z.append(cost)
z.sort();seen=set();u=[]
for cost in z:
 *c,r=cost; a,i,b=r[-3:];glevel=r[4]
 if glevel in seen:continue
 seen.add(glevel); u.append(cost)
 if len(u)==6:break
for j, x in enumerate(u):
 *cost,r=x;a,i,b=r[-3:]
 m=bytearray(n);m[i:i+b-a+1]=b'\1'*(b-a+1)
 (p/f'near-{j}.bin').write_bytes(m)
 (p/f'near-{j}.json').write_text(json.dumps(dict(cost=cost,row=r))+'\n')
print(json.dumps(dict(graph=str(p),trials=len(ys),admitted=sum(x is not None for x in ys.values()),grafts=len(z),selected=u)))
