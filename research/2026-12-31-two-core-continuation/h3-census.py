"""Candidate third-rule flag census. Comparing the old projection of the
remaining active core with a stricter *necessary* full-word projection.
No verification of coverage is assumed."""
from pathlib import Path
import sys,json,time
from collections import Counter,defaultdict
from hashlib import sha256
root=Path('../reserved/research').resolve();sys.path.insert(0,str(root/'2026-12-28-escape'))
import audit_landings as a
folder=Path('../rescache/state');C=a.Chart(folder);conf=json.load(open('h3-width.json'));n=2
allow={(s,t,b):v for k,s,t,b,v in conf['allowed']if k==n}
_,src,word=conf['records'][n]['case'];w=tuple(map(int,word));assert w==tuple(map(int,'112131123'));post=(2,)
T=defaultdict(list);j=src
for s,d in enumerate(w):
 for t in C.ends(j):
  if C.adj[t][d-1]<0 or s>=3 and not any((s,t,b)in allow for b in range(a.N)):continue
  T[len(w)-s,t].append((s,C.interval(t,w[s:]),C.interval(t,w[s:]+post)))
 j=C.adj[j][d-1]
start=time.monotonic();counts=Counter();coarse=Counter();rows=Counter();h=sha256();h0=sha256();cells=set();all0=set()
with open('h3-new-flags.txt','wb')as out,open('h3-core-only.txt','wb')as raw:
 for file in ('bres','lowres'):
  with (folder/file).open('rb')as f:
   for line in f:
    if file=='lowres' and not line.startswith((b'3 ',b'4 ')):continue
    p,i,*band=map(int,line.split());g,b=divmod(i,a.W);left,right=divmod(g//2,a.N);r=C.ratio[b:b+2]
    for side,(t,o) in enumerate(((left,right),(right,left))):
     for s,outer,tight in T.get((p,t),()):
      if s>=3:
       u=allow.get((s,t,o),0)
       if(u*a.Q<r[0]*a.U if side else u*r[1]<a.Q*a.U):continue
      opp=C.partner(o,0 if side else g%2)
      for l,h1 in zip(band[::2],band[1::2]):
       for z in range(l,h1):
        v=f'{i} {z} {side} {s} 2\n'.encode()
        b0=a.feasible(r,side,g%2,outer,opp,z);b1=a.feasible(r,side,g%2,tight,opp,z);assert not b1 or b0
        if b0:raw.write(v);h0.update(v);coarse[s]+=1;all0.add((i,z))
        if b1:out.write(v);h.update(v);counts[s]+=1;cells.add((i,z))
print(json.dumps(dict(new_flags=sum(counts.values()),core_only=sum(coarse.values()),full_word_counts=dict(counts),core_only_counts=dict(coarse),new_cells=len(cells),core_cells=len(all0),full_hash=h.hexdigest(),core_hash=h0.hexdigest(),wall=time.monotonic()-start),indent=2))
