from bounds import *
from random import Random
rng=Random(318)
for z in range(420):
 a=F(rng.randrange(1,21),32);b=a+F(rng.randrange(1,10),32)
 k=rng.randrange(2,5)
 X=[F(rng.randrange(1,49),61)for _ in range(k)]
 Z=[(x-F(1,10000),x+F(1,10000)) for x in X]
 S={'shape':(a,b),'tail':Z,'anchor':rng.randrange(k)}
 C=[F(rng.randrange(-7,8),16)for _ in range(k-1)]
 C.append(-sum(C));C=[(j,c)for j,c in enumerate(C)if c]
 for p in range(5):
  r=a+(b-a)*F(p,4);A=X[S['anchor']]
  assert classical_lower(S,C) <= (1+r*A)**2*sum(c*X[j]/(1+r*X[j])for j,c in C)
  assert split_lower(S,C,0) <= split_lower(S,C,1) <= (1+r*A)**2*sum(c*X[j]/(1+r*X[j])for j,c in C)
print('2100 direct exact cases; first subdivision lower bounds monotone')
