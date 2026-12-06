"""Rank selective distant-rival suffix restrictions by static cost on the exact base graph."""
from pathlib import Path
import json,sys
from functools import cache
from collections import defaultdict
from hashlib import sha256

src=sys.argv[1]; R=json.loads(Path(sys.argv[2]).read_text()); ws=[x[2] for x in R['words']]
raw=Path(src+'.dat').read_text().splitlines(); m=json.loads(Path(src+'.json').read_text())
h=raw[0].split(); n,e,L,H,T,P=map(int,h[1:7]); W=m['ext']; keys=tuple(map(tuple,m['geometry']));orig=tuple(m['forbidden'])
def pre(B):return {w[:i] for w in B for i in range(len(w))}
def ctx(w,P):return max((p for p in P if w.endswith(p)),key=len)
def legal(w,B):return all(q not in w for q in B)
cc=pre(orig);idx={k:i for i,k in enumerate(keys)}; lastlen=len(keys[0][2])
pos=1+T+P+H-L+2; available=[]
for i in range(n):
 z=int(raw[pos+1].split()[-1]); at=pos+2+z
 available.append([j for j,r in enumerate(raw[at:at+e]) if j and r!='-1'])
 pos=at+e
assert pos==len(raw)
def restrictions(B):
 qq=pre(B)
 qs=defaultdict(set);stack=[('',0,'',''),('',1,'','')];seen=set(stack)
 while stack:
  a,par,last,q=stack.pop()
  if (a,par,last) in idx: qs[idx[a,par,last]].add(q)
  for d in '123':
   if not legal(a+d,orig) or not legal(q+d,B):continue
   x=(ctx(a+d,cc),1-par,(last+d)[-lastlen:],ctx(q+d,qq))
   if x not in seen:seen.add(x);stack.append(x)
 jumps={(i,j) for i,A in enumerate(available) for j in A if not qs[i] or any(not legal(z+W[j],B) for z in qs[i])}
 return len(jumps), sum(map(len,qs.values())), sha256(str(sorted(jumps)).encode()).hexdigest()[:16]

candidates=set()
for k in range(9,len(ws[0])+1):
 for i in range(len(ws[0])-k+1):
  w=ws[0][i:i+k]
  if "31113" not in w:continue
  B=tuple(sorted({w,w[::-1]}))
  if all(any(b in w for b in B)for w in ws):candidates.add(B)
out=[]
for B in sorted(candidates):
 cost,st,h=restrictions(B)
 out.append(dict(bans=list(B),drops=cost,variants=st,pattern=h))
out.sort(key=lambda x:(x['drops'],x['variants'],len(x['bans'][0])))
print(json.dumps(out,indent=2))
