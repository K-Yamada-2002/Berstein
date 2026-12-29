"""Read the 11-rule graph forward, inward or across a fixed connector."""
from collections import defaultdict
from fractions import Fraction as F
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-28-run"))
import eleven as old

G = old.d.guard
ADJ = G.q.chart_data()
MASKS = G.q.MASKS
LAYERS = json.loads((old.d.plan.OLD/"branch/layers.json").read_text())
assert MASKS == {int(i):m for i,m in LAYERS["active"].items() if int(i)<34 and m}
NODES, EDGES = G.machine(ADJ,old.SIMPLE)
assert len(NODES)==87 and len(EDGES)==217
FIX = ((1,"11111131231",32),(32,"13213111111",1))
NEXT = defaultdict(list)
LIVE = [1,32]
for v in LIVE:
    for i,d,j in EDGES:
        if v==i:
            active = bool(MASKS.get(NODES[i][0],0) & (1<<d))
            NEXT[i].append((str(d),j,active))
            if j not in LIVE:
                LIVE.append(j)
assert len(LIVE)==77


def graph():
    edges = defaultdict(list)
    for i in LIVE:
        for d,j,active in NEXT[i]:
            edges[i].append((d,j,active))
            edges[~j].append((d,~i,active))
    fresh = len(NODES)
    for i,w,j in FIX:
        v = ~i
        for t,d in enumerate(w):
            u = j if t+1==len(w) else fresh
            edges[v].append((d,u,False))
            fresh += 1
            v = u
    assert all(j in edges for v in edges for _,j,_ in edges[v])
    return edges


def product(k):
    # Keep the roots 1 and 32 in their old positions.
    nodes = [(i,0) for i in range(34)]
    index = {u:j for j,u in enumerate(nodes)}
    reach = [1,32]
    edges = []
    for x in reach:
        i,n = nodes[x]
        for d,j,active in NEXT[i]:
            m = n+1 if active else 0
            if m>=k:
                continue
            dest = (j,m)
            if dest not in index:
                index[dest] = len(nodes)
                nodes.append(dest)
            y = index[dest]
            if y not in reach:
                reach.append(y)
            edges.append((x,int(d),y))
    # At the threshold there can be dead ends with only active exits.
    while True:
        live = {i for i,d,j in edges}
        if live==set(reach):
            break
        reach = [i for i in reach if i in live]
        edges = [(i,d,j) for i,d,j in edges if j in live]
    assert 1 in reach and 32 in reach
    return nodes,edges,reach


def bounds(x,y):
    def one(z):
        return G.q.enclosure(tuple(list(map(int,w)) for w in z))
    return tuple(3+a+b for a,b in zip(one(x),one(y)))


def compare(x,y):
    l,p = x
    r,q = y
    stop = max(len(l),len(r))+len(p)*len(q)
    for i,(a,b) in enumerate(zip(l+p*stop,r+q*stop)):
        if i==stop:
            break
        if a!=b:
            return 1 if (a<b)==(i%2==0) else -1
    return 0


def best(edges,states):
    """The extreme in a finite digit graph, including the starting parity."""
    steps = frozenset(states)
    found = {}
    s = ""
    while (steps,len(s)%2) not in found:
        found[steps,len(s)%2] = len(s)
        choices = defaultdict(set)
        for i in steps:
            for d,j,*_ in edges[i]:
                choices[d].add(j)
        d = (min if len(s)%2==0 else max)(choices)
        s += d
        steps = frozenset(choices[d])
    a = found[steps,len(s)%2]
    return s[:a],s[a:]


def two():
    # Enclose every unrestricted contender. The fixed 3's have the
    # same upper bound for all sublanguages, even at very small k.
    phase = graph()
    cap = G.extrema(NODES,EDGES,100)
    assert F(cap["fixed"],G.A) < F("4.135")
    others = []
    for i in LIVE:
        for d,j,a in NEXT[i]:
            if d!="3":
                continue
            x,y = best(phase,[~i]),best(phase,[j])
            if (i,j) in ((46,53),(49,56)):
                assert a
                if i==49:
                    x,y = y,x
                assert compare(x,("112311","1311"))==0
                assert compare(y,("121122131123","1323"))==0
            else:
                others.append(bounds(x,y)[1])
    assert max(others)<F("4.311224")
    return dict(count=len(others),upper=G.q.decimal_bound(max(others),26,True))


def special(k):
    nodes,edges,reach = product(k)
    ci = defaultdict(list)
    for i,d,j in edges:
        ci[i].append((str(d),j))
        ci[~j].append((str(d),~i))
    fresh = len(nodes)
    for i,w,j in FIX:
        v = ~i
        for t,d in enumerate(w):
            u = j if t+1==len(w) else fresh
            ci[v].append((d,u))
            fresh += 1
            v = u
    assert all(t in ci for v in ci for _,t in ci[v])
    values = []
    for i,d,j in edges:
        if d==3:
            x,y = best(ci,[~i]),best(ci,[j])
            values.append((*bounds(x,y),i,j,x,y))
    lo,hi,i,j,x,y = max(values)
    assert F("4.135")<lo
    ties = []
    for a,b,u,v,q,t in values:
        if b>=lo:
            assert any(compare(x,c)==compare(y,d)==0 for c,d in ((q,t),(t,q)))
            ties.append((nodes[u],nodes[v]))
    return dict(states=len(reach),edges=len(edges),ties=ties,
                left=x,right=y,lower=G.q.decimal_bound(lo,49),
                upper=G.q.decimal_bound(hi,49,True))


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(two())
    for k in range(1,11):
        print(k,special(k))
