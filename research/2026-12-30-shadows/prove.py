"""Direct replay of closed bands for the two translated vertical tests."""
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
import json
from gold import s, ratio, P, Q, BETA, LIMIT, matrix
import lower

HERE = Path(__file__).resolve().parent
PROJECTIVE = HERE.parent/"2026-12-28-projective"
CHART = "73d7efaa60dcca76590b39e44d7dd9d126215d2954d895048da5b7527871fd99"
TABLE = "65859ebd9f5026d42a6012d9205adc6bb2f7d7565fad91f3b3cc7c02225719d0"


def read():
    a,b = [(PROJECTIVE/("ordinary."+ext)).read_bytes() for ext in ("json","txt")]
    assert sha256(a).hexdigest()==CHART and sha256(b).hexdigest()==TABLE
    data = json.loads(a)
    assert data["bans"]==["1313","3131","21312"]
    assert data["grid"]==36 and len(data["cuts"])==13
    tab = [list(map(int,r.partition(b"|")[0].split())) for r in b.splitlines()]
    assert len(tab)==2400
    return data,tab


def cf(w,x=F(0)):
    for d in reversed(w):
        x = 1/(int(d)+x)
    return x


@lru_cache(30000)
def cost(w,base=False):
    assert len(w)>=2 and set(w)<=set("1234") and "4" not in w[-2:]
    # At every prefix digit use the actual finite past and the
    # entire box [1/4,4/5] for the unknown future beyond the word.
    bound = F(9,2)
    for k,d in enumerate(w):
        if d=="3" or (d=="4" and not base):
            tail = max(cf(w[k+1:],x) for x in (F(1,4),F(4,5)))
            bound = max(bound,int(d)+cf(w[:k][::-1])+tail)
    return bound


def mul(m,n):
    a,b,c,d = m
    e,f,g,h = n
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h


def chart(w,data):
    labels = data["labels"]
    i = max((i for i,v in enumerate(labels) if w.endswith(v)),key=lambda i:len(labels[i]))
    assert not w.endswith("31") or labels[i].endswith("31")
    a,b,c,d = data["charts"][i]
    return i,(d,-b,-c,a)


def forms(data,tab,record,A,B):
    w,v,row,start,stop = record
    i,U = chart(w,data)
    j,V = chart(v,data)
    a,b,c,d = mul(A,U)
    e,f,g,h = mul(B,V)
    assert 2*d>c and 2*d>-c and 2*h>g and 2*h>-g
    sign = (-1)**len(w)
    sig = (-1)**(len(w)+len(v))
    e,g = sig*e,sig*g
    assert (a*d-b*c)*sign>0 and (e*h-f*g)*sign>0
    cell,k = divmod(row,12)
    assert cell==2*(i*10+j)+int(sig<0)
    assert (start,stop) in zip(tab[row][::2],tab[row][1::2])
    scale = data["unit"]
    radii = data["radii"]
    l,t = data["cuts"][k:k+2]
    x,y = start-18,stop-18

    def faces(u):
        p = sign*(a*h+c*f-u*c*h)
        q = sign*(b*g+d*e-u*d*g)
        r = sign*(a*g+c*e-u*c*g)
        z = sign*(u*d*h-b*h-d*f)
        n = p+q
        bound = radii[j]*p+radii[i]*q
        return (n,q*scale-l*n,t*n-q*scale,bound-r*scale,bound+r*scale,
                1296*z-36*x*n-x*x*r,36*y*n+y*y*r-1296*z)
    return faces


def band(data,tab,line):
    w,v,m,row,a,b = line.split()
    assert m in ("1","-1")
    cap = max(cost(w),cost(v))
    assert cap<LIMIT
    record = w,v,int(row),int(a),int(b)
    ev = forms(data,tab,record,matrix(w),matrix(v))

    def evaluate(beta):
        return ev(1+beta if m=="1" else 2-beta)

    lo,hi = F(0),F(1,2)
    for x,y in zip(evaluate(0),evaluate(1),strict=True):
        if y>x:
            lo = max(lo,F(x,x-y))
        elif y<x:
            hi = min(hi,F(x,x-y))
        else:
            assert x>=0
    assert lo<hi
    for b in (lo,hi):
        f = evaluate(b)
        assert f[0]>0 and min(f)>=0
    return lo,hi,cap


