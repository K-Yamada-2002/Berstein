"""Exact independent exhaustive endpoint search of the first binary return block."""
from itertools import product
from math import gcd
from functools import lru_cache
# Field element (a + b sqrt(3))/c, c>0; height expressed relative to 4.1.
def reduce(a,b,c):
    if c<0:a,b,c=-a,-b,-c
    assert c>0
    g=gcd(gcd(a,b),c)
    return a//g,b//g,c//g
def add(x,y):
    a,b,c=x; d,e,f=y
    return reduce(a*f+d*c,b*f+e*c,c*f)
def neg(x):return -x[0],-x[1],x[2]
def sign(a,b,c):
    if a==0:return (b>0)-(b<0)
    if b==0:return (a>0)-(a<0)
    if (a>0)==(b>0):return 1 if a>0 else -1
    u=a*a-3*b*b
    return (1 if a>0 else -1)*((u>0)-(u<0))
def cmp(x,y):return sign(*add(x,neg(y)))
@lru_cache(None)
def mob(w,x):
    a,b,c=x
    for digit in w[::-1]:
        u=a+int(digit)*c
        a,b,c=reduce(c*u,-c*b,u*u-3*b*b)
    return a,b,c
A=(-1,1,2); B=(-1,1,1)
assert cmp(mob('2',B),A)==cmp(mob('1',A),B)==0
assert cmp(A,B)<0
for digit in '12':
    assert cmp(A,mob(digit,B))<=0<=cmp(B,mob(digit,A))
# All endpoints attained by using the explicit alternating extremal tails.
def hull(w):
    X,Y=mob(w,A),mob(w,B)
    return (Y,X) if len(w)%2 else (X,Y)
C=[('12221','22112'),('1221122','2212211'),('122111112','221211111'),('122111212','221212111')]
core=(-11,0,10)
def scan(pairs):
    below=(None,[]); above=(None,[])
    n=0
    for p,q in pairs:
        n+=1
        a,b=hull(p);c,d=hull(q)
        l,h=add(add(a,c),core),add(add(b,d),core)
        if sign(*h)<0:
            score=neg(h); result=below
        elif sign(*l)>0:
            score=l;result=above
        else:raise AssertionError(('exact or straddling zero',p,q,l,h))
        best,words=result
        k=-1 if best is None else cmp(score,best)
        if k<0:
            if result is below:below=(score,[(p,q)])
            else:above=(score,[(p,q)])
        elif k==0:words.append((p,q))
    return n,below,above
W2=[''.join(w) for w in product('12',repeat=2)]
W9=[''.join(w) for w in product('12',repeat=9)]
wrong=scan((p,q) for p in W2 for q in W2 if p<=q and (p,q)!=('12','21'))
first=scan(('12'+p,'21'+q) for p in W9 for q in W9 if not any(p.startswith(a) and q.startswith(b) for a,b in C))
for name,r in [('wrong root',wrong),('first nonreturn',first)]:
    print(name,r)
assert first[1]==((-33019052,20412065,16463855434430),[('12122111212','21221212112')])
assert first[2]==((-4534208,2698625,348294185030),[('12122111211','21221212112')])
for side in [1,2]:assert cmp(wrong[side][0],first[side][0])>0
