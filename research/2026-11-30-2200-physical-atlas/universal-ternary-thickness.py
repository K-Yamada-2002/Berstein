from fractions import Fraction as Q
from itertools import combinations
L,H=Q(5,19),Q(19,24)
f=lambda d,x:1/(d+x)
assert all(L<=f(d,H)<=f(d,L)<=H for d in range(1,4))
for n,m in combinations(range(1,4),2):
 A,B,C=f(m,H),f(m,L),f(n,H)
 assert A<B<C
 q=(B-A)/(C-B)*(1+C)/(1+A)
 assert q<Q(9,10)
 print(m,n, str(q),float(q))
