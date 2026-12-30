"""Regular minimal forbidden words and finite approximations from above."""
from optimal import data, extra, MID, T
from nearest import ordinary, reg, F, initial
import json

CENTER=[6005552741588,6342329501734,6461383551784,6483700675655,
        6502855392911,6507782708600,6508559802245]
PUMP = ["21 3", "211 132", "211 1322", "211 2132",
        "211 2132", "211 212312121", "21111 1211123121"]


def pump(rows,n):
    def go(state,w):
        for c in w:
            state=reg.image(rows,state,c)
        return state
    live=set(range(len(rows)))
    a,b=PUMP[n-1].split()
    u,v=go(live,a),go(live,a[1:])
    assert go(u,"11")==u and go(v,"11")==v
    assert go(u,b[:-1]) and go(v,b) and not go(u,b)
    return [a,"11",b]


def exclude(rows,k):
    """Minimal forbidden words up to and including k."""
    live=set(range(len(rows)))
    todo=[("",live,live)]
    out=[]
    for w,a,b in todo:
        if len(w)==k:
            continue
        for c in "123":
            x=reg.image(rows,a,c)
            y=reg.image(rows,b,c) if w else live
            assert x<=y
            if x!=y:
                if x:
                    todo.append((w+c,x,y))
                else:
                    out.append(w+c)
    return out


def outside(n):
    rows=ordinary(data(n)[0]|extra(n))
    triple=pump(rows,n)
    for k in range(2,14):
        words=exclude(rows,k)
        graph=reg.graph(frozenset(words))
        v=list(reg.paths(graph))
        low=max(h[0] for h in v)
        high=max(h[1] for h in v)
        if high<F("4.1"):
            break
        assert low>F("4.1")
        failed=low
    else:
        raise AssertionError(n)
    assert k>=3
    reg.connected(graph)
    assert all(any(row[x]==i for i,row in enumerate(graph)) for x in [1,2])
    center=CENTER[n-1]
    assert MID[n]+1<center-1
    checks=[reg.poly.test(graph,F(center-d,T),d,31,214) for d in [1,-1]]
    j=low*10**18//1
    assert j<low*10**18<high*10**18<j+1
    return dict(n=n,ordinary_pump=triple,least_safe_truncation=k,
                previous_floor_lower=failed*10**18//1,ceiling_floor=j,
                states=len(graph),forbidden=words,bounds=checks)


if __name__=="__main__":
    initial()
    print(json.dumps([outside(n) for n in sorted(MID)],indent=2))
