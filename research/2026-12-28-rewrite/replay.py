"""Replay both upper-bound tables and the complete minimax argument."""
from fractions import Fraction as F
from itertools import product
import json
import sys

from entry import Return, intervals
from return_map import HERE, replay, words
import lower
import optimum
from thirds import Table, hull
import upper


def example(t):
    # There is no solution if both original last symbols are retained.
    x,y,z = "11111","11122",F("4.2495")
    assert any(l<z<h and (r,a,b)==(120,2,111) for l,h,r,a,b in intervals(t,x,y))
    for u,v in product(words(2),repeat=2):
        l,h = hull(x+u)
        p,q = hull(y+v)
        assert z<3+l+p or z>3+h+q


def reject(t):
    # Initial row 0 has a positive-volume cell. It cannot return with
    # an empty list or via a forbidden segment on either arm.
    saved = t.hints[0]
    for hints in ([],[("1313","2")],[("1","21312")]):
        t.hints[0] = hints
        try:
            t.check(0)
        except AssertionError as exc:
            assert exc.args and exc.args[0][0]==0
        else:
            raise AssertionError("empty or illegal proposal passed")
        finally:
            t.hints[0] = saved
    # A representation minimizing the cost has no competitor higher
    # than the exact optimum. The forced witness survives at equality.
    items,_ = lower.search(optimum.T,optimum.T,optimum.C,28)
    assert items


def main():
    mode = sys.argv[1:]
    if mode not in ([],["--dump"],["--minimum"],["--entries"]):
        raise SystemExit("usage: replay.py [--minimum | --entries | --dump]")
    if mode in ([],["--minimum"]):
        ordinary = HERE.parent/"2026-12-28-projective"/"result.json"
        assert replay(Table())==json.loads(ordinary.read_text())["table"]
        print("Fixed-prefix table passed.")
    data = dict(upper=upper.positive(),lower=lower.negative(),optimum=optimum.check())
    if mode==["--minimum"]:
        saved = json.loads((HERE/"entries.json").read_text())
        assert data=={k:saved[k] for k in data}
        print("Full minimax result passed, using only the fixed-prefix table.")
        return

    t = Return()
    if not mode:
        assert replay(t)==json.loads((HERE/"cover.json").read_text())
        print("Revisable table passed.")
    data["revisable"] = upper.path(t,"roots.txt",F("4.1"),F("4.50985"),True)
    example(t)
    reject(t)
    if sys.argv[1:]==["--dump"]:
        print(json.dumps(data,sort_keys=True,indent=2))
    else:
        assert data==json.loads((HERE/"entries.json").read_text())
        print("Direct entries, four centers, uniqueness, exclusions, optimality and controls passed.")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    main()
