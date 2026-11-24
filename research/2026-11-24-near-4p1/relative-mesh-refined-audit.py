"""Independent exact rational interval audit of all-scale seeded spectral point mesh."""
import argparse,json,hashlib,gzip
from pathlib import Path
from math import isqrt
from itertools import product
from functools import lru_cache
from fractions import Fraction as Q

p=argparse.ArgumentParser(description=__doc__)
p.add_argument('input',type=Path)
p.add_argument('--threshold',default='1.0032')
a=p.parse_args()
limit=Q(a.threshold)
artifact=a.input.read_bytes()
source=gzip.decompress(artifact) if artifact.startswith(bytes((31,139))) else artifact
L,R,U,V='12122','2122','23112311','1111112221'
guards=(L+'2311',R+'111111')
ban='131 2313 3132 323 23121 12132 23122 22132 22312 21322'.split()
def legal(w):return not any(z in w for z in ban)
assert set(ban)=={z[::-1] for z in ban}
assert all(len(x)>=max(map(len,ban)) for x in (U,V,'22222'))
assert all(legal(x) and '3' not in x[:3] for x in (*guards,L,R))
assert legal('2'*10)

def interval(x):return (Q(x),Q(x))
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def neg(x):return (-x[1],-x[0])
def sub(x,y):return add(x,neg(y))
def mul(x,y):
    z=[a*b for a,b in product(x,y)]
    return min(z),max(z)
def div(x,y):
    assert 0<y[0] or y[1]<0
    return mul(x,(1/y[1],1/y[0]))
def sqrt(x):
    q=10**70;n=isqrt(x*q*q)
    assert n*n < x*q*q < (n+1)**2
    return Q(n,q),Q(n+1,q)
def matrix(w):
    a,b,c,d=1,0,0,1
    for k in map(int,w):a,b,c,d=b,a+k*b,d,c+k*d
    return a,b,c,d
def compose(m,n):
    a,b,c,d=m;e,f,g,h=n
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def act(m,q):
    a,b,c,d=m
    return (a*q+b)/(c*q+d)
def box(w,t):
    m=matrix(w)
    return tuple(sorted(act(m,z) for z in t))
def conj(prefix,word):
    m=matrix(prefix);a,b,c,d=m
    det=a*d-b*c
    return tuple(x*det for x in compose(compose(m,matrix(word)),(d,-b,-c,a)))
F,G=conj(L,U),conj(R,V)
reflect=(-10,11,0,10)
assert tuple(100*x for x in G)==compose(compose(reflect,F),reflect)
aa,b,c,d=F
assert aa*d-b*c==1 and aa+d==398
# Fixed-point quadratic c x²+(d−a)x−b. Check Q(sqrt(11)) coefficients.
f0,f1=Q(1328,1805),Q(3,1805)
assert c*(f0*f0+11*f1*f1)+(d-aa)*f0-b==0
assert (2*c*f0+d-aa)*f1==0 and f1>0
rt=sqrt(11)
alpha=sub(interval(f0),mul(interval(f1),rt))
beta=add(interval(f0),mul(interval(f1),rt))
lam=div(add(mul(interval(c),beta),interval(d)),add(mul(interval(c),alpha),interval(d)))
assert 0<lam[0]<=lam[1]<1
one=interval(1); eleven=interval(Q(11,10))
assert div(add(mul(interval(c),alpha),interval(d)),one)[0]>1
def h(x):return div(sub(x,alpha),sub(x,beta))
guard_max=Q(1,4000)
for i,w in enumerate(guards):
    v=box(w,(Q(1,4),Q(4,5)))
    y=h(v if i==0 else sub(eleven,v))
    assert -guard_max<y[0]<=y[1]<guard_max
rt2=sub(sqrt(2),one)
tailI=(Q(2637,10000),Q(3957,5000)); cap=Q(2049,500)
for w in '123':
    lo,hi=box(w,tailI)
    assert tailI[0]<=lo<=hi<=tailI[1]
assert 2+2*tailI[1]<cap
Ws=[''.join(t) for t in product('123',repeat=3)]
bulk=max(3+box(x,tailI)[1]+box(y,tailI)[1] for x,y in product(Ws,repeat=2) if legal(x[::-1]+'3'+y))
assert bulk<cap

@lru_cache(None)
def coord(w,i):
    assert len(w)>=len(guards[i]) and w.startswith(guards[i]) and set(w)<={'1','2','3'}
    prefix,blocks=[(L,U),(R,V)][i]
    for n in range(3):
        assert legal(prefix+blocks*n+w[len(prefix):]+'22222')
    x=box(w,rt2)
    v=h(x if not i else sub(eleven,x))
    assert -guard_max<v[0]<=v[1]<guard_max
    return v

def distortion(e):
    return Q(1)/(1+e)**2, Q(1)/(1-e)**2
coarse=distortion(guard_max)
fine=distortion(lam[1]*guard_max)
ans=[]
for sign,rows in zip((-1,1),json.loads(source),strict=True):
    def row(w,z):
        hx,hz=coord(w,0),coord(z,1)
        t=mul(mul(interval(sign),sub(alpha,beta)),sub(hx,hz))
        j=div(t,mul(sub(one,hx),sub(one,hz)))
        assert 0<t[0]<=t[1] and j[0]>0 and j[1]<Q(41,10)-cap
        assert t[1]*coarse[1]<Q(41,10)-cap
        return t,j
    values=sorted(row(w,z) for w,z in rows)
    ts,js=zip(*values)
    B0=max(y[1]/x[0] for x,y in zip(js,js[1:]))
    BN=max(y[1]/x[0] for x,y in zip(ts,ts[1:]))*(fine[1]/fine[0])
    assert 1<B0<limit and 1<BN<limit
    # A chain can invert locally; orient from first to last. If any
    # open gap between ends existed the chain would cross it at a forward step.
    assert js[0][1]<js[-1][0] and ts[0][1]*coarse[1]<ts[-1][0]*coarse[0]
    # Ranges spanned by each scaled chain overlap strictly; the smaller
    # annulus begins below the bigger, and its last dominates bigger's first.
    assert lam[0]*ts[-1][0]*coarse[0]>ts[0][1]*coarse[1]
    assert lam[1]*ts[0][1]*coarse[1]<ts[0][0]*coarse[0]
    assert js[-1][0]>Q(1,10**7)
    ans.append(dict(sign=sign,n=len(rows),max_ratio_n0=float(B0),max_ratio_n_positive=float(BN),
       overlap_factor_min=float(lam[0]*ts[-1][0]*coarse[0]/(ts[0][1]*coarse[1])),
       first_normalized=float(ts[0][0]),last_normalized=float(ts[-1][1])))
print(json.dumps(dict(sha256=hashlib.sha256(source).hexdigest(),artifact_sha256=hashlib.sha256(artifact).hexdigest(),threshold=str(limit),bulk_upper_approx=float(bulk),signed=ans),indent=2))
