"""Separate forced and optional occurrences under the eleven-rule height."""
from collections import defaultdict
from fractions import Fraction as F
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-29-nine-paths"))
from minimal import ADJ, G, RULES, STEMS, run


LOW = F("4.31135005")
HIGH = F("4.3113574")
PAD = "2"*10
U = 2**80
EXITS = 48


def enclosure(w, interval=(0, U)):
    l,h = interval
    for c in reversed(w):
        d = U*int(c)
        l,h = U*U//(d+h), -((-U*U)//(d+l))
    return l,h


def continuations():
    # All Hazel pasts including the crossing through the marked 3.
    # An edge away from the center is read backwards by negative labels.
    graph = defaultdict(list)
    for i,row in enumerate(ADJ[:34]):
        for d,j in enumerate(row,1):
            if j >= 0:
                graph[i].append((str(d),j))
                graph[~j].append((str(d),~i))
    roots = (1,32)
    fresh = 34
    for h,stem in enumerate(STEMS):
        state = ~roots[h]
        word = stem[::-1]+"3"+STEMS[1-h]
        for p,d in enumerate(word):
            child = roots[1-h] if p+1 == len(word) else fresh
            graph[state].append((d,child))
            state = child
            fresh += 1
    intervals = {i:(0,U) for i in graph}
    for _ in range(EXITS):
        new = {}
        for i,edges in graph.items():
            options = [enclosure(d,intervals[j]) for d,j in edges]
            new[i] = min(a for a,_ in options),max(b for _,b in options)
        intervals = new
    return intervals



def lower():
    D = continuations()
    forced, free = [], {}
    for k,(S,x,y,z) in enumerate(RULES,1):
        w = x+y+z
        assert set(w) <= set("123")
        for i in S:
            j = i
            for c in w:
                j = ADJ[j][int(c)-1]
                assert 0 <= j < 34
            a,p = max((3+F(enclosure(w[:p][::-1],D[~i])[0]+
                           enclosure(w[p+1:],D[j])[0],U),p)
                      for p,c in enumerate(w) if c == "3")
            if a > HIGH:
                forced.append((k,i,p+1,str(a)))
            else:
                free[k,i] = w
    assert len(forced) == 11 and len(free) == 10
    assert min(forced,key=lambda row:F(row[-1]))[:2] == (9,8)
    return forced,free


def ceiling(word, omit=-1):
    return max(3+F(enclosure(word[:p][::-1])[1]+enclosure(word[p+1:])[1],U)
               for p,c in enumerate(word) if c == "3" and p != omit)


def markers(free):
    # A complete marker also distinguishes the two-sided label shifts:
    # the initial pad fixes the ordinary state for every legal reading.
    possible = set(range(34))
    for _ in PAD:
        possible = {ADJ[i][1] for i in possible if ADJ[i][1] >= 0}
    assert possible == {16}
    choices = []
    for row in (HERE/"choices.txt").read_text().splitlines():
        k,i,l,r = row.split()
        pair = int(k),int(i)
        a,b = "111111"+l,"" if r == "-" else r
        w = PAD+a+free.pop(pair)+b+PAD
        assert set(w) <= set("123")
        m = ceiling(w)
        assert m < LOW
        state,hits = 16,[]
        for p,c in enumerate(w):
            for h,(S,x,y,z) in enumerate(RULES,1):
                v = x+y+z
                if state in S:
                    if w.startswith(v,p):
                        hits.append((p,h,state))
                    # No unfinished occurrence at the end of the marker.
                    assert not v.startswith(w[p:])
            state = ADJ[state][int(c)-1]
            assert 0 <= state < 34
        assert state == 16 and hits == [(len(PAD+a),*pair)]
        choices.append((*pair,w,str(m)))
    assert not free
    assert all((k,i) != (h,j) or a == b
               for k,i,a,_ in choices for h,j,b,_ in choices)
    return choices


def ordinary():
    nodes,edges = G.machine(ADJ,RULES)
    good = {(i,str(d)):j for i,d,j in edges}
    assert len(good) == len(edges)
    def read(i,w):
        for d in w:
            i = good[i,d]
        return i
    assert nodes[16] == (16,())
    for i in (1,32):
        assert nodes[i] == (i,()) and read(i,PAD) == 16
    for w in ("2","122","1222"):
        assert read(16,w) == 16
    brackets = []
    for words in (("221","2221"),("122","2122")):
        a,b = sorted(enclosure(w+PAD) for w in words)
        l,h = enclosure(PAD)
        assert a[1] < l < h < b[0]
        brackets.append([a[1],l,h,b[0]])
    assert max(map(len,G.padding(nodes,edges))) <= 4
    def visited(i):
        seen = [i]
        for j in seen:
            for c in "123":
                if (j,c) in good and good[j,c] not in seen:
                    seen.append(good[j,c])
        return sorted(seen)
    comp = visited(16)
    assert comp == visited(1) == visited(32) and len(comp) == 77
    ids = {v:i for i,v in enumerate(comp)}
    rows = [[ids[good[i,c]] if (i,c) in good else -1 for c in "123"]
            for i in comp]
    assert sum(v >= 0 for row in rows for v in row) == 191
    return brackets,rows


def roots():
    a,b = [s+PAD for s in STEMS]
    s = a[::-1]+"3"+b
    m = ceiling(s,len(a))
    assert m < LOW
    l,h = [3+F(x+y,U) for x,y in zip(enclosure(a),enclosure(b))]
    assert F("4.3115041") < l < h < F("4.3115042")
    return dict(fixed=str(m),central=[str(l),str(h)])


def check():
    guard = G.guard(RULES,run.exact)
    assert LOW < F(guard["lower"]) < F(guard["upper"]) < run.BOUND < HIGH
    assert guard["exact"] == list(map(str,run.VALUE))
    forced,free = lower()
    return dict(denominator=U,rounds=EXITS,exact=guard["exact"],
                forced=forced,optional=markers(free),fixed=roots(),
                brackets=ordinary()[0])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable Python assertions")
    if sys.argv[1:] == ["--graph"]:
        print(json.dumps(ordinary()[1]))
    else:
        print(json.dumps(check(),indent=2))
