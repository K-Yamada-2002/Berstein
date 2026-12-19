"""Fastest prefix growth and two signed families of short periods near 4.1."""
from fractions import Fraction as F
from itertools import product
import json
from math import isqrt

from projection import chart_data, components, determinize

# Each pair gives the next word on the first arm, then on the opposite arm.
ENTRY = ("1212221112132121333","21221121121331333")
FAST = ("121333","121333")
AUX = ("1213213321233121333","1213321233123121333")
CAPS = (("1","12"),("12132133","12133212"))
G = (1,17,7,19)
J = F(5,19),F(19,24)


def paths(edges):
    table = {i:[(i,1,0,0,1)] for i in range(len(edges))}
    for _ in range(6):
        table = {i:[(k,c,d,a+e*c,b+e*d) for e,j in enumerate(row,1) if j>=0
                    for k,a,b,c,d in table[j]] for i,row in enumerate(edges)}
    return table


def neg(x,y):
    # x + y*lambda, lambda=99+sqrt(9800), lambda^2=198*lambda-1.
    z = x+99*y
    if z<0:
        return y<=0 or z*z>9800*y*y
    return y<0 and z*z<9800*y*y


def propose(table):
    special = {i:(c,d) for i,row in table.items() for j,a,b,c,d in row
               if i==j and a+d==198 and a*d-b*c==1}
    def initial(i):
        if i not in special:
            return 10**6,0,10**6,0
        c,d = special[i]
        t = 10**6//c
        return -d*t,t,c*t,0
    vec = {i:initial(i) for i in table}
    for k in range(100):
        changes = 0
        for i,row in table.items():
            p,q,r,s = vec[i]
            for j,a,b,c,d in row:
                x,y,u,v = vec[j]
                first = neg(-q-x*a-u*b,p+198*q-y*a-v*b)
                second = neg(-s-x*c-u*d,r+198*s-y*c-v*d)
                if not first and not second:
                    continue
                changes += 1
                if i in special:
                    h,l = special[i]
                    t = q*103//100
                    p,q,r,s = -l*t,t,h*t,0
                    break
                if first:
                    p = p*103//100
                if second:
                    r = r*103//100
            vec[i] = p,q,r,s
        if not changes:
            return vec,k+1
    raise ValueError("No upper comparison vector")


def audit(edges,vec):
    """Independent forward enumeration and comparison in the 1,sqrt(2) basis."""
    assert len(vec)==len(edges)
    def sign(a,b):
        if a==b==0:
            return 0
        if b<0:
            return 1 if a>0 and a*a>2*b*b else -1
        return 1 if a>0 or a*a<2*b*b else -1
    def vector(i):
        p,q,r,s = vec[i]
        return ((p+99*q,70*q),(r+99*s,70*s))
    count = 0
    equal = {}
    for i in range(len(edges)):
        vi = vector(i)
        assert all(sign(*t)>0 for t in vi)
        stack = [(i,"",1,0,0,1)]
        while stack:
            j,w,a,b,c,d = stack.pop()
            if len(w)==6:
                assert a*d-b*c==1
                (x,y),(u,v) = vector(j)
                signs = [sign(99*h+140*k-l*x-m*u,70*h+99*k-l*y-m*v)
                         for (h,k),(l,m) in zip(vi,((a,b),(c,d)))]
                assert min(signs)>=0, (i,w,j)
                if max(signs)==0:
                    assert j==i and i not in equal
                    equal[i] = w
                count += 1
            else:
                for e,t in enumerate(edges[j],1):
                    if t>=0:
                        stack.append((t,w+str(e),b,a+e*b,d,c+e*d))
    assert len(equal)==12
    return count,equal


def relation(f,left,pair):
    u,v = map(f.Mat,pair)
    return f.canonical(f.mul(f.mul(f.inv(v),left),u))


def period(n,k,cap):
    # n is the number of fast loops on EACH side of the variable word.
    u,v = [p+w*n+l*(2*k)+w*n+s for p,w,l,s in zip(ENTRY,FAST,AUX,cap)]
    return "3"+u+v[::-1]


def windows(f):
    """All noncentral length 15 windows, even for arbitrary intervening loops.

    Use a traversal of the word pairs. Keeping the last 14 digits of each
    arm suffices to update both sets of internal windows and the last join.
    """
    internal = set()
    joins = set()
    near = set()
    for u in ENTRY:
        assert len(u)>=14
        internal.update(u[j:j+15] for j in range(len(u)-14))
    mark = ENTRY[0][:14][::-1]+"3"+ENTRY[1][:14]
    near.update(mark[j:j+15] for j in range(15) if j!=7)
    start = tuple(u[-14:] for u in ENTRY)
    todo = [start]
    seen = set(todo)
    for pair in todo:
        for extension in (FAST,AUX):
            words = [u+w for u,w in zip(pair,extension)]
            for h in words:
                internal.update(h[j:j+15] for j in range(len(h)-14))
            nxt = tuple(u[-14:] for u in words)
            if nxt not in seen:
                todo.append(nxt)
                seen.add(nxt)
        for x,y in CAPS:
            t = pair[0]+x+(pair[1]+y)[::-1]
            joins.update(t[j:j+15] for j in range(len(t)-14))
    all_windows = {w for w in internal | joins | near if w[7]=="3"}
    def upper(w):
        return max(f.app(f.Mat(w),z) for z in J)
    bound = max(3+upper(w[:7][::-1])+upper(w[8:]) for w in all_windows)
    assert bound<F("4.099131")
    return dict(suffix_states=len(todo), rival_windows=len(all_windows), upper=str(bound))


def certificates(f):
    assert relation(f,f.T,ENTRY)==G
    assert relation(f,G,FAST)==relation(f,G,AUX)==G
    end = [relation(f,G,p) for p in CAPS]
    assert all(b==c for a,b,c,d in end)
    a,b,c,d = f.Mat(FAST[0])
    e,h,g,j = f.Mat(AUX[0]*2)
    assert a*d-b*c==e*j-h*g==1 and a+d==198
    # The two generators are increasing with disjoint images strictly inside J.
    def hull(w):
        lo,hi = sorted(f.app(f.Mat(w),t) for t in J)
        assert J[0]<lo<hi<J[1]
        return lo,hi
    x,y = hull(FAST[0]),hull(AUX[0]*2)
    assert x[1]<y[0] or y[1]<x[0]
    # No common fixed point: the second eigenvalue field differs from Q(sqrt 2).
    disc = (e+j)**2-4
    assert isqrt(disc)**2!=disc and isqrt(2*disc)**2!=2*disc
    assert min(d,j)>=8
    for v in range(2):
        for n,k in product(range(3),repeat=2):
            w = period(n,k,CAPS[v])
            assert len(w)==(40,53)[v]+24*n+76*k
            r,s,t,u = f.Mat(w[1:])
            assert 10*(s+t)==11*u and u>10**5
            assert (r*u-s*t)==(-1)**(len(w)-1)
    return dict(entry=ENTRY,fast=FAST,aux=AUX,caps=CAPS,
                terminal=end,aux_discriminant=disc,guard=windows(f))


def main():
    f,_,_,graph,_ = chart_data()
    full,_ = determinize(graph)
    main = components(full)[0]
    edges = [[main.index(j) if j>=0 else -1 for j in full[i]] for i in main]
    vec,sweeps = propose(paths(edges))
    count,equal = audit(edges,vec)
    return dict(sweeps=sweeps,six_digit_paths=count,equality=equal,periods=certificates(f))


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    print(json.dumps(main(),indent=2))
