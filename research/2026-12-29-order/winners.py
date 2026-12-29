"""Check aperiodicity, strict height ceilings and pressure at the winners."""
from models import (F, sys, json, CUT, choice, Q, BELOW, graph, connected,
                    minimal, reverse, admits, paths, poly)
from tree import LIMITS

MID = {1:5312805062772,2:5739612628631,3:6309174874158,
       4:6443778791420,5:6491107417554,6:6491107417554,
       7:6502777697050,8:6504576200926,9:6507759193156,"S":6507633913374}


def graph_info(k):
    words = choice(k)
    rows = graph(words)
    connected(rows)
    bans = minimal(rows)
    assert max(map(len,bans))<=(9 if k=="S" else k)
    assert set(bans)==set(minimal(graph(bans)))
    assert (reverse(bans)==set(bans))==(k!=9)
    assert all(not admits(rows,w) for w in words)
    assert any(i==j for i,row in enumerate(rows) for j in row)
    assert all("3" in w for w in bans)
    if k=="S":
        assert choice(k,BELOW)==words
    vals = list(paths(rows))
    l,h = max(x[0] for x in vals),max(x[1] for x in vals)
    assert l<h<(Q if k==9 else BELOW) and h-l<F(1,10**24)
    assert k!=9 or l>BELOW
    u = int(l*10**18)
    assert u<l*10**18<h*10**18<u+1
    return dict(bans=bans,vertices=len(rows),edges=sum(j>=0 for row in rows for j in row),
                height_floor_18=u)


def verify(k):
    info = graph_info(k)
    rows = graph(choice(k))
    a = F(MID[k]-1,10**13)
    b = F(MID[k]+1,10**13)
    assert a>F(LIMITS[k])
    for d,x,w in ((1,a,"lower"),(-1,b,"upper")):
        info[w] = poly.test(rows,x,d,30,190)
    return info


if __name__=="__main__":
    assert graph_info(5)==graph_info(6)
    for k in sys.argv[1:] or CUT:
        k = int(k) if k!="S" else k
        print(k,json.dumps(verify(k)),flush=True)
