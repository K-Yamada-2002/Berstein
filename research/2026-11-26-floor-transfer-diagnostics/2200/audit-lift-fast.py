"""Validate the nominal-coordinate lift against the pinned old chart."""
import json,sys
from pathlib import Path
from itertools import product
from hashlib import sha256
name=sys.argv[1]
old=Path('old.dat').read_bytes()
assert sha256(old).hexdigest()=='cf476b7ccfb4ab2b7d83c5f07d4bfe918c5332498b8c60cf4ce93c4f277febf1'
base=Path('old.bin').read_bytes()
assert sha256(base).hexdigest()=='ad37228981e9a6c8ef275255224df159ad3538007fb5b970b5353e01bcc3207d'
m=json.loads(Path(name+'.json').read_text())
oldmeta=json.loads(Path('old.meta.json').read_text())
assert m['forbidden'][0]=='313' and len(m['forbidden'])==2
W=m['forbidden'][1]; maxlen=len(W)
D='123';N=lambda s:tuple(tuple(z) if isinstance(z,list) else z for z in s)
def decode(k):
 a,n,b=k
 return ''.join(map(str,a)),n,''.join(map(str,b))
def key(word):
 one=sorted((s for s in ('','3','31') if word.endswith(s)),key=len)[-1]
 other=max((W[:i] for i in range(maxlen) if word.endswith(W[:i])),key=len)
 return one,len(word)%2,word[-2:],other
def legal(word):return all(v not in word for v in m['forbidden'])
# Every pair of memory suffix/parity keys has a representative of length
# maxlen-1 or maxlen, or a shorter transient. This enumerates both.
# Independent finite Aho-Corasick reachability on pattern prefixes.
# Each edge is constructed by overlapping the longest possible suffix,
# which determines all other suffix matches after a single digit.
full=m['forbidden']
labels=sorted({w[:i] for w in full for i in range(len(w))},key=lambda u:(-len(u),u))
assert labels[-1]==''
def aho(u):
    return next(k for k in labels if u.endswith(k))
e={(p,d):None if any((p+d).endswith(w) for w in full) else aho(p+d)
   for p,d in product(labels,D)}
layers={('',0,'')};seen=set(layers)
while layers:
    layers={(q,1-i,(s+d)[-2:]) for p,i,s in layers for d in D if (q:=e[p,d]) is not None}-seen
    seen|=layers
want=set()
for state,par,suffix in seen:
    if len(suffix)<2:continue
    # A longer match of 3,31 or the palindrome prefix must be a suffix of state.
    rep=max((state,suffix),key=len)
    assert rep.endswith(suffix)
    z=key(rep)
    want.add((z[0],par,suffix,z[3]))
K=[tuple(k) for k in m['geometry']]
assert len(want)==len(K) and set(K)==want
ix={k:i for i,k in enumerate(K)}
ids={decode(k):i for i,k in enumerate(oldmeta['keys'])}
d0=[ids[k[:3]] for k in K]
assert m['origin']==d0
for k,w in zip(K,m['prototypes']):assert legal(w) and key(w)==k
assert m['ext']==[''.join(map(str,w)) for w in oldmeta['extensions']]
def read(t):
 u=iter(t.splitlines());header=next(u).split();N,E,l,h,T,P,_=map(int,header[1:])
 core=[next(u) for _ in range(T+P+h-l+2)]
 ret=[]
 for _ in range(N):
  width=next(u);line=next(u);size=int(line.split()[-1])
  params=[width,line]+[next(u) for _ in range(size)]
  ret.append((params,[next(u).split() for _ in range(E)]))
 assert next(u,None) is None
 return header,core,ret,(h-l+1)*T
a,x,v,b=read(old.decode())
j,y,s,k=read(Path(name+'.dat').read_text())
assert a[0]==j[0] and a[2:-1]==j[2:-1] and int(j[1])==len(K) and x==y and k==b
tested=0;discarded=0
for ii,(H,T) in enumerate(s):
 oldH,oldT=v[d0[ii]]
 assert H==oldH
 p=m['prototypes'][ii]
 for w,C,U in zip(m['ext'],T,oldT):
  valid=legal(p+w)
  if not valid:
   assert C==['-1']
   discarded+=U!=['-1']
  else:
   dd=ix[key(p+w)]
   assert U[0]==str(d0[dd]) and C==[str(dd),*U[1:]]
   tested+=1
r=Path(name+'.seed.bin').read_bytes();n=len(K);t=len(ids)
assert len(r)==n*n*b
for i,j in product(range(n),repeat=2):
 z=(i*n+j)*b;y=(d0[i]*t+d0[j])*b
 assert r[z:z+b]==base[y:y+b]
print('exact lift',n,'states',tested,'allowed moves, removed original edge count',discarded,'all band/shape/anchor/alias data preserved')
