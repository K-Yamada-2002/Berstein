"""Positive polynomial tests for the dimension loss per allowed digit."""
from fractions import Fraction as F
from math import ceil, floor
from hashlib import sha256
import json
import sys
from orders import HERE, data, Q41, Q43, BOUNDS
sys.path.insert(0,str(HERE.parent/"2026-12-28-rational-variation"))
from polynomial import S, BITS, R, leading
from cross import alternate

LIMITS = {Q41:("0.48646015","0.48646094",1470),
          Q43:("0.48739180","0.48739346",430)}


def terms(p, digit, m):
    """At t=1/2-r. Similar to rational-variation, with exponent 2<p<3."""
    assert 2<p<3 and digit in (1,2,3)
    b = F(2*digit+1,2)
    x = leading(b,p/2)
    low,high = (x*x)//S, -(-((x+1)**2)//S)
    assert low<high<=low+3
    N = m+35
    col = [F(1)]
    for n in range(1,N+1):
        col.append(col[-1]*(p+n-1)/(b*n))
    answer = []
    for k in range(m+1):
        l = [floor(min(low*v, high*v)) for v in col]
        h = [ceil(max(low*v, high*v)) for v in col]
        err = max(y-x for x,y in zip(l[:m+1],h[:m+1]))
        tail = 8*F(5,2)**k*R**(N+1)*S
        tail += sum(max(abs(l[j]),abs(h[j]))*R**j for j in range(m+1,N+1))
        answer.append((l[:m+1],err,ceil(tail)))
        w,nxt = F(0),[]
        for v in col:
            w = (v+w)/b
            nxt.append(v/2-w)
        col = nxt
    return answer


def vector(rows,mats,m,n,rate):
    # Discovery only. Signed packing need not be trusted by the tests.
    bits = 2*BITS+26
    mid,mask = 1<<(bits-1),(1<<bits)-1
    bias = sum(mid<<(bits*j) for j in range(m+1))
    packed = [[sum(x<<(bits*j) for j,x in enumerate(c)) for c,e,t in mat]
               for mat in mats]
    arcs = [[(j,packed[d]) for d,j in row] for row in rows]
    v = [[S]+[0]*m for _ in rows]
    norm = round((rate+F(1,4))*S)
    for _ in range(n):
        nxt = []
        for i,row in enumerate(arcs):
            y = bias+sum(a*x for j,col in row for a,x in zip(col,v[j]))
            w = []
            for u in v[i]:
                w.append(((y&mask)-mid+(u<<(BITS-2)))//norm)
                y >>= bits
            nxt.append(w)
        v = nxt
    return v


def test(rows,s,rate,sign,n,m=22):
    # sign=1 proves L v > rate v. sign=-1 proves the reverse.
    assert sign in (-1,1)
    mats = [[([S*int(i==j) for j in range(m+1)],0,0) for i in range(m+1)]]
    mats.extend(terms(4*s,d,m) for d in (1,2,3))
    v = vector(rows,mats,m,n,rate)
    a,b = rate.numerator,rate.denominator
    assert R==F(3,10)
    u = [3**j*10**(m-j) for j in range(m+1)]
    score = []
    for i,row in enumerate(rows):
        f = v[i]
        assert len(f)==m+1 and all(type(c) is int for c in f)
        assert f[0]*u[0]>sum(abs(x)*k for x,k in zip(f[1:],u[1:]))
        delta = [-S*a*x for x in f]
        cost = 0
        for d,j in row:
            assert 0<=d<=3 and 0<=j<len(rows)
            for x,(col,e,t) in zip(v[j],mats[d]):
                cost += abs(x)*b*(2*e+t)
                for k,c in enumerate(col):
                    delta[k] += x*b*c
        margin = (sign*delta[0]-cost)*u[0]
        margin -= sum(abs(x)*k for x,k in zip(delta[1:],u[1:]))
        assert margin>0,(i,s,rate,sign,F(margin,S*b*u[0]*f[0]))
        score.append((F(margin,S*b*u[0]*f[0]),i))
    z,i = min(score)
    second = alternate(rows,v,s,rate,sign)
    return dict(s=str(s),rate=str(rate),sign=sign,iterations=n,degree=m,
                min_times_10_16=floor(z*10**16),worst=i,alternate=second,
                witness_sha256=sha256(json.dumps(v).encode()).hexdigest())


def solve(q):
    lo,hi,n = LIMITS[q]
    s,t = BOUNDS[q]
    rows,result = data(q)
    result["lower"] = test(rows,F(t),F(lo),1,n)
    result["upper"] = test(rows,F(s),F(hi),-1,n)
    return result


if __name__=="__main__":
    print(json.dumps({str(q):solve(q) for q in BOUNDS},indent=2))
