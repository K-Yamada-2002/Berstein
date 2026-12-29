"""Trigger overlap, isolated maxima and direction of the hidden graft."""
from pathlib import Path
import sys
from collections import Counter

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-29-thresholds"))
from positions import (FREE, ADJ, LOW, TARGET, F, allowed, bounds, endpoint,
                       occurrences, extremal, exact, triggers, eight, json)

# Reading outward, before and after a 3.
A,B = ("121123","1323"),("11231","3231")
MAX = A,B
row20 = 20,"121311231"
row33 = 33,"211312112"
U = F("4.31181")


def lanes(d):
    a = {16 if d>0 else ~16}
    for k in range(34):
        if len(a)==34:
            return k
        a = {y for i in a for _,y in FREE.g[i]}
    raise AssertionError


def bridge(g,s,t):
    q = [(s,"")]
    seen = {s}
    for j,w in q:
        if j==t:
            return w
        for d,v in g.g[j]:
            if v not in seen:
                q.append((v,w+d))
                seen.add(v)
    raise AssertionError


def check():
    assert len(ADJ)==34 and ADJ[16][1]==16
    assert all(c<34 for row in ADJ for c in row)
    table,_ = triggers()
    g,links = occurrences()
    # The two-loop in the decorated graph includes live suffixes.
    hub = 37
    assert g.nodes[hub][0]==16 and g.run(hub,"2")== (hub,[])
    assert len(g.live)==78 and g.live==g.core() and hub in g.live
    large = {}
    for address,(j,x,y) in table.items():
        if bounds(x,y)[0]>TARGET:
            large[address]=(x,y)
        else:
            assert allowed((x,y),LOW)
    assert len(large)==22
    peak = {k for k,arms in large.items() if bounds(*arms)[1]>=U}
    assert peak=={row20,row33}
    assert exact(MAX)==["13369/2769","-452/2769"]
    diff = []
    # y is the fixed maximum of the unobserved right arm for a past test.
    for (i,w),(x,y) in large.items():
        pairs = links[i,w]
        right = extremal(g,{v for u,v in pairs},w[4:],False)
        left = extremal(g,{~u for u,v in pairs},w[:3][::-1],False)
        assert eight.compare(y,right)==0
        if eight.compare(x,left):
            assert eight.compare(x,left)>0
            diff.append((i,w))
        if (i,w) in peak:
            assert eight.same((x,y),MAX)
            assert eight.compare(x,left)==0
    assert len(diff)==5
    entry=endpoint(g,LOW[::-1])["pair"]
    assert entry==(18,"121311233") and eight.compare(large[entry][1],LOW[0])==0
    joins = []
    for x,y in (MAX,MAX[::-1]):
        e = endpoint(g,(x,y))
        i,j = e["loops"]
        assert g.run(i,x[1][::-1])==(i,[])
        assert g.run(j,y[1])==(j,[])
        assert all("22" not in a+p*2 for a,p in (x,y))
        assert "22" not in e["word"]
        l,r = bridge(g,hub,i),bridge(g,j,hub)
        assert g.run(hub,l+e["word"]+r,True)==(hub,[len(l)+e["mark"]+5])
        joins.append(dict(**e,enter=l,leave=r))
    assert {z["pair"] for z in joins}==peak
    for w in ("1323","3231","2313"):
        a,b,c,d = 1,0,0,1
        for k in map(int,w):
            a,b,c,d = b,a+k*b,d,c+k*d
        assert a*d-b*c==1 and a+d==38
    earlier = max(bounds(x,y)[1] for k,(x,y) in large.items() if k not in peak)
    return dict(ordinary=ADJ,to16=lanes(-1),from16=lanes(1),
                edges=sum(k>=0 for row in ADJ for k in row),
                triggers=[list(k) for k in large],left_failures=diff,
                loops=joins,cap=exact(MAX),rounded=eight.interval(*bounds(*MAX)),
                upper_other=str(earlier))


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(check(),indent=2))
