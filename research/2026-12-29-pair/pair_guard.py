"""Compute the height and check the minimal digit bans for the two cores."""
from fractions import Fraction as F
import json
from math import isqrt
from types import FunctionType

from build_rescue import Pair, w, RULES

G, literal = w.postwindow.G, w.postwindow.D.literal
VALUE = F(16867,3834), -F(107,3834)
LOW,BOUND = F("4.31106841"), F("4.311068411675008715")
EXTRA = ("3211312112", "221121311231", "321121311231", "1121121311231", "2121121311231",
         "23121121311231", "33121121311231", "3113121121311231")


def forbidden():
    nodes,edges = Pair.graph()
    step = {(i,str(d)):j for i,d,j in edges}
    assert len(edges)==len(step)
    live = [1,32]
    for i in live:
        for x in "123":
            j = step.get((i,x))
            if j is not None and j not in live:
                live.append(j)
    v = set(live)
    assert len(nodes)==50 and len(edges)==126 and len(v)==47
    assert sum(i in v for i,d,j in edges)==117
    reach = {16}
    for _ in range(len(v)):
        reach |= {j for i,d,j in edges if i in reach}
    assert reach==v

    def image(states,d):
        return {step[i,d] for i in states if (i,d) in step}

    # For each nonempty surviving word u store the images of u
    # and of u without its first digit. Equality is permanent.
    todo = [(x,image(v,x),v) for x in "123"]
    missing = []
    for u,p,q in todo:
        assert p and p<=q and len(u)<=15
        if p==q:
            continue
        for d in "123":
            a,b = image(p,d),image(q,d)
            if a and a!=b:
                todo.append((u+d,a,b))
            elif not a and b:
                missing.append(u+d)
    base = json.loads((literal.HERE.parent/"2026-12-20-width/hazel.json").read_text())["bans"]
    assert len(missing)==19 and set(missing)==set(base)|set(EXTRA)
    return dict(reachable=len(v),transitions=117,words_checked=len(todo),
                longest=max(len(t[0]) for t in todo),minimal=missing)


def words():
    # The core bans already imply the earlier six. Test without them.
    graph = FunctionType(literal.graph.__code__,dict(vars(literal),OLD=()))
    roots,nodes,edges = graph(EXTRA)
    comp = literal.equivalent(roots,edges,RULES)
    assert (len(nodes),len(edges))==(105,259)
    assert comp==dict(paired_states=107,transitions=265)
    return dict(roots=roots,states=len(nodes),edges=len(edges),comparison=comp,
                bound=literal.height(roots,edges))


def exact(left,right):
    assert G.q.exact10(left)==(F(160,213),-F(2,213))
    assert G.q.exact10(right)==(F(35,54),-F(1,54))
    assert G.in_sqrt10(left,right)==VALUE
    return VALUE


def guard():
    cap = G.guard(RULES,exact)
    assert cap["graph_sha256"]=="b1f67d864a631889a708b6cf6a71b2790bca3d79fe9f5c82e4fe3ba485a70276"
    assert cap["ties"]==[[38,40]] and cap["candidates"]==38
    assert tuple(map(F,cap["exact"]))==VALUE and max(map(len,cap["pads"]))<=4
    facts,check = forbidden(),words()
    unit = 10**90
    a,b = VALUE
    hi = a+b*isqrt(10*unit**2)/unit
    lo = hi+b/unit
    assert LOW < BOUND-F(1,10**18) < F(cap["lower"]) < lo < hi < F(cap["upper"]) < BOUND
    bound = check["bound"]
    assert F(bound["fixed_upper"],bound["denominator"]) < lo
    assert hi < F(bound["arm_upper"],bound["denominator"]) < BOUND
    return dict(guard=cap,language=facts,literal=check)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(guard(),indent=2))
