"""Restrict the language while retaining the proven V1 coordinate frame.
A nominal band endpoint is a coordinate, not a required allowed witness.
"""
from pathlib import Path
from collections import deque
import json,sys
name,extra=sys.argv[1:]
assert set(extra)<=set('123') and extra==extra[::-1] and '22' not in extra
bans=('313',extra)
m=json.loads(Path('old.meta.json').read_text())
def w(l):return ''.join(map(str,l))
K=[(w(s),p,w(y)) for s,p,y in m['keys']]
orig={k:i for i,k in enumerate(K)}
ext=list(map(w,m['extensions']))
def state(w):
 suf=next(p for p in ['31','3',''] if w.endswith(p))
 more=next(p for n in reversed(range(len(extra))) if w.endswith(p:=extra[:n]))
 return (suf,len(w)%2,w[-2:],more)
def legal(w):return not any(w.endswith(b) for b in bans)
todo=[''];view={state('')}
for v in todo:
 for d in '123':
  t=v+d;k=state(t)
  if legal(t) and k not in view:todo.append(t);view.add(k)
reps={state(v):v for v in todo if len(v)>=2}
X=sorted(reps);ix={k:i for i,k in enumerate(X)}
old_ix=[orig[k[:3]] for k in X]
z=iter(Path('old.dat').read_text().splitlines())
h=next(z).split()
_,ms,e,L,H,T,p,_=h
E,L,H,T,P=map(int,(e,L,H,T,p))
B=H-L+1
keep=[next(z) for _ in range(T+P+B+1)]
sec=[]
for a in K:
 head=[next(z),next(z)]
 n=int(head[-1].split()[-1])
 head.extend(next(z) for _ in range(n))
 sec.append((head,[next(z) for _ in range(E)]))
assert next(z,None) is None
out=[" ".join([h[0],str(len(X)),*h[2:-1],"0"]),*keep]
for s,g in zip(X,old_ix):
 head,rows=sec[g];out.extend(head)
 v=reps[s]
 for u,row in zip(ext,rows):
  t=v+u
  if row=='-1' or any(vv in t for vv in bans):
   out.append('-1');continue
  k=state(t);r=row.split();assert old_ix[ix[k]]==int(r[0])
  out.append(' '.join([str(ix[k]),*r[1:]]))
f=Path(name+'.dat');f.write_text('\n'.join(out)+'\n')
a=Path('old.bin').read_bytes();N=B*T;S=len(K)
bits=b''.join(a[(s*S+t)*N:(s*S+t+1)*N] for s in old_ix for t in old_ix)
Path(name+'.seed.bin').write_bytes(bits)
print(len(X),len(bits),sum(bits),len(out))
# Include shape information in the existing chain scanner, but retain
# the old broad [1/4,4/5] reversed-head range, not the tight new compiler J.
meta=dict(geometry=X,prototypes=[reps[k] for k in X],forbidden=list(bans),ext=ext,grid=T,
     pitch=m['base'],width=H,depth=m['length'],spine=m['spine'],
     shape_steps=0,seed_words=[],legacy_ref=True,origin=[*old_ix])
Path(name+'.json').write_text(json.dumps(meta,indent=2)+'\n')
