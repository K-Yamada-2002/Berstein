"""Language inclusion, full binary paths and return bounds at the short optimizers."""
from models import choice, graph, admits, F, json, reverse, connected
from winners import graph_info


def bans(k):
    return reverse(choice(9)) if k=="R" else choice(k)


def facts(k):
    rows = graph(bans(k))
    connected(rows)

    def step(i,w):
        for d in w:
            i = rows[i][int(d)-1]
            if i<0:
                break
        return i

    all_states = range(len(rows))
    hub, = {step(i,"22") for i in all_states}-{-1}
    assert step(hub,"2")==hub
    binary = [hub]
    for i in binary:
        for d in "12":
            j = step(i,d)
            assert j>=0
            if j not in binary:
                binary.append(j)
    assert all(step(i,"22")==hub for i in binary)
    back = {hub}
    m = 0
    while len(back)<len(rows):
        back |= {i for i,r in enumerate(rows) if back.intersection(r)}
        m += 1
        assert m<=4
    assert F(graph_info(9 if k=="R" else k)["height_floor_18"]+1,10**18)<F("4.0999995")
    supersets = [str(j) for j in (5,7,8,9,"S","R") if
                 not any(admits(rows,w) for w in bans(j))]
    return dict(vertices=len(rows),edges=sum(j>=0 for row in rows for j in row),hub=hub,binary=binary,max_return=m,supersets=supersets)


if __name__=="__main__":
    print(json.dumps({str(k):facts(k) for k in (5,7,8,9,"S","R")},indent=2))
