"""A finite obstruction at nine digits, a ten-digit move and a past exclusion."""
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-20-width"))
from chart import Chart, UNIT, digits, cf_matrix, ratio_cuts
sys.path.pop(0)

BANS = ("1313","3131","2131","1312")
N,W,D = 11,226,768
C = Chart(BANS,W,D,"2.316")
CUTS = [F(x,UNIT) for x in ratio_cuts(W,1,C.scale)]
ROOT = 310
TARGET = F("0.14352605"), F("0.14352625")
EPS = F(1,2**32)
assert C.n == N and C.reps[0] == (1,1) and ROOT == W+84


def neighborhood(l,h,t):
    assert 0 < t-EPS < t+EPS < 1
    return tuple(l+(h-l)*(t+e) for e in (-EPS,EPS))


A,B = (F(v,UNIT) for v in C.shapes[0])
SX = neighborhood(A,B,F(1,65536))
SY = neighborhood(A,B,F(15,16))
WEIGHT = neighborhood(CUTS[84],CUTS[85],F(1,65536))


def image(w,interval):
    a,b,c,d = cf_matrix(digits(w))
    return tuple(sorted((a+b*x)/(c+d*x) for x in interval))


def hull(i):
    a,b,c,d = (F(z,UNIT) for z in C.ends[i])
    return (a,b),(c,d)


def at_ref(i,k):
    # The physical point in the state i before the two prefixes are applied.
    r = F(sum(C.shapes[i])//2,UNIT)
    m,M = hull(i)
    def at(x,y):
        z = ((D-k)*x/(1+r*x) + k*y/(1+r*y))/D
        return z/(1-r*z)
    return at(m[0],M[0]),at(m[1],M[1])


def vertical(side,x):
    m,M = hull(0)
    lo,hi = SY if side else SX
    def bound(r,upper):
        def t(y):
            return y/(1+r*y)
        if upper:
            return min(F(1),(t(x[1])-t(m[0]))/(t(M[0])-t(m[1])))
        return max(F(0),(t(x[0])-t(m[1]))/(t(M[1])-t(m[0])))
    z = bound(lo,False),bound(hi,True)
    assert 0 <= z[0] <= z[1] <= 1
    return (1-z[1],1-z[0]) if side else z


@lru_cache(None)
def axis(side,w):
    i = 0
    for d in w:
        i = C.edges[i][int(d)-1]
        if i<0:
            return None
    x,y = [vertical(side,image(w,p)) for p in hull(i)]
    if (len(w)+side)%2:
        x,y = y,x
    width = y[0]-x[1],y[1]-x[0]
    assert 0 < width[0] <= width[1]
    return i,x[0],y[1],width


@lru_cache(None)
def point(side,w,t):
    i = axis(side,w)[0]
    return vertical(side,image(w,at_ref(i,t)))


def height(a,b,swap,z):
    u,v = z
    if (1+len(a)+len(b))%2:
        v = D-v
    if swap:
        u,v = v,u
    x,y = point(0,a,u),point(1,b,v)
    return x[0]+WEIGHT[0]*y[0],x[1]+WEIGHT[1]*y[1]


def bands(rows,index,a,b,swap):
    data = rows[index]
    assert len(data)%4 == 0 and all(type(x) is int and 0<=x<=D for x in data)
    for t in range(0,len(data),4):
        l = height(a,b,swap,data[t:t+2])
        h = height(a,b,swap,data[t+2:t+4])
        if (len(b)+1 if swap else len(a))%2:
            l,h = h,l
        yield l,h


def possible(a,b):
    i,_,_,x = axis(0,a)
    j,_,_,y = axis(1,b)
    lo = WEIGHT[0]*y[0]/x[1]
    hi = WEIGHT[1]*y[1]/x[0]
    sign = (1+len(a)+len(b))%2
    for swap in (False,True):
        u,v = (1/hi,1/lo) if swap else (lo,hi)
        code = 2*(j*N+i if swap else i*N+j)+sign
        for k,(l,h) in enumerate(zip(CUTS,CUTS[1:])):
            if u<=h and l<=v:
                yield code*W+k,swap,l<=u<=v<=h


def inward(interval):
    unit = 10**15
    a,b = interval
    l,h = -((-a*unit)//1),(b*unit)//1
    assert 0 < l < h < unit
    return [f"0.{v:015d}" for v in (l,h)]


def run(rows):
    lo,hi = TARGET
    assert any(a[1]<lo and hi<b[0] for a,b in bands(rows,ROOT,"","",False))
    seen = set()
    todo = [("","")]
    counts = [0]*10
    nrows = nbands = 0
    while todo:
        a,b = todo.pop()
        x,y = axis(0,a),axis(1,b)
        if x is None or y is None:
            continue
        if x[2]+WEIGHT[1]*y[2]<lo or hi<x[1]+WEIGHT[0]*y[1]:
            continue
        depth = len(a)+len(b)
        counts[depth] += 1
        if depth:
            for index,swap,_ in possible(a,b):
                nrows += 1
                seen.add(index)
                for u,v in bands(rows,index,a,b,swap):
                    nbands += 1
                    assert v[1]<lo or hi<u[0],(a,b,index,float(u[0]),float(v[1]))
        if depth<9:
            if not b:
                todo.extend((a+d,b) for d in "123")
            todo.extend((a,b+d) for d in "123")
    a,b = "33313","11233"
    (index,swap,valid), = list(possible(a,b))
    assert index==39643 and valid
    good = [(u[1],v[0]) for u,v in bands(rows,index,a,b,swap) if u[1]<lo and hi<v[0]]
    assert good and set(rows) == seen|{index,ROOT}
    # Continued fractions of all second shapes in the box start with 11121,15.
    x,y = SY
    for digit in (1,1,1,2,1,15):
        x,y = 1/y,1/x
        assert digit<x<=y<digit+1
        x,y = x-digit,y-digit
    usable = inward(good[0])
    assert F(usable[0]) < lo and hi < F(usable[1])
    return dict(relevant_pairs=counts,possible_rows=nrows,tested_bands=nbands,
                distinct_rows=len(seen),repair=index,usable=usable)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    data = (HERE/"local.json").read_bytes()
    rows = {int(k):v for k,v in json.loads(data).items()}
    print(json.dumps(dict(sha256=sha256(data).hexdigest(),**run(rows)),indent=2))
