"""Invariant nonconvex backwards shape ranges; no change to state indexing."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as Q
from collections import defaultdict
import json,sys
stem=sys.argv[1];depth=int(sys.argv[2]);m=json.loads(Path(stem+'.json').read_text())
assert not m.get('legacy_ref'), "use native shape identification"
words=m['forbidden'];J=Q('0.2637'),Q('0.7914')
D=2**48
P=sorted({v[:i] for v in words for i in range(len(v))},key=lambda p:(-len(p),p))
keys=[tuple(k) for k in m['geometry']]
ids={k:i for i,k in enumerate(keys)}
mem=len(keys[0][-1])
def key(word):
    return next(p for p in P if word.endswith(p)),len(word)%2,word[-mem:]
def fold(w,z):
    for d in reversed(w):z=1/(int(d)+z)
    return z
def image(w,b):
    u,v=[fold(w,x) for x in b]
    return min(u,v),max(u,v)
def join(I):
    a=[]
    for l,r in sorted(I):
        if a and a[-1][1]>=l:a[-1]=(a[-1][0],max(r,a[-1][1]))
        else:a.append((l,r))
    return a
pre=defaultdict(list)
for i,w in enumerate(m['prototypes']):
    assert key(w)==keys[i] and not any(b in w for b in words)
    for d in '123':
        if any(b in w+d for b in words):continue
        pre[ids[key(w+d)]].append((d,i))
base=[image((p if len(p)>=mem else w)[::-1],J) for p,_,w in keys]
seed=defaultdict(list)
def add_seed(w):
    i=ids.get(key(w));y=fold(w[::-1],Q(0))
    if i is not None and base[i][0]<=y<=base[i][1]:seed[i].append((y,y))
    return i,y
for w in m['seed_words']:add_seed(w)
N=len(keys)
def apply(U):
    return [join(seed[i]+[image(d,z) for d,j in pre[i] for z in U[j]]) for i in range(N)]
def contained(A,B):
    return all(any(x<=l<=r<=y for x,y in B) for l,r in A)
U=[[u] for u in base]
for _ in range(m['shape_steps']):
    V=apply(U)
    U=[[(a[0][0],a[-1][1])] if a else [base[i]] for i,a in enumerate(V)]
assert all(contained(a,b) for a,b in zip(apply(U),U))
for w in sys.argv[3:]:
    i=ids.get(key(w));y=fold(w[::-1],Q(0))
    if i is None or not contained([(y,y)],U[i]):
        print("unbound physical history",w,i);continue
    seed[i].append((y,y))
for _ in range(depth):
    V=apply(U)
    assert all(contained(a,b) for a,b in zip(V,U))
    U=V
assert all(a and contained(b,a) for a,b in zip(U,apply(U)))
o=dict(depth=depth,words=words,seed={str(i):[[str(x),str(y)] for x,y in a] for i,a in seed.items()},
       union=[[[str(x),str(y)] for x,y in a] for a in U])
Path(stem+f".shape-{depth}.json").write_text(json.dumps(o,indent=2))
lines=[str(len(U))]
for a in U:
    lines.append(str(len(a))+' '+' '.join(f'{(D*x).__floor__()} {(D*y).__ceil__()}' for x,y in a))
data='\n'.join(lines)+'\n'
Path(stem+".dat.shapes").write_text(data)
print("components",sum(map(len,U)),"max",max(map(len,U)),"sha256",sha256(data.encode()).hexdigest())
for w in sys.argv[3:]:
 i=ids.get(key(w));y=fold(w[::-1],Q(0))
 print("root",w,i,i is not None and contained([(y,y)],U[i]))