def chain(data,tab,name):
    rows = [band(data,tab,line) for line in (HERE/name).read_text().splitlines()]
    assert all(c<=b<d for (_,b,_),(c,d,_) in zip(rows,rows[1:]))
    return rows[0][0],rows[-1][1],max(t for _,_,t in rows),len(rows)


# Insert 2m ones after each fixed block, h = ratio^m. The targets
# (beta-BETA)/h are given as integers in units of 10^-20.
BASE = P+"1"*8,Q+"1"*8
LEFT = (
    ("2","112",809,7,33,-3000,-1700),
    ("21","113",991,1,34,-1800,-1390),
    ("2","112",809,1,6,-1400,-1176),
    ("231","11213",2055,5,33,-1179,-1135),
    ("2","113",756,1,16,-1150,-355)
)
RIGHT = (
    ("11","112",78,1,35,400,2270),
    ("3","23",414,1,35,2260,3200)
)
UNIT = F(1,10**20)


def centered(w,u,h):
    a,b,c,d = matrix(w)
    L = c*s+d
    N = d-c*(1+s)
    D = (a*d-b*c)*(2*s+1)
    return mul((D,-D*s,L*(L-N*h),L*(L*(1+s)+N*h*s)),matrix(u))


def extra(u):
    # The incoming past ends with 11. The box after the suffix is J.
    for k,d in enumerate(u):
        assert d in "123"
        if d=="3":
            past = max(cf(u[:k][::-1],x) for x in (F(1,2),F(2,3)))
            future = max(cf(u[k+1:],x) for x in (F(1,4),F(4,5)))
            assert 3+past+future < F("4.54") < LIMIT


def rings(data,tab,rows):
    A,B = BASE
    assert all(c<=b<d for (*_,b),(*_,c,d) in zip(rows,rows[1:]))
    for u,v,row,l,r,x,y in rows:
        extra(u)
        extra(v)
        assert v.lstrip("1").startswith(("2","3"))
        assert (len(v)-len(v.lstrip("1")))%2==0
        assert x<y
        record = A+u,B+v,row,l,r
        samples = [forms(data,tab,record,centered(A,u,h),centered(B,v,h))
                   for h in (0,F(1,2),1)]
        for z in (x*UNIT,y*UNIT):
            for a,b,c in zip(*(f(z) for f in samples),strict=True):
                # Strict positivity of the three degree-two Bernstein coefficients.
                assert min(a,c,4*b-a-c)>0,(record,z,a,b,c)
    return rows[0][-2]*UNIT,rows[-1][-1]*UNIT


def upper():
    data,tab = read()
    l0,l1,lt,n = chain(data,tab,"left.txt")
    r0,r1,rt,m = chain(data,tab,"right.txt")
    assert l0==0 and r1==F(1,2)
    assert max(map(len,data["labels"]))<=4
    A,B = BASE
    assert "4" not in A and B.count("4")==1 and B.startswith("134")
    assert max(cost(A,True),cost(B,True))==F(9,2)
    a,b = rings(data,tab,LEFT)
    c,d = rings(data,tab,RIGHT)
    assert a<ratio*a<b<0<c<ratio*d<d
    assert BETA+a<l1<BETA<r0<BETA+d
    return dict(left=n,right=m,ordinary_bound=str(max(lt,rt)),
                left_end=str(l1),right_start=str(r0),templates=len(LEFT)+len(RIGHT))


def replay():
    return dict(prefix_counts=lower.verify(),limit=str(LIMIT),beta=str(BETA),**upper())


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(replay(),indent=2,sort_keys=True))
