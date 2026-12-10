"""Check a guarded point net independently at a directed integer scale."""
import json,sys
from collections import Counter,defaultdict
from pathlib import Path
from math import isqrt
D=1<<130
S=D*D
z=isqrt(2*S)-D
def step(x,j):
 a,b=x;return (S//(D*j+b),-(-S//(D*j+a)))
def ends(w):
 a,b=z,z+1;V=[(a,b)]
 for c in w:V.append(step(V[-1],int(c)))
 return V
def validate(w,bans,L,H):
 left,right=ends(w),ends(w[::-1])[::-1]
 rows=[(3*D+left[i][0]+right[i+1][0],3*D+left[i][1]+right[i+1][1],i) for i,j in enumerate(w) if j=='3']
 a,b=max(x[0] for x in rows),max(x[1] for x in rows);assert a*10**15>L*D and b*10**15<H*D
 marks=[]
 for x,y,i in rows:
  if x!=a or any(xx!=i and yy>=x for _,yy,xx in rows):continue
  l,r=w[:i][::-1],w[i+1:]
  if any(k in a+'2'*max(map(len,bans)) for k in bans for a in (l,r)):continue
  marks.append((l,r))
 return marks
def main():
 lo=4099995000000000; mesh=200000
 for fn in sys.argv[1:]:
  p=Path(fn); bans=p.stem.split('=')[0][8:].split(','); hist=[Counter() for _ in range(4)]; by=defaultdict(set)
  with p.open() as f:
   h=json.loads(next(f)); seen=set(); q=0
   for line in f:
    i,w=line.split(); i=int(i);assert 0<=i<50000 and i not in seen;seen.add(i)
    V=validate(w,bans,lo+i*mesh,lo+(i+1)*mesh);q+=bool(V)
    for l,r in V:
     for k in range(3,7):
      if min(len(l),len(r))<k:continue
      root='/'.join(sorted((l[:k],r[:k])))
      hist[k-3][root]+=1;by[root].add(i)
  assert len(seen)==h['found']
  print(json.dumps(dict(file=str(p.name),bans=bans,stated=h,unique_guard_compatible=q,top=[x.most_common(8) for x in hist],deep_chain={r:len(s) for r,s in by.items() if len(s)>=45000})))
if __name__=='__main__':main()
