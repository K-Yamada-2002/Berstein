"""Compatibility of pasts across a run of twos, including a failed shorter run."""
from pathlib import Path
import json
import sys

if not __debug__:
    raise SystemExit("enable assertions")
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-30-overhang"))
from models import words


def check(name):
    bans=words(name)
    assert set(bans)=={w[::-1] for w in bans}
    m=max(map(len,bans))
    pad="2"*m

    def ok(s):
        return all(w not in s for w in bans)

    def crossings(p):
        return [(w[:i][::-1],w[i+p:]) for w in bans
                for i in range(1,len(w)-p) if w[i:i+p]=="2"*p]

    def survivors(p):
        return [(x,y) for x,y in crossings(p) if ok(pad+x) and ok(pad+y)]

    assert ok(pad)
    assert not survivors(2)
    # Exhibit an actual bad join. Both arms continue by twos.
    examples=[(x,y) for x,y in survivors(1)
              if ok(pad+x+pad) and ok(pad+y+pad)]
    assert examples
    x,y=min(examples,key=lambda t:(sum(map(len,t)),t))
    assert not ok(x[::-1]+"2"+y)

    # F_d F_2^2 K is in K for d in {1,3}.
    for d in "13":
        s=pad+d+"22"
        assert ok(s) and ok(s+pad)
        assert all(not ok(pad+w[i:]) for w in bans for i in range(1,len(w))
                   if s.endswith(w[:i]))
    return dict(model=name,bans=len(bans),length=m,
                across_22=len(crossings(2)),survive_22=0,
                survive_2=len(survivors(1)),bad_join=[x,"2",y])


if __name__=="__main__":
    print(json.dumps([check(s) for s in ("cp35","nine")],indent=2))
