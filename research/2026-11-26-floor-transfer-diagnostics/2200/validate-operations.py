"""Deterministic cross-checks of the two data structure transformations."""
from fractions import Fraction as F
from random import Random
from bisect import bisect_left,bisect_right
D=1<<48
R=Random(604021)
def union(x):
    out=[]
    for a,b in sorted(x):
        if out and out[-1][1]>=a:
            out[-1]=(out[-1][0],max(b,out[-1][1]))
        else:out.append((a,b))
    return out
def intersection(A,B):
    return union((max(a,c),min(b,d)) for a,b in A for c,d in B if max(a,c)<min(b,d))
def segments(T,K):
    return sum(1<<i for i,(a,b) in enumerate(zip(K,K[1:])) if any(c<=a<b<=d for c,d in T))
assert intersection(union([(0,4),(4,8)]),union([(0,3),(3,8)]))==[(0,8)]
for _ in range(486):
    n=R.randrange(2,65);K=sorted(R.sample(range(300),n))
    sample=lambda:tuple(sorted(R.sample(K,2)))
    T=[sample() for _ in range(R.randrange(5,35))]
    B=[[p for p in T if R.random()<.4] for _ in range(R.randrange(1,24))]
    mask=[segments(row,K) for row in B]
    form=[mask];s=1
    while 2*s<=len(B):
        u=form[-1];form.append([u[i]&u[i+s] for i in range(len(B)-2*s+1)]);s*=2
    for _ in range(4):
        i,j=sorted(R.sample(range(len(B)+1),2))
        p=(j-i).bit_length()-1
        got=form[p][i]&form[p][j-(1<<p)]
        a=union(B[i])
        for row in B[i+1:j]:a=intersection(a,union(row))
        assert got==segments(a,K)
print("elementary-bitset vs interval-sweep replay: PASS")
def enc(z):return (D*z).__floor__(),(D*z).__ceil__()
for base,W in [(F(51,50),140),(F(41,40),112),(F(21,20),80)]:
    B=2*W+1
    g=[base**j for j in range(-B,B+1)]
    p=[enc(x) for x in g];L,H=zip(*p)
    for _ in range(800):
        k=R.randrange(-W,W+1)
        j=R.randrange(-B+3,B-2)
        a,b=g[j+B],g[j+B+1]
        a,b=sorted((a+F(R.randrange(1,1000),1000)*(b-a),a+F(R.randrange(1,1000),1000)*(b-a)))
        a,b=F(a),F(b);l,h=enc(a)[0],enc(b)[1]
        u=bisect_right(H,l)-B-1;v=bisect_left(L,h)-B
        assert g[u+B]<=F(l,D)<=a<=b<=F(h,D)<=g[v+B]
        assert base**(k+u)<=base**k*a<=base**(k+1)*b<=base**(k+1+v)
print("relative bin cover against exact absolute powers: PASS")
