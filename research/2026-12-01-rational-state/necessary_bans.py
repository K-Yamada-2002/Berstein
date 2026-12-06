"""Sufficient arithmetic for necessary avoidance at a rational Markov level."""
from fractions import Fraction as Q
from itertools import product
from functools import cache
import json,sys
J=(Q(5,19),Q(19,24));A='123';t=Q(sys.argv[1]);maxrad=int(sys.argv[2])
assert Q(43,12)<t<Q(22,5) # at these heights a maximizing center is 3, and no 4
@cache
def mincf(w):
    x,y=J
    for d in reversed(w):x,y=1/(int(d)+y),1/(int(d)+x)
    return x
bad=set()
def known(w):
    return any(w[j:j+k] in bad for k in sizes for j in range(len(w)-k+1))
for r in range(1,maxrad+1):
    sizes={len(w)for w in bad}
    W=[''.join(z)for z in product(A,repeat=r)]
    B={w[::-1]+'3'+z for w in W for z in W if 3+mincf(w)+mincf(z)>t and not known(w[::-1]+'3'+z)}
    assert B=={w[::-1]for w in B}
    bad|=B
print(' '.join(sorted(bad)))
