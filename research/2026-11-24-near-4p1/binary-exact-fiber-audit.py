"""Fraction-valued independent census and exact derivative pressures."""
from fractions import Fraction as Q
from itertools import product
J=(Q(1,3),Q(3,4)); x=Q(11,10); eps=Q(1,10**7)
C=[('12221','22112'),('1221122','2212211'),('122111112','221211111'),('122111212','221212111')]
def F(w,y):
    for a in w[::-1]: y=1/(int(a)+y)
    return y
def span(w):return sorted(F(w,y) for y in J)
def T(y):return (9-7*y)/(4+8*y)
def inside(l,r,mode):
    if mode=='return':
        a,b=span(l); c,d=span(r)
        return max(c,T(b))<=min(d,T(a))
    if mode=='start' and l>r:return False
    if mode=='near':l,r='12'+l,'21'+r
    a,b=span(l);c,d=span(r)
    radius=0 if mode=='start' else eps
    return max(a+c,x-radius)<=min(b+d,x+radius)
for i in '12':
    assert J[0]<=span(i)[0]<=span(i)[1]<=J[1]
for l,r in C:
    for t in [J[0],sum(J)/2,J[1]]:
        assert T(F(l,t))==F(r,T(t))
# Three distinct tests suffice for fractional-linear identity, but validate denominators separately.
for t in [J[0],sum(J)/2,J[1]]:
    assert F('12',t)+F('21',T(t))==x
for mode in ['start','return','near']:
    words=[('','')]
    counts=[]
    for depth in range(1,3 if mode=='start' else 10):
        words=[(w+a,z+b) for w,z in words for a,b in product('12',repeat=2)
               if inside(w+a,z+b,mode) and not any((w+a).startswith(l) and (z+b).startswith(r)
                   for l,r in ([('12','21')] if mode=='start' else C))]
        counts.append(len(words))
    assert not words
    print(mode,counts)
for side in range(2):
    for i,(a,b) in enumerate(C):
        for j,(c,d) in enumerate(C):
            if i!=j: assert not (a,b)[side].startswith((c,d)[side])
    # Prefix freedom => irrational continuant cylinder interiors disjoint; strict compact
    # separation since J is wholly inside (0,1).
G=[[],[]]
for l,r in C:
    c,d=0,1
    for a in l:c,d=d,c+int(a)*d
    m,M=(1/(c*J[1]+d))**2,(1/(c*J[0]+d))**2
    low=max(Q(i,1000) for i in range(1001) if Q(i,1000)**50<m**7)
    high=min(Q(i,1000) for i in range(1001) if Q(i,1000)**20>M**3)
    G[0].append(low);G[1].append(high)
assert sum(G[0])>1>sum(G[1])
print('pressure bounds',[[str(x) for x in v] for v in G],list(map(sum,G)))
