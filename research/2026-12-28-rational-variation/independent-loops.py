"""Integer matrix check of the two binary return branches at the live state."""
from fractions import Fraction as F
from itertools import product
from math import gcd
import json

def matmul(X,Y):
    a,b,c,d=X; e,f,g,h=Y
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h

def word(w):
    M=(1,0,0,1)
    for k in w:
        M=matmul(M,(0,1,1,int(k)))
    return M

def canon(M):
    g=gcd(*M)
    return tuple((x//g if next(i for i in M if i)>0 else -x//g) for x in M)

def evalm(M,x):
    a,b,c,d=M
    return (a*x+b)/(c*x+d)

def endpoints(w):
    return sorted(evalm(word(w),x) for x in (F(5,19),F(19,24)))

T=(14,-9,-8,-2)
assert abs(T[0]*T[3]-T[1]*T[2])==100
loops=[("211111212","121111122"),("211121212","121211122")]
for u,v in loops:
    assert "3" not in u+v
    assert canon(matmul(T,word(u)))==canon(matmul(word(v),T))
    # Solve equation for a repeated loop by taking limit of finite exact
    # equality-preserving pairs. Each side's interval lies in J.
    for w in (u,v):
        l,h=endpoints(w)
        assert F(5,19)<=l<h<=F(19,24)
gaps=[]
for i in range(2):
    l,r=sorted(endpoints(p[i]) for p in loops)
    assert l[1]<r[0]
    gaps.append(r[0]-l[1])
print(json.dumps({"relation":T,"loops":loops,"outward_gaps":list(map(str,gaps))},indent=2))
