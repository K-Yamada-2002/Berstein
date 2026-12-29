"""Standalone exact literal proof: branch all allowed digits, greedy CF enclosures."""
from fractions import Fraction as F
from math import isqrt
from functools import lru_cache
from pathlib import Path
import json
B=json.load(open(Path(__file__).with_name('bans.json')))
assert len(B)==41
def children(w):return [d for d in '123' if not any((w+d).endswith(v) for v in B)]
def follow(w,tail):
    for d in tail:
        assert d in children(w)
        w+=d
    return w
assert follow('222','2'*30) and follow('111','323111'*10)
M=10**50
def radical(n):
    a=isqrt(n*M*M);return F(a,M),F(a+1,M)
alpha=tuple(x-1 for x in radical(2))
m=tuple((2*x-7)/11 for x in radical(26))
s=tuple((2*x-7)/5 for x in radical(26))
lam=tuple(51+10*x for x in radical(26))
@lru_cache(maxsize=None)
def enclose(w,maximize):
    # Extreme finite path, ordering by alternating digits; if no successors
    # the greedy branch terminates at an outer bound (safe for all live paths).
    seed=w[:3];z=w
    for i in range(50):
        opts=children(z[-10:]);assert opts
        z+=min(opts) if ((len(z)-len(seed))%2==0)==maximize else max(opts)
    l,h=F(1,4),F(4,5)
    for d in reversed(z[3:]):l,h=1/(int(d)+h),1/(int(d)+l)
    return h if maximize else l
def delta(x,y,r):return (x-y)/((1+r*x)*(1+r*y))
@lru_cache(maxsize=None)
def diff(w):
    c,r=(alpha,(alpha[0]-F(1,10**9),alpha[1]+F(1,10**9))) if w.startswith('222') else (m,s)
    a,b=enclose(w,False),enclose(w,True)
    assert 0<a<=b<1
    # Delta monotone in first/second argument; derivative wrt shape has opposite sign.
    return min(delta(a,c[1],t) for t in r),max(delta(b,c[0],t) for t in r)
# Strict minimum: every first departure positive.
u='111';depart=[]
for d in '323111':
    for e in children(u):
        if e!=d:depart.append((u[3:]+e,diff(u+e)[0]))
    u=follow(u,d)
assert len(depart)==9 and min(x[1] for x in depart)>F('0.0000437')
# V loop cuts must really have the same suffix language (not mere legal repetition).
prefixes={w[:i] for w in B for i in range(len(w))}
state=lambda w:max((v for v in prefixes if w.endswith(v)),key=len)
assert state('111')==state(u)
assert state('222')==state('2222')
T0,T1=F('221.735'),F('221.745');E0,E1=F('0.0000309088'),F('0.0000309096')
todo=[('222','111')];leaves=[];inner=0;depth=0;gap=None
while todo:
    x,y=todo.pop();a,b=diff(x);c,d=diff(y);c=max(0,c)
    lo,hi=a+T0*c+E0,b+T1*d+E1
    if lo>0 or hi<0:
        g=lo if lo>0 else -hi
        gap=g if gap is None else min(gap,g)
        leaves.append({'left':x[3:],'right':y[3:],'sign':1 if lo>0 else -1,'margin':str(g)})
        depth=max(depth,len(x)+len(y)-6);continue
    assert len(x)+len(y)<100
    inner+=1;assert inner<10000
    # Choose different sweep heuristic: compare right uncertainty with mean T.
    if b-a>(T0+T1)/2*(d-c):
        todo.extend((x+z,y) for z in children(x))
    else:
        todo.extend((x,y+z) for z in children(y))
# Extend for arbitrary second shape; use n>=2 to fit the narrower T margin.
assert lam[0]>101 and F(2217375,10000)/(1+F(2,101**4))>T0
assert F(2217425,10000)/(1-F(2,101**4))<T1
assert F(2217375,10000)*101**2*F('0.0000437')/3>1
result=dict(shape_radius='1e-9',T=[str(T0),str(T1)],error=[str(E0),str(E1)],
            cuts=[state('222'),state('111')],departure_count=len(depart),
            min_departure_lower=str(min(x[1] for x in depart)),internal=inner,leaves=len(leaves),
            max_combined_depth=depth,minimum_strict_margin=str(gap),
            transfer=dict(n_min=2,u=['221.7375','221.7425']))
print(json.dumps(result,indent=2))
json.dump(leaves,open('leaf-certificate-third.json','w'),indent=2)
