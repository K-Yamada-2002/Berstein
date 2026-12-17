"""Independent witness verifier; consumes words, never uses finder or chart code."""
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import product
from math import isqrt
from pathlib import Path
import json, sys

S = 10**62
B = json.loads(Path('research/2026-12-15-wide-step/ridge.json').read_text())['bans']
N = max(map(len, B)) - 1
G = (F(isqrt(5*S*S)-S,2*S), F(isqrt(5*S*S)+1-S,2*S))
DONOR = ('12211111211213113112112211311211','1113211223111331222111121211213')
Q = F('1.145865534'), F('1.145865536')
E = F(1,10**24)
START = F('4.3435429833264623233192389128368')
STOP = F('4.3435429833264623233421384604801')

def legal(w):
    return not any(b in w for b in B)

@lru_cache(None)
def continuation(s, descending):
    out = []
    for _ in range(78):
        for d in ('321' if descending else '123'):
            if legal(s+d): break
        else:
            raise ValueError('dead state')
        out.append(d)
        s = (s+d)[-N:]
        descending = not descending
    return ''.join(out)

def cf(w):
    a,b=S//4,4*S//5
    for d in reversed(w):
        j=int(d)*S
        a,b=S*S//(j+b),-(-S*S//(j+a))
    return a,b

@lru_cache(100000)
def attained(w, context=''):
    if not legal(context+w): raise ValueError('illegal prefix')
    ext=continuation((context+w)[-N:], len(w)%2==0)
    return tuple(F(n,S) for n in cf(w+ext))

def turn(x):
    return minmax((v-g)*(1+g*g)/(1+g*v) for v,g in product(x,G))

def minmax(xs):
    t=list(xs)
    return min(t),max(t)

def scale(x,y):
    return minmax(u*v for u,v in product(x,y))

def phys(w,v):
    x,y=attained(w),attained(v)
    return tuple(3+a+b for a,b in zip(x,y))

def tang(w,v):
    x,y=turn(attained(w,'111')),scale(turn(attained(v,'111')),Q)
    return tuple(a+b for a,b in zip(x,y))

def fden(w,g):
    c,d=0,1
    for j in w: c,d=d,c+int(j)*d
    return c*g+d

def main(src):
    A='122111112212122131111'+'2312'+'1'*6
    B='1113211232132112111111'+'3'+'1'*8
    q = minmax((fden(A,g)/fden(B,h))**2 for g,h in product(G,G))
    assert Q[0]<q[0]<=q[1]<Q[1]
    assert F('1.1458655349676919')<q[0]<=q[1]<F('1.1458655349676920')
    specs=[(START,STOP,E,13412,'348444cf8a954e091be0021866a74bbae584ef93b519bb2a7b809263d2a2c6c1'),
           (-F('.006'),-F('.00229'),F('2e-7'),10862,'a4fc22166853ed004dd61db784f101fe0232c0f21262bdc526353f24619a5842'),
           (F('.00229'),F('.006'),F('2e-7'),10869,'96c5457e2940bafa3ee7d81197b83de37b13559bfe0f589cf5584e37a70e445d')]
    with open(src) as f:
        for j,(start,stop,e,n,sha) in enumerate(specs):
            front=start; digest=sha256(); intervals=[]
            for k in range(n):
                tag,w,v=next(f).strip().split('\t')
                assert tag==('t' if j else 'p')
                if j:
                    assert w.startswith('111') and v.startswith('111')
                    lo,hi=tang(w[3:],v[3:])
                else:
                    assert w.startswith(DONOR[0]) and v.startswith(DONOR[1])
                    lo,hi=phys(w,v)
                    assert lo>F('4.343461952988399153')
                intervals.append((hi-e,lo+e))
                digest.update(f'{w}/{v}\n'.encode())
            assert digest.hexdigest()==sha
            for lo,hi in sorted(intervals):
                if lo<=front: front=max(front,hi)
            assert front>=stop
            print(j,n,sha,flush=True)
        assert not f.read()
if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    main(sys.argv[1])
