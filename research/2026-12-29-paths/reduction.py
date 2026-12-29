"""The two optimal eight-digit bans imply all eleven old rules."""
from collections import defaultdict
import json

from contexts import run
from reader import F, old, G, ADJ, FIX
from eight import VOCAB, build, cap, same

S = (17,"11312112")
T = (21,"21311231")
U = (17,"1121311232")


def headers():
    # Give the fixed stem as much memory as is needed to start.
    # From state 17 or 21 the first digit before the core is forced.
    prev = defaultdict(list)
    for i,row in enumerate(ADJ):
        for d,j in enumerate(row,1):
            if j>=0:
                prev[j].append((i,str(d)))
    assert prev[17]==[(i,"2") for i in (8,11,13,22,27,30,31,33)]
    assert prev[21]==[(i,"1") for i in (7,18,19,20)]
    assert prev[33]==[(32,"3")] and prev[20]==[(17,"1")]
    return prev


def subpaths():
    hits = []
    for k,(sources,x,y,z) in enumerate(old.SIMPLE,1):
        w = x+y+z
        def origins(i):
            return [(v,u,t) for t,v in enumerate(run((i,w))) for j,u in (S,T)
                    if j==v and w.startswith(u,t)]
        order = [origins(i) for i in sources]
        assert len(order[0])==1 and all(a==order[0] for a in order)
        hits.append(dict(rule=k,sources=sources,occurrence=order[0][0]))
    return hits


def compare(left,right):
    def follow(rules):
        states,edges = G.machine(ADJ,rules)
        step = {(i,d):j for i,d,j in edges}
        assert len(step)==len(edges)
        return states,step

    a,x = follow(left)
    b,y = follow(right)
    pairs = [(1,1),(32,32)]
    transitions = 0
    for i,j in pairs:
        assert a[i][0]==b[j][0]
        for d in (1,2,3):
            u,v = x.get((i,d)),y.get((j,d))
            assert (u is None)==(v is None)
            if u is not None:
                transitions += 1
                if (u,v) not in pairs:
                    pairs.append((u,v))
    return dict(pairs=len(pairs),edges=transitions)


def check():
    assert (VOCAB[9],VOCAB[23])==(S,T)
    prev = headers()
    results = []
    for words in ((S,T),(S,T,U)):
        bare = tuple(((v,),"",w,"") for v,w in words)
        before = tuple((tuple(i for i,d in prev[v]),prev[v][0][1],w,"") for v,w in words)
        arms = [("112323","1323"),("121123" if len(words)==2 else "121122131123","1323")]
        assert same(arms,cap(words)[1])
        total = F(3),F(0)
        for prefix,period in arms:
            for _,link,_ in FIX:
                assert link not in prefix+period*(len(link)+2)
            a,b = old.d.g.arm((list(map(int,prefix)),list(map(int,period))),10)
            total = total[0]+a,total[1]+b
        nodes,edges,live = build(words)
        step = {(i,str(d)):j for i,d,j in edges}
        assert step[16,"2"]==16
        for word,goal in (("1111",1),("331",32)):
            i = 16
            for d in word:
                i = step[i,d]
            assert i==goal
        backward = {16}
        rounds = 0
        while backward!=live:
            more = {i for i,d,j in edges if j in backward}-backward
            assert more
            backward.update(more)
            rounds += 1
        results.append(dict(paths=words,earlier=compare(bare,old.SIMPLE+bare),
                            one_digit=compare(bare,before),pads=rounds,
                            rational=str(total[0]),sqrt10=str(total[1])))
    return dict(entries=subpaths(),checks=results)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(check(),indent=2))
