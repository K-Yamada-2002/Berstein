"""Two free languages for sparse insertion of prescribed high positions."""
from __future__ import annotations

from fractions import Fraction as F
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
WIDTH, FIBER = [HERE.parent/("2026-12-20-"+name) for name in ("width","fiber")]
sys.path[:0] = [str(WIDTH),str(FIBER)]
from maxima import Language, core, digits, maximum
from transfer import verify
del sys.path[:2]

BOUNDS = {"cp35": "0.65070510173131", "rose": "0.68300498063936"}


def words(name):
    if name=="cp35":
        return json.loads((WIDTH/"maxima.json").read_text())[name]["bans"]
    assert name=="rose"
    p="1323"*6
    return json.loads((WIDTH/"hazel.json").read_text())["bans"]+[p,p[::-1]]


def graph(bans):
    lang=Language([1,2,3],map(digits,bans))
    size=core(lang)  # checks strong connectivity after deleting transient vertices
    live=set(lang.states)
    while True:
        new={t for s in live for t in lang.transitions[s].values() if t is not None}
        assert new<=live
        if new==live:
            break
        live=new
    index={s:i for i,s in enumerate(sorted(live))}
    hub=lang.scan([2]*max(map(len,bans)))
    assert len(index)==size and hub in index and lang.step(hub,2)==hub
    edges=[[index.get(lang.step(s,d),-1) for d in (1,2,3)] for s in index]
    return edges,index[hub]


def check(name):
    bans=words(name)
    result=maximum(bans)
    bound=F("4.09999") if name=="cp35" else F("4.3118997824499431354047")
    assert F(result["upper"])<bound
    edges,hub=graph(bans)
    assert result["core"]==len(edges)
    vec=[list(map(int,line.split())) for line in (HERE/(name+".poly")).read_text().splitlines()]
    assert len(edges)==len(vec) and all(len(row)==32 for row in vec)
    s=F(BOUNDS[name])
    return dict(maximum=result, hub=hub, edges=sum(t>=0 for r in edges for t in r),
                lower=verify(edges,vec,s,True),upper=verify(edges,vec,s+F(1,10**14),False))


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    print(json.dumps({name:check(name) for name in BOUNDS},indent=2))
