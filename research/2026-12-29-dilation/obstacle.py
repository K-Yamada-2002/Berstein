"""An excluded band in a family of two cp35 tail projections. Rational checks only."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
from functools import lru_cache
import sys
import json

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-20-levels"))
import levels

graph,o = levels.graph(levels.words("cp35"))
j = 0
period = "323111"
IDENT = (1,0,0,1)


def append(M,u):
    a,b,c,d = M
    return b,a+u*b,d,c+u*d


def evaluate(M,z):
    a,b,c,d = M
    return (a*z+b)/(c*z+d)


def sqrt(n):
    d = 10**23
    q = isqrt(n*d*d)
    assert q*q < n*d*d < (q+1)**2
    return F(q,d),F(q+1,d)


alpha = tuple(x-1 for x in sqrt(2))
radius = F(1,10**6)
first = (alpha[0]-radius,alpha[1]+radius)
m = tuple((2*x-7)/11 for x in sqrt(26))
s = tuple((2*x-7)/5 for x in sqrt(26))
lam = tuple(51+10*x for x in sqrt(26))
lo,hi = [F(1,4)]*len(graph),[F(4,5)]*len(graph)
for _ in range(46):
    lo,hi = ([min(1/(d+hi[k]) for d,k in enumerate(row,1) if k>=0) for row in graph],
             [max(1/(d+lo[k]) for d,k in enumerate(row,1) if k>=0) for row in graph])


def diff(x,y,z):
    # P_z(x) - P_z(y)
    return (x-y)/((1+x*z)*(1+y*z))


def interval(M,i,origin,shape):
    l,h = sorted((evaluate(M,lo[i]),evaluate(M,hi[i])))
    return (min(diff(l,origin[1],z) for z in shape),
            max(diff(h,origin[0],z) for z in shape))


def check_loop():
    assert o==75 and graph[o][1]==o and min(graph[o])>=0
    M,v = IDENT,j
    gaps = []
    for c in period:
        u = int(c)
        for d,k in enumerate(graph[v],1):
            if k>=0 and d!=u:
                gaps.append(interval(append(M,d),k,m,s)[0])
        v = graph[v][u-1]
        assert v>=0
        M = append(M,u)
    assert v==j and M==(16,25,55,86)
    assert 55*m[0]+86==lam[0] and 55*m[1]+86==lam[1]
    assert min(gaps)>F(437,10**7) and lam[0]>101
    assert lo[j]<=m[1] and m[0]<=hi[j]
    return len(gaps)


@lru_cache(maxsize=2048)
def node(k,M,i):
    left,right = interval(M,i,*((m,s) if k else (alpha,first)))
    return left,right,M,i


def kids(k,q):
    _,_,M,i = q
    for u,w in enumerate(graph[i],1):
        if w>=0:
            yield node(k,append(M,u),w)


def separate(t0,t1,e0,e1):
    assert 0<t0<=t1 and 0<e0<=e1
    counts = [0,0]
    stack = [(node(0,IDENT,o),node(1,IDENT,j),0)]
    depth = 0
    while stack:
        x,y,d = stack.pop()
        depth = max(depth,d)
        # m is minimal by the first departure test.
        a = x[0]+t0*max(y[0],0)+e0
        b = x[1]+t1*y[1]+e1
        assert a<=b
        if b<0 or a>0:
            counts[0] += 1
            continue
        counts[1] += 1
        if d>=90 or counts[1]>750:
            return None
        if x[1]-x[0] >= t1*(y[1]-y[0]):
            stack.extend((u,y,d+1) for u in kids(0,x))
        else:
            stack.extend((x,u,d+1) for u in kids(1,y))
    return counts+[depth]


def check():
    alternatives = check_loop()
    bounds = tuple(map(F,("225.9","226.1","0.00006095","0.00006105")))
    data = separate(*bounds)
    assert data
    return dict(alternatives=alternatives,shape_radius=str(radius),
                bounds=list(map(str,bounds)),tree=data)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(check(),indent=2))
