"""Regenerate all branch, optimum and cross-check records."""
from models import json, CUT
from tree import TASKS, proof
from winners import verify
from direct import check


def combined(parts,chosen):
    assert set(parts)==set(TASKS)
    assert set(chosen)==set(CUT) and chosen[5]["bans"]==chosen[6]["bans"]
    assert all(chosen[5][k]==chosen[6][k] for k in ("height_floor_18","vertices","edges"))
    assert all(chosen[5][k]["tested"]==chosen[6][k]["tested"] for k in ("lower","upper"))
    checks = {str(k):check(k,chosen[k]) for k in CUT}
    return dict(exhaustions={k:parts[k] for k in TASKS},
                optimizers={str(k):chosen[k] for k in CUT},direct=checks)


if __name__=="__main__":
    print(json.dumps(combined({k:proof(k) for k in TASKS},
                              {k:verify(k) for k in CUT}),indent=2))
