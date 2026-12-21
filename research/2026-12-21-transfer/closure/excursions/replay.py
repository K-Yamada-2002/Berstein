"""Replay all entrances with rational endpoints, and the 38-step lower bound."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from math import isqrt
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import os
import subprocess

from central import A,B,E,Q,Node,advance,union
from escape import STATES,chart

HERE=Path(__file__).resolve().parent
base=(2,)*10
epsilon=F(1,10**25)
root=F(isqrt(2*10**70),10**35)-1
shapes=(root-epsilon,root+epsilon+F(1,10**35))
ratios=(1-epsilon,1+epsilon)
o=chart.lg.scan(base)
m,M=[chart.lg.extremal_tail(o,b).outer(80) for b in (True,False)]


def apply(word,x):
    for d in reversed(word):
        x=1/(d+x)
    return x


def normalize(x):
    # Bound (x-m)(1+rM)/((M-m)(1+rx)) by independent factors.
    a,b=shapes
    u=max(0,x-m[1])*(1+a*M[0])/((M[1]-m[0])*(1+b*x))
    v=(x-m[0])*(1+b*M[1])/((M[0]-m[1])*(1+a*x))
    assert u<=v
    return u,v


@lru_cache(None)
def side(w):
    word=tuple(map(int,w))
    s=chart.lg.scan(base+word)
    assert s is not None
    i=chart.index[chart.key(base+word)]
    lo,hi=chart.shapes[i]
    width_unit=1<<40
    assert all(F(lo,width_unit)<=apply(word[::-1],r)<=F(hi,width_unit) for r in shapes)
    def point(low):
        x,y=chart.lg.extremal_tail(s,low^bool(len(word)%2)).outer(80)
        return sorted((apply(word,x),apply(word,y)))
    x,y=point(True)
    z,t=point(False)
    a,b=normalize(x)[0],normalize(y)[1]
    c,d=normalize(z)[0],normalize(t)[1]
    assert a<=b<c<=d
    return (a,b,c,d,i)


def project(x,y,t):
    return (x+t*y)/(1+t)


def verify_path(path,l,h,double=False):
    u,v="",""
    intervals=[]
    for pair in path:
        a,b=pair.split("/")
        assert a.startswith(u) and b.startswith(v) and 1<=len(a+b)-len(u+v)<=6
        u,v=a,b
        x,X,y,Y,i=side(u)
        z,Z,w,W,j=side(v)
        assert Y-x<=2*ratios[0]*(w-Z) and ratios[1]*(W-z)<=2*(y-X)
        intervals.append((min(project(x,z,t) for t in ratios),
                          max(project(X,Z,t) for t in ratios),
                          min(project(y,w,t) for t in ratios),
                          max(project(Y,W,t) for t in ratios)))
    assert i in STATES and j in STATES and 5<=len(path)<=7
    a,_,_,b=intervals[-1]
    assert F(l,Q)<a<b<F(h,Q)
    inside=intervals[:3]+(intervals[5:6] if double else [])
    for _,x,_,y in inside:
        assert 526*x+474*y<1000*a
    for x,_,y,_ in inside:
        assert 1000*b<474*x+526*y
    for x,X,y,Y in intervals[3:5 if double else 4]:
        assert 1000*b<526*x+474*y or 1000*a>474*X+526*Y
    return [int(a*10**15),-int(-b*10**15//1)]


def entrances():
    initial=Node()
    rows={(initial,initial):[(A-E,B+E)]}
    for _ in range(4):
        rows,_=advance(rows)
    outer=union((a-E,b+E) for p in rows.values() for a,b in p)
    assert outer[0][0]<A and outer[-1][1]>B
    gaps=[(b,c) for (a,b),(c,d) in zip(outer,outer[1:])]
    paths=[line.split() for line in (HERE/"paths.txt").read_text().splitlines()]
    assert len(gaps)==len(paths)==284
    boxes=[verify_path(path,l,h) for path,(l,h) in zip(paths,gaps)]
    largest=max(range(len(gaps)),key=lambda i:gaps[i][1]-gaps[i][0])
    return dict(checked=len(paths),lengths=Counter(map(len,paths)),
                largest=dict(line=largest+1,path=paths[largest],hull_1e15=boxes[largest]))


def two_steps():
    l,h=484986852*(Q//10**9),484986885*(Q//10**9)
    o=Node()
    rows={(o,o):[(l-E,h+E)]}
    counts=[]
    for _ in range(3):
        rows,_=advance(rows)
    for _ in range(2):
        assert not advance(rows)[0]
        # No height restriction. This is the whole convex hull.
        rows,_=advance(rows,half=500000000000)
        counts.append(len(rows))
    rows,_=advance(rows)
    assert union((max(l,a+E),min(h,b-E)) for p in rows.values() for a,b in p)==[[l,h]]
    path=["11/2","111/21","11111/2111","111113/21113","111113223/21113323",
          "111113223113/21113323311","111113223113311/21113323311212"]
    box=verify_path(path,l,h,True)
    return dict(free_pairs=counts,central_sixth=len(rows),path=path,hull_1e15=box)


def branching():
    with TemporaryDirectory() as path:
        t=Path(path)
        graph,mask=t/"graph",t/"unused"
        chart.write(graph,48)
        digest=sha256(graph.read_bytes()).hexdigest()
        assert digest==json.loads((HERE.parent/"tests.json").read_text())["chart"]
        mask.write_text("\n"*(2*chart.n**2*chart.width))
        subprocess.run([os.environ.get("CXX","c++"),"-O3","-std=c++17",HERE/"branch.cpp",
                        "-o",t/"branch"],check=True)
        result=json.loads(subprocess.check_output([t/"branch",graph,mask,"16","116","6"],
                          text=True,input=" ".join(map(str,STATES))))
        assert result["pairs"]==756 and len(result["steps"])==38
        assert result["steps"][-1][3]>result["unit"]
        return result


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    print(json.dumps(dict(entrances=entrances(),two_steps=two_steps(),branching=branching()),indent=2))
