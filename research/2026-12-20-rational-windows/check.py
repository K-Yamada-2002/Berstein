"""Finite hypotheses of the renewal argument. No numerical gap exponent is assumed."""
from fractions import Fraction as F
import gzip
from hashlib import sha256
import importlib.util
from itertools import product
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "2026-12-14-balanced-rational"
SPEC = importlib.util.spec_from_file_location("paired_returns", OLD / "verify.py")
paired = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(paired)
J = (F(5,19), F(19,24))
BINARY = (F(1,3), F(3,4))


def cf(w, x):
    for k in reversed(w):
        x = 1/(int(k)+x)
    return x


def hull(w, domain=J):
    return tuple(sorted(cf(w,x) for x in domain))


def compose(a,b):
    c,d,e,f = a
    p,q,r,s = b
    return c*p+d*r, c*q+d*s, e*p+f*r, e*q+f*s


def matrix(w):
    z = (1,0,0,1)
    for d in reversed(w):
        z = compose((0,1,1,int(d)),z)
    return z


def det(z):
    a,b,c,d = z
    return a*d-b*c


def transpose(z):
    a,b,c,d = z
    return a,c,b,d


def nonlinearity_test(u,v):
    # A common projective fixed point would give a common eigenvector.
    a,b = matrix(u),matrix(v)
    assert min(a+b)>0 and det(a)==det(b)==1
    ab,ba = compose(a,b),compose(b,a)
    obstruction = det(tuple(x-y for x,y in zip(ab,ba)))
    assert obstruction != 0
    return abs(obstruction)


def family(q, u,v, left,right, stem):
    assert len(left)==len(right)==2
    h = 0,q.denominator,q.denominator,3*q.denominator-q.numerator
    h = compose(transpose(matrix(u)),compose(h,matrix(v)))
    assert abs(det(h))==q.denominator**2
    for a,b in zip(left,right):
        assert a and b
        value = compose(transpose(matrix(a)),compose(h,matrix(b)))
        assert value in (h,tuple(-r for r in h))
    a,b = (w*2 for w in left)
    obstruction = nonlinearity_test(a,b)
    (x,y),(z,t) = hull(a),hull(b)
    assert J[0]<min(x,z)<max(y,t)<J[1] and (y<z or t<x)
    p,r = hull(stem)
    assert r-p < F(1,1000)
    _,_,c,d = matrix(stem)
    assert 0<c<=d
    distortion = ((c*J[1]+d)/(c*J[0]+d))**2
    upper = max(distortion/(k*J[0]+l)**2 for _,_,k,l in (matrix(a),matrix(b)))
    assert 0<upper<F(1,2)
    return obstruction,upper


def binary_system():
    for digit in "12":
        a,b = hull(digit,BINARY)
        assert BINARY[0]<=a<b<=BINARY[1]
    words = ("11","12","21","22")
    intervals = sorted(hull(w,BINARY) for w in words)
    assert all(l[1]<r[0] for l,r in zip(intervals,intervals[1:]))
    total = sum(1/(c*BINARY[1]+d) for _,_,c,d in map(matrix,words))
    assert total==F(6476,6435)>1
    return dict(lower_sum=str(total), nonlinearity=nonlinearity_test("11","22"))


def binary_return():
    # This extra pair uses no digit 3 away from the mark.
    left,right = ("12221","1221122"),("22112","2212211")
    assert set("".join(left+right))=={"1","2"}
    obs,upper = family(F(41,10),"12","21",left,right,"12"+6*left[0])
    return dict(center="41/10", left=left, right=right,
                nonlinearity=obs, derivative_upper=str(upper))


def main():
    if not __debug__:
        raise SystemExit("Enable assertions")
    # Compare serialized data as it appears in the earlier certificate.
    proof = paired.verify()
    assert proof==json.loads((OLD/"den220.json").read_text())
    assert J==paired.J
    data = gzip.decompress((OLD/"pairs.txt.gz").read_bytes())
    digest = sha256(data).hexdigest()
    assert digest=="41c30349a49a9335d9e60b69784059ddaf921f04d5431494b61bf641b368d26a"
    high,low = [],[]
    centers = set()
    maximum = 0
    for line in data.decode("ascii").splitlines():
        value,kind,u,v,a,b,c,d = line.split()
        q = F(value)
        assert q not in centers
        centers.add(q)
        if kind=="Y":
            assert min(len(u),len(v))>=2
        maximum = max(maximum,len(u),len(v))
        obs,upper = family(q,u,v,(a,c),(b,d),u+6*a)
        high.append(upper)
        low.append(obs)
    assert len(centers)==proof["checked"]==6184 and maximum==26
    pads = {}
    for kind,rule in paired.RULES.items():
        controls = proof["guards"][kind]["pads"]
        assert set(controls)=={w[:j] for w in rule for j in range(len(w))}
        assert max(map(len,rule))<=4 and all("3" in w for w in rule)
        for s,w in controls.items():
            assert len(w)<=1 and paired.legal(s+w+"2222",rule)
            for tail in product("12",repeat=4):
                assert paired.legal(s+w+"2222"+"".join(tail),rule)
        pads[kind]=len(controls)
    # Count centers strictly to the left of the exact hazel endpoint.
    def before(q):
        x=13369-2769*q
        return x>0 and x*x>452**2*10
    result = dict(sha256=digest, checked=len(centers),
                  below_hazel=sum(map(before,centers)), max_stem=maximum,
                  min_abs_det_AB_minus_BA=min(low), derivative_upper=str(max(high)),
                  universal_upper=str(((1+J[1])/(1+J[0]))**2/(2+J[0])**2),
                  contexts=pads, binary=binary_system(), extra=binary_return())
    print(json.dumps(result,indent=2))


if __name__=="__main__":
    main()
