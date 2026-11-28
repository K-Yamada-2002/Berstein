"""Independently check exclusion of binary tails and inclusion of the explicit extra-3 witness."""
from fractions import Fraction as Q
from pathlib import Path
import json

meta=json.loads(Path('one-three-point.json').read_text())
lo,hi=[Q(s)-3 for s in meta["binary_exclusion"]]
eps=(hi-lo)/10
l,h=lo+eps,hi-eps
J=Q(73,200),Q(733,1000)
for d in [1,2]:
    assert J[0]<=1/(d+J[1])<=1/(d+J[0])<=J[1]
def fold(j,w):
    for d in reversed(w):
        j=(1/(int(d)+j[1]),1/(int(d)+j[0]))
    return j
# Independent recursion with exact Fraction endpoints (never rounds to dyadics).
todo=[("","")]
n=0
while todo:
    p,q=todo.pop()
    n+=1
    a,b=fold(J,p);c,d=fold(J,q)
    if h<a+c or b+d<l:continue
    assert (len(p),len(q))!=(15,15)
    if len(p)<15 and (len(q)==15 or b-a>=d-c):
        todo.extend((p+v,q) for v in "12")
    else:
        assert len(q)<15
        todo.extend((p,q+v) for v in "12")
w,z=meta["prefixes"]
assert w.startswith('12') and z.startswith('21') and w.count("3")+z.count("3")==1
assert all(b not in s+'2222' for s in (w,z) for b in meta['bans'])
# Coarser independent square-root bound still proves inclusion.
j=Q(41421356237309504880,10**20),Q(41421356237309504881,10**20)
assert (1+j[0])**2<2<(1+j[1])**2
a,b=fold(j,w);c,d=fold(j,z)
assert l<a+c<=b+d<h and 3+a+c>Q(41,10)
print("exact binary-product exclusion depth 15, visited",n)
print("open binary model hole contains the actual marked height near",float(3+a+c))
# The explicit bi-infinite stream has just two 3s. Bound the other one
# directly, without relying on a background grammar checker.
i=z.index('3')
p,q=z[:i][::-1]+'3'+w,z[i+1:]
a,b=fold(j,p)
c,d=fold(j,q)
assert 3+b+d<Q(41,10)
print("only competing 3 bounded above by",float(3+b+d),"< 4.1")
