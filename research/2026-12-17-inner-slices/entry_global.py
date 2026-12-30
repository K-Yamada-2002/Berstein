"""Outer entry atlas for the literal tangent model, using raw CF cylinders."""
import json
from functools import lru_cache
from fractions import Fraction as F
from itertools import product
from sys import argv
from hashlib import sha256
from collections import Counter
import independent_witness as v

Q=F('1.1458655349676919'),F('1.1458655349676920')
a='122111112212122131111'+'2312'+'1'*6
b='1113211232132112111111'+'3'+'1'*8
r=[(v.fden(a,x)/v.fden(b,y))**2 for x,y in product(v.G,repeat=2)]
assert Q[0]<min(r)<=max(r)<Q[1]
# Safe domain invariant; greedy endpoint theorem is not needed.
assert F(1,4) <= 1/(3+F(4,5)) <= 1/(1+F(1,4)) <= F(4,5)
S=10**26

def raw_exact(w):
    a,b=F(1,4),F(4,5)
    for d in reversed(w): a,b=1/(int(d)+b),1/(int(d)+a)
    return a,b

EXACT=False

@lru_cache(120000)
def side(i,w):
    if EXACT:
        a,b=raw_exact(w)
        t=((a-v.G[1])*(1+v.G[1]**2)/(1+v.G[1]*a),
           (b-v.G[0])*(1+v.G[0]**2)/(1+v.G[0]*b))
    else:
        a,b=v.cf(w)
        t=v.turn((F(a,v.S),F(b,v.S)))
    if i: t=v.scale(t,Q)
    return t[0]*S//1, -(-t[1]*S//1)

@lru_cache(30000)
def children(w):
    return tuple(w+d for d in '123' if v.legal('111'+w+d))

def check(root,L,U,depth,budget):
    # A cap only adds a possible entry, never removes one.
    count=0
    todo=[root]
    while todo:
        w,z=todo.pop()
        count+=1
        a,b=side(0,w);c,d=side(1,z)
        if b+d<L or a+c>U: continue
        if count>=budget or len(w)+len(z)>=depth: return ['retained',count,w,z]
        if b-a>=d-c:
            todo.extend((j,z) for j in children(w))
        else:
            todo.extend((w,j) for j in children(z))
    return ['excluded',count]

def enumerate_roots(sign):
    for k, (a,b) in product(range(1 if sign==1 else 2,7,2),product('123',repeat=2)):
        if a+b=='11': continue
        words='1'*k+a,'1'*k+b
        if all(v.legal('111'+w) for w in words): yield f'{k}/{a}{b}',words

def atlas(parts=64,depth=30,budget=10000):
    # Exact bounds for first non-1 in the basic domain.
    words=[a+b+c for a,b,c in product('23','123','123') if v.legal('111'+a+b+c)]
    X=[v.turn(tuple(F(j,v.S) for j in v.cf(w))) for w in words]
    m=-max(y for x,y in X); M=-min(x for x,y in X)
    # Raw cylinders may use a wider bound than the original paper's .415.
    assert m>F('.188') and M<F('.423')
    alpha=v.G[1]**2
    assert m-Q[1]*alpha*M>F('.006')
    assert (1+Q[1])*M*alpha**7<F('.00229')
    lo,hi=F('.00229'),F('.006')
    out={}
    for sign in (-1,1):
        tags=dict(enumerate_roots(sign))
        bounds=sorted(sign*(lo+(hi-lo)*j/parts) for j in range(parts+1))
        rows={}
        for tag,words in tags.items():
            res=[]
            for i in range(parts):
                x,y=bounds[i:i+2]
                res.append(check(words,x*S//1,-(-y*S//1),depth,budget))
            rows[tag]=res
        masks=[[tag for tag,vs in rows.items() if vs[i][0]=='retained'] for i in range(parts)]
        # A missed band, if any, requires a standalone verified receipt.
        out[sign]={'possible':masks,'checks':sum(x[1] for v in rows.values() for x in v)}
    return out

if __name__=='__main__':
    EXACT='--fraction' in argv
    args=[int(s) for s in argv[1:] if s!='--fraction']
    data=atlas(*args)
    for d in data.values():
        masks=d.pop('possible')
        d['sha256']=sha256(json.dumps(masks,separators=(',',':')).encode()).hexdigest()
        d['tile_counts']=dict(sorted(Counter(t for row in masks for t in row).items()))
        d['n_tiles']=len(masks)
        d['min_per_tile']=min(map(len,masks))
        d['every_tile']=sorted(set.intersection(*(set(row) for row in masks)))
    print(json.dumps(data,indent=2))
