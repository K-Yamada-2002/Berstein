"""Golden restricted-model exclusion and a richer guarded product."""
from fractions import Fraction as Q
from itertools import product, combinations_with_replacement
from functools import cache
import json

J = (Q(5,19), Q(19,24))
K = (Q(1,3), Q(3,4))
digits = '123'
def fold(w, t):
    for d in reversed(w): t = 1/(int(d)+t)
    return t

@cache
def bounds(w, T=J):
    return tuple(sorted(fold(w,x) for x in T))

assert all(J[0] <= fold(d,x) <= J[1] for d,x in product(digits,J))
assert all(K[0] <= fold(d,x) <= K[1] for d,x in product('12',K))
def height(a,b):
    x,y=bounds(a),bounds(b)
    return 3+x[0]+y[0], 3+x[1]+y[1]

L,H=map(Q, ('4.235975','4.236318'))
assert Q(2)+2*J[1]<L<H<Q(22,5)
roots=[('','')]
sizes=[]
for _ in range(7):
    ext=set()
    for a,b in roots:
        for i,j in product(digits,repeat=2):
            p,q=sorted((a+i,b+j))
            c,e=height(p,q)
            if c<=H and L<=e:
                ext.add((p,q))
    roots=sorted(ext)
    sizes.append(len(roots))
assert roots==[('1111111','1111111')]

lo,hi=map(Q,('4.23618809','4.23618815'))
assert L<lo<hi<H
arms=['1111111']
for _ in range(6):
    arms=[w+d for w in arms for d in digits if not (d=='1' and w.endswith('13'))]
assert len(arms)==561
checked=0
for a,b in combinations_with_replacement(arms,2):
    l,r=height(a,b)
    assert r<lo or hi<l
    checked+=1

bans={'1312','2131','1313','3131','1113111'}
assert {f[::-1] for f in bans}==bans
def legal(w):return not any(f in w for f in bans)
ws=[''.join(w) for w in product(digits,repeat=3)]
max_off=max(height(a,b)[1] for a,b in product(ws,repeat=2) if legal(a[::-1]+'3'+b))
min_mark=height('1111111','1111111')[0]
assert max_off==Q(29774,7035)<Q('4.234')<min_mark==Q(3181,751)

a,b='11111111311223','11111112113223'
assert a.startswith('1111111') and b.startswith('1111111') and legal(a) and legal(b)
w=a[::-1]+'3'+b
assert sum(w[i:i+3]=='131' for i in range(len(w)-2))==2
P,R=bounds(a,K),bounds(b,K)
inner=(3+P[0]+R[0],3+P[1]+R[1])
assert lo<inner[0]<=inner[1]<hi
print(json.dumps(dict(forced_counts=sizes, arm_count=len(arms), pair_count=checked,
    model_hole=[str(lo),str(hi)], guard_ceiling=str(max_off),
    marked_floor=str(min_mark), positive_product_hull=list(map(str,inner)))))
