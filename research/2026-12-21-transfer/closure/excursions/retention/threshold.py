"""Bound the common confinement cost for all 284 prescribed open tests."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import os
import subprocess
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from central import A,B,E,Q,Node,advance,union
from replay import F,STATES,chart,side,project,ratios
sys.path.pop(0)

S=10**12
CRITICAL=150274244050
CENTER=F(26,1000)
H=F(CRITICAL,S)
INNER=F(15,100)


def gaps():
    o=Node()
    rows={(o,o):[(A-E,B+E)]}
    for _ in range(4):
        rows,_=advance(rows)
    outer=union((a-E,b+E) for p in rows.values() for a,b in p)
    assert len(outer)==285 and outer[0][0]<A and outer[-1][1]>B
    return [(b,c) for (a,b),(c,d) in zip(outer,outer[1:])]


def exclude(gap,half,steps=6,fixed=3):
    l,h=gap
    o=Node()
    rows={(o,o):[(l-E,h+E)]}
    counts=[]
    for step in range(1,steps+1):
        rows,_=advance(rows,half=26*10**9 if step<=fixed else half)
        rows={k:t for k,pieces in rows.items()
              if (t:=[(a,b) for a,b in pieces if b+E>l and a-E<h])}
        counts.append(len(rows))
        if not rows:
            break
    return counts


def segment(u,v):
    x,X,y,Y,i=side(u)
    z,Z,w,W,j=side(v)
    assert Y-x<=2*ratios[0]*(w-Z) and ratios[1]*(W-z)<=2*(y-X)
    box=(min(project(x,z,t) for t in ratios),max(project(X,Z,t) for t in ratios),
         min(project(y,w,t) for t in ratios),max(project(Y,W,t) for t in ratios))
    return box,i,j


def piece(l,r,half):
    return ((l+r)/2-half*(r-l),(l+r)/2+half*(r-l))


def verify(path,gap,limit=H,fixed=3,terminal=INNER):
    u,v="",""
    intervals=[]
    for pair in path:
        a,b=pair.split("/")
        assert a.startswith(u) and b.startswith(v) and 1<=len(a+b)-len(u+v)<=6
        u,v=a,b
        box,i,j=segment(u,v)
        intervals.append(box)
    assert i in STATES and j in STATES and len(path)>=4
    # It is enough to transport the last retained subinterval.
    x,X,y,Y=intervals[-1]
    lo,hi=piece(x,y,terminal)[0],piece(X,Y,terminal)[1]
    l,h=gap
    assert F(l,Q)<lo<hi<F(h,Q)
    cost=[]
    for k,(x,X,y,Y) in enumerate(intervals[:-1]):
        half=CENTER if k<fixed else limit
        assert piece(X,Y,half)[0]<lo and hi<piece(x,y,half)[1], (path,k)
        cost.append(max(F(1,2)-(lo-X)/(Y-X), (hi-x)/(y-x)-F(1,2)))
    return max(cost[fixed:]+[terminal]),lo,hi


def check():
    cases=gaps()
    bad=exclude(cases[211],CRITICAL-1)
    assert bad[-1]==0
    paths=[row.split() for row in (HERE/"narrow.txt").read_text().splitlines()]
    assert len(paths)==len(cases)==284
    data=[verify(path,gap) for path,gap in zip(paths,cases)]
    cost,lo,hi=data[211]
    assert (CRITICAL-1)<cost*S<CRITICAL
    local=(485843767065*10**56,485843767098*10**56)
    assert cases[260][0]<local[0]<local[1]<cases[260][1] and data[260][0]<=INNER
    bad_local=exclude(local,257135310000,9)
    assert len(bad_local)==9 and bad_local[-1]==0
    path=(HERE/"local.txt").read_text().split()
    bound,a,b=verify(path,local,F("0.25713532"))
    assert F("0.25713531")<bound<F("0.25713532")
    local_length=len(path)
    local_bounds=[int(a*10**24),-(-b*10**24//1)]
    early=[line.split() for line in (HERE/"early.txt").read_text().splitlines()]
    alt=(HERE/"early-local.txt").read_text().split()
    assert len(early)==len(cases)
    for path,gap in zip(early,cases):
        verify(path,gap,F("0.06"),2,F("0.06"))
    _,a,b=verify(alt,local,F("0.06"),2,F("0.06"))
    tight=[row.split() for row in (HERE/"tight.txt").read_text().splitlines()]
    assert len(tight)==len(cases)
    lower=exclude(cases[253],42652300000,fixed=2)
    assert lower[-1]==0
    costs=[verify(path,gap,F("0.04265231"),2,F("0.042"))[0]
           for path,gap in zip(tight,cases)]
    assert F("0.04265230")<costs[253]<F("0.04265231")
    small=(HERE/"tight-local.txt").read_text().split()
    small_lower=exclude(local,53791442500,8,2)
    assert small_lower[-1]==0
    small_cost,_,_=verify(small,local,F("0.0537914426"),2,F("0.042"))
    assert F("0.0537914425")<small_cost<F("0.0537914426")
    return dict(tight_local=dict(negative_counts=small_lower,entry_length=len(small),
                                 positive_halfwidth_trillionths=53791442600),
                tight=dict(negative_counts=lower,entry_lengths=Counter(map(len,tight)),
                           positive_halfwidth_trillionths=42652310000,
                           critical_gap_Q=cases[253],at_most_0042=sum(c<=F("0.042") for c in costs)),
                early=dict(entry_lengths=Counter(map(len,early)),
                           hull_1e24=[int(a*10**24),-(-b*10**24//1)]),
                local=dict(negative_counts=bad_local,entry_length=local_length,
                           hull_1e24=local_bounds),
                negative_counts=bad,entry_lengths=Counter(map(len,paths)),
                positive_halfwidth_trillionths=CRITICAL,
                critical_gap_Q=cases[211],critical_hull_1e24=[int(lo*10**24),-(-hi*10**24//1)],
                below_015=sum(c<=INNER for c,a,b in data))


def branching():
    with TemporaryDirectory() as tmp:
        t=Path(tmp)
        graph,mask=t/"graph",t/"unused"
        chart.write(graph,48)
        digest=sha256(graph.read_bytes()).hexdigest()
        assert digest==json.loads((HERE.parents[1]/"tests.json").read_text())["chart"]
        mask.write_text("\n"*(2*chart.n**2*chart.width))
        subprocess.run([os.environ.get("CXX","c++"),"-O3","-std=c++17",HERE/"stay.cpp",
                        "-o",t/"stay"],check=True)
        results={}
        for bins,power,band,steps in [(12,88,150000,13),(16,64,60000,13),(16,50,42000,23)]:
            result=json.loads(subprocess.check_output([t/"stay",graph,mask,str(bins),
                               str(power),str(band)],text=True,input=" ".join(map(str,STATES))))
            assert result["pairs"]==756 and len(result["steps"])==steps
            assert result["steps"][-1][3]>result["unit"]
            results[str(band)]=result
        return results


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    print(json.dumps(dict(entrances=check(),branching=branching()),indent=2))
