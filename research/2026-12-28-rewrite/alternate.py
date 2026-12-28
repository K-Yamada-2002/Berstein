"""Check the same file by direct substitution and intersections of triples.
No return_map, cover, roots or entry imports.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-28-projective"))
from planes import (BANS, G, LABELS, P, Q, Z, add, dot, mul, polytope,
                    remove, sub)
sys.path.pop(0)

S = 1<<40
D = 112
W = 20
N = 10**10
TOTAL = add(P,Q)
CFG = json.loads((HERE/"mid.json").read_text())
cuts = CFG["cuts"]
charts = CFG["charts"]


def state(w):
    if any(c in w for c in BANS):
        return None
    return max((i for i,v in enumerate(LABELS) if w.endswith(v)),
               key=lambda i:len(LABELS[i]))


@lru_cache(None)
def pasts(i,sign):
    d = LABELS[i][-1]
    a,b,c,e = charts[i]
    def coeff(v):
        # F_d, followed by the inverse chart. The affine denominator
        # for the input past is (1, X) dotted with this row up to scale.
        z = int(d)*S+v
        return sign*F(e*S-c*z,a*z-b*S)
    return [(h,sorted(map(coeff,CFG["shapes"][h]))) for h,s in enumerate(LABELS)
            if state(s+d)==i]


def parent(row,l,h,bx,by):
    i,j,s,k = row
    def height(u):
        return sub(mul((N*D)**2,Z),mul(u,add(mul(N*D,TOTAL),mul(u,G))))
    def side(a,b):
        x,y = a.numerator,a.denominator
        u,v = b.numerator,b.denominator
        return sub(mul(y*v,G),add(add(mul(y*u,P),mul(x*v,Q)),mul(x*u,Z)))
    hs = (sub(mul(N*S,Q),mul(N*cuts[k]-S,TOTAL)),
          sub(mul(N*cuts[k+1]+S,TOTAL),mul(N*S,Q)),
          side(bx[0],by[0]),mul(-1,side(bx[1],by[1])),
          height(N*(l-D//2)-D),mul(-1,height(N*(h-D//2)+D)))
    return polytope(hs)


@lru_cache(None)
def arm(i,h,w,old,new):
    j = state(LABELS[h]+w)
    if j is None:
        return
    a,b,c,d = charts[j]
    e,f,g,r = charts[i]
    def apply(t):
        x,y = d*t*new-b,a-c*t*new
        for m in reversed(w):
            x,y = y,x+int(m)*y
        x,y = y-int(LABELS[i][-1])*x,x
        return old*(e*x+f*y),g*x+r*y
    return j,apply(0),apply(1)


@lru_cache(8192)
def proposals(i,j,s,h,l,x,y):
    sign = (-1)**(len(x)+len(y))*s
    a,b = arm(i,h,x,1,1),arm(j,l,y,s,sign)
    if not a or not b:
        return ()
    u,p0,p1 = a
    v,q0,q1 = b
    def val(x0,y0):
        c,d = x0
        e,f = y0
        return mul((-1)**(len(x)-1),(c*f,d*e-c*f,c*e,-d*f))
    z = val(p0,q0)
    p = sub(val(p1,q0),z)
    q = sub(val(p0,q1),z)
    g = sub(sub(val(p1,q1),z),add(p,q))
    return ((u,v,sign,p,q,g,mul(-1,z)),
            (v,u,sign,q,p,mul(sign,g),mul(-sign,z)))


def read():
    assert tuple(CFG["labels"])==LABELS and tuple(CFG["bans"])==BANS
    assert (CFG["grid"],CFG["length"],CFG["memory"],CFG["unit"])==(D,7,1,S)
    assert len(cuts)==W+1 and 2*cuts[-1]==S
    masks,hints = {},{}
    keys = product(range(10),range(10),(1,-1),range(W))
    for row,line in zip(keys,(HERE/"mid.txt").read_text().splitlines(),strict=True):
        a,b = line.split("|")
        it = iter(map(int,a.split()))
        masks[row] = tuple(zip(it,it,strict=True))
        hints[row] = [item.split("/") for item in b.split()]
        assert all(x and y and set(x+y)<=set("123") and 3<=len(x)+len(y)<=9
                   for x,y in hints[row])
    return masks,hints


def apply(masks,u,v,s,p,q,g,z,todo):
    # Only test cells with no evident separating plane.
    total = add(p,q)
    def test(f):
        return any(dot(f,a)>0 for _,vs in todo for a in vs)
    @lru_cache(None)
    def plane(t):
        w = t-D//2
        return sub(mul(D*D,z),mul(w,add(mul(D,total),mul(w,g))))
    def left(k):
        return sub(mul(S,q),mul(cuts[k],total))
    if not test(plane(0)) or not test(mul(-1,plane(D))):
        return todo
    if not test(total):
        return todo
    lower = left(0)
    for k in range(W):
        if not todo or not test(lower):
            break
        upper = mul(-1,left(k+1))
        if test(upper):
            for a,b in masks[u,v,s,k]:
                lo,hi = plane(a),mul(-1,plane(b))
                if test(lo) and test(hi):
                    walls = lower,upper,lo,hi
                    todo = [c for part in todo for c in remove(part,walls)]
        lower = mul(-1,upper)
    return todo


def check():
    masks,hints = read()
    count = peak = calls = 0
    for idx,(row,ivals) in enumerate(masks.items()):
        i,j,s,k = row
        for (h,a),(l,b) in product(pasts(i,1),pasts(j,s)):
            todo = [parent(row,left,right,a,b) for left,right in ivals]
            count += len(todo)
            for x,y in hints[row]:
                if not todo:
                    break
                for u in proposals(i,j,s,h,l,x,y):
                    if todo:
                        todo = apply(masks,*u,todo)
                        peak = max(peak,len(todo))
                        calls += 1
            assert not todo,(row,h,l)
        if (idx+1)%500==0:
            print(idx+1,count,calls,peak,flush=True)
    assert count==47582


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    check()
