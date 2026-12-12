from fractions import Fraction as F
from bisect import bisect_right,bisect_left
import random
r=random.Random(121222)
s=2**48
a=list(map(int,open('quarters').read().split()))
w,p=a[:2];assert p==4
raw=list(zip(a[2::2],a[3::2]));rad=2*w*p
P=F(51,50)
exact4=[P**(j-rad) for j in range(len(raw))]
low=[F(l,s) for l,u in raw];high=[F(u,s) for l,u in raw]
assert all(x**4<=y<=z**4 for x,y,z in zip(low,exact4,high))
def check(L,H):
    lo=bisect_right(low,L)-rad-1; hi=bisect_left(high,H)-rad
    x=bisect_right(exact4,L**4)-rad-1;y=bisect_left(exact4,H**4)-rad
    assert x<=lo<=hi<=y, (lo,hi,x,y)
    for q in range(4):
        assert (q+x)//4 <= (q+lo)//4 <= (q+hi)//4 <= (q+y)//4
n=0
for i in range(5,len(raw)-5,3):
    a,b=raw[i]; mid=F(a+b,2*s)
    for j in range(-3,4):
        L=mid+F(j,2*s)
        for H in (L,L+F(1,s),L*F(1009,1000)):
            check(L,H);n+=1
for i in range(-80,81):
    for d in (F(-1,s),F(0),F(1,s)):
        L=P**i+d
        check(L,L);n+=1
print(n,"exact boundary-near phase/range cases pass")
