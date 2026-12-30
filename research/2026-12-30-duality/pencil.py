"""A fixed pair of words. Check two disjoint parameter bands directly."""
from pathlib import Path
from bisect import bisect_left
from fractions import Fraction as F
import sys
import json

if not __debug__:
    raise SystemExit("enable assertions")

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-20-levels"))
import levels


def hulls(g,o,N):
    r=[(F(1,4),F(4,5))]*len(g)
    for _ in range(32):
        w=[]
        for row in g:
            choices=[(1/(k+r[j][1]),1/(k+r[j][0])) for k,j in enumerate(row,1) if j>=0]
            w.append((min(a for a,b in choices),max(b for a,b in choices)))
        r=w
    out=[]
    def visit(i,a,b,c,d):
        if d>=N:
            out.append(sorted((a*z+b)/(c*z+d) for z in r[i]))
            return
        for k,j in enumerate(g[i],1):
            if j>=0:
                visit(j,b,a+k*b,d,c+k*d)
    visit(o,1,0,0,1)
    return sorted(out)


def gap(path,lo,hi):
    # If (x-y)/(2-xy) is in [lo,hi] then x is in this image
    # of the y-cylinder. Test by a binary search among all x-hulls.
    bottom=[x for x,y in path]
    assert all(path[j-1][1]<path[j][0] for j in range(1,len(path)))
    for y,z in path:
        a,b=(2*lo+y)/(1+lo*y),(2*hi+z)/(1+hi*z)
        k=bisect_left(bottom,a)
        assert k==len(path) or b<bottom[k]
        assert k==0 or path[k-1][1]<a


def check(entries):
    lo,hi=F(".215485"),F(".216939")
    L,H=F(".145002"),F(".145010")
    a=levels.words("cp35")
    b=json.loads((HERE.parent/"2026-12-29-returns"/"reversals.json").read_bytes())["graphs"]["nine"]["bans"]
    for words in (a,b):
        v=hulls(*levels.graph(words),4)
        w=hulls(*levels.graph(words),50)
        gap(v,lo,hi)
        gap(w,L,H)
        print(len(words),len(v),len(w))
    ids=entries[0]["rejected"]
    assert entries[1]["rejected"]==ids and len(ids)==16
    for k in ids:
        assert k%2==1
        def mul(x,y):
            return x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
        def power(u,n):
            p=1,0
            while n:
                if n%2:
                    p=mul(p,u)
                n//=2
                u=mul(u,u)
            return p
        A=power((3,1),k)
        # An initial proposal for the integer exponent. Check its
        # normalization straight from the two powers.
        for j in range(k*29//100-2,k*30//100+3):
            x,y=mul(A,power((3,-2),j))
            if x>2*abs(y):
                break
        else:
            raise AssertionError(k)
        assert x*x-2*y*y==7**k and lo*x<abs(y)<hi*x
    assert 5*hi*hi<F(1,4) and 5*H*H<F(".325")**2
    print(len(ids),"odd indices, strict misses")


if __name__=="__main__":
    check(json.loads((HERE/"seven.json").read_bytes()))
