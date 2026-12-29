"""Find two different returns for every sampled matrix, then check both identities."""
from graphs import (HERE, corner, det, gcd, graph, inputs, inverse, matrix,
                    multiply, roots, run, solve, words)
from hashlib import sha256
from itertools import product
import json
import sys

if not __debug__:
    raise SystemExit("enable assertions")


def ordered(m):
    """Independent, naive enumeration of the box (no linear congruence)."""
    n = m*m
    r = n//10
    for a in range(n-r,n+r+1):
        for b,c in product(range(-r,r+1),repeat=2):
            d,k = divmod(n*n+b*c,a)
            if k==0 and abs(d-n)<=r and gcd(a,b,c,d)==1:
                yield a,b,c,d


def split(seq):
    return tuple(x for x in seq if x>0),tuple(-x for x in seq if x<0)


def check(h,edges,o,witness):
    (a,b),p,q=map(split,witness)
    i,j=run(edges,o,a),run(edges,o,b)
    M=multiply(inverse(matrix(b)),multiply(h,matrix(a)))
    assert det(M) in (det(h),-det(h))
    for u,v in (p,q):
        assert u and v
        assert run(edges,i,u)==i and run(edges,j,v)==j
        A=multiply(M,matrix(u))
        B=multiply(matrix(v),M)
        assert A in (B,tuple(-r for r in B))
    costs=[]
    for t in range(2):
        if p[t][0]!=q[t][0]:
            costs.append(max((sum(matrix(w)[2:])**2-1).bit_length()
                             for w in (p[t],q[t])))
    assert costs
    return min(costs)


def rows():
    small="131 2132 2312 2313 3132".split()
    edges,o=graph(small)
    assert (len(edges),o)==(10,2)
    common="131 21322 21323 2313 123121".split()
    for w in words("cp35")+common+[w[::-1] for w in common]:
        assert any(u in w for u in small)
    for m in range(1,15):
        assert list(ordered(m))==list(roots(m,10))
        stats=dict(m=m,total=0,states=0,peak=0,head=0,cycle=0,bits=0)
        sha=sha256()
        for h in ordered(m):
            assert det(h)==m**4
            status,n,pair=solve(h,edges,o,20000,branch=True)
            assert status=="pair",(m,h,status)
            bits=check(h,edges,o,pair)
            stats["states"]+=n
            stats["peak"]=max(stats["peak"],n)
            stats["head"]=max(stats["head"],len(pair[0]))
            stats["cycle"]=max(stats["cycle"],len(pair[1]),len(pair[2]))
            stats["bits"]=max(stats["bits"],bits)
            sha.update(bytes(4+x for word in pair for x in word+[0]))
            stats["total"]+=1
        stats["digest"]=sha.hexdigest()
        yield stats


def controls():
    # Two displaced sets even when the coarse root hulls overlap.
    misses={}
    for name,edges,o in inputs():
        for a,b,c,d in ((7,-2,2,11),(19,-6,6,31),(28,-9,4,45)):
            h=a,b,c,d
            assert corner(h)
            status,n,_=solve(h,edges,o)
            assert status=="miss"
            misses[name+":"+str(h)]=n
    return misses


if __name__=="__main__":
    data=dict(rows=list(rows()),misses=controls())
    if sys.argv[1:]==["--dump"]:
        print(json.dumps(data,indent=2))
    else:
        assert not sys.argv[1:]
        assert data==json.loads((HERE/"loops.json").read_text())
        print("pairs",sum(r["total"] for r in data["rows"]),
              "bits",max(r["bits"] for r in data["rows"]),
              "controls",len(data["misses"]))
