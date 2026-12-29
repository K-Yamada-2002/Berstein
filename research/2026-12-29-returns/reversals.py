"""Small exact checks for the two transposed continuations."""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("enable assertions")
HERE=Path(__file__).resolve().parent
D=HERE.parent/"2026-12-29-diagonal"
sys.path.insert(0,str(D))
from threshold import graph


U,V="1112","2111"


def mat(w):
    a,b,c,d=1,0,0,1
    for k in map(int,w):
        a,b,c,d=b,a+k*b,d,c+k*d
    return a,b,c,d


def val(w,x):
    a,b,c,d=mat(w)
    return (a*x+b)/(c*x+d)


def test():
    # Polynomial identity in z,r. Use independent univariate grids
    # larger than the degree in either variable after clearing.
    assert mat(U)==(2,5,3,8) and mat(V)==(2,3,5,8)
    def poly(w,z,r):
        a,b,c,d=mat(w)
        return (a*z+b,(c+r*a)*z+d+r*b)
    for z,r in product(range(5), repeat=2):
        p,q=poly(U,z,r)
        s,t=poly(V,z,r)
        assert p*t-q*s==4*(2+z)**2
        assert q*t==4*(2+z)**2*(2+r)**2-(z-r)**2
    count=0
    for i in range(7):
        for letters in product("123",repeat=i):
            w="".join(letters)
            a,b,c,d=mat(w)
            r=F(c,d)
            assert mat(w+"2")[3]==c+2*d
            for z in (F(1,4),F(4,5),r):
                e=(1/(2+z)-1/(2+r))/2
                s=F((-1)**i,(c+2*d)**2)
                assert (val(w+U,z)-val(w+V,z))*(1-e*e)==s
                count+=1
    return count


def audit(bans):
    assert sorted(bans)==sorted(w[::-1] for w in bans)
    assert all('3' in w for w in bans)
    rows,o=graph(bans)
    def follow(i,w):
        for d in w:
            assert i>=0
            i=rows[i][int(d)-1]
        return i
    assert rows[o][1]==o and any(i==p[0] for i,p in enumerate(rows))
    assert follow(o,U+"22")==follow(o,V+"22")==o
    to={o:""}
    for k in range(len(rows)):
        for i,e in enumerate(rows):
            for d,j in enumerate(e,1):
                if j in to and (i not in to or len(to[i])>len(to[j])+1):
                    to[i]=str(d)+to[j]
    assert len(to)==len(rows) and all(follow(i,w)==o for i,w in to.items())
    # Pair a path arriving at o with its reversal departing there.
    # For the continuation from the *entire* reversed past, the two
    # states need not be equal.
    queue=[(o,o)]
    checked=0
    for u,v in queue:
        for i,row in enumerate(rows):
            for d,j in enumerate(row):
                if j==u:
                    z=rows[v][d]
                    assert z>=0
                    checked+=1
                    if (i,z) not in queue:
                        queue.append((i,z))
    assert {i for i,v in queue}==set(range(len(rows)))
    return dict(bans=bans,states=len(rows),hub=o,matched=len(queue),
                reversed=checked,connector=max(map(len,to.values())))


if __name__=="__main__":
    sets={k:v["bans"] for k,v in json.loads((D/"threshold.json").read_text()).items()}
    sets["three"]="1313 3131 21312".split()
    result=dict(checks=test(), graphs={k:audit(b) for k,b in sets.items()})
    print(json.dumps(result,indent=2,sort_keys=True))
