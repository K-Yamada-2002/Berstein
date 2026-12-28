"""Run the projective certificate, both endpoint proofs, and negative controls."""
from fractions import Fraction
import json
import sys

from cover import HERE, Table, replay
import annuli
import cascade
import roots


def controls(t):
    # The first parent is nonempty. Neither dropping all instructions
    # nor stepping along an illegal edge is acceptable.
    for hints in ([], [("313","")], [("","")]):
        old = t.hints[0]
        t.hints[0] = hints
        try:
            t.check(0)
        except AssertionError:
            pass
        else:
            raise AssertionError("bad proposal accepted")
        finally:
            t.hints[0] = old

    # Removing the whole first target band in row 972 invalidates A.
    row = t.rows[972]
    t.rows[972] = []
    try:
        cascade.entries(t)
    except AssertionError:
        pass
    else:
        raise AssertionError("missing entry band")
    finally:
        t.rows[972] = row

    # The two sign checks here straddle the first root cap exactly.
    r = Fraction(36*1495,53**2)
    assert roots.BASE**2 < r < (roots.BASE+Fraction(1,10**18))**2


def main():
    t = Table()
    result = dict(table=replay(t),ordinary=roots.chain(t),
                  insert=annuli.inclusion(t),separate=annuli.forced(),
                  cascade=cascade.check(t))
    controls(t)
    if sys.argv[1:]==["--dump"]:
        print(json.dumps(result,indent=2,sort_keys=True))
    elif sys.argv[1:]:
        raise SystemExit("usage: replay.py [--dump]")
    else:
        assert result==json.loads((HERE/"result.json").read_text())
        print("All projective rows, ordinary entries, uniform insertions and exclusions passed.")
        print("All four negative controls rejected. Run planes.py for independent clipping.")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    main()
