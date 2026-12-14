"""Check the projection-to-inclusion handoff using exact decimal/rational arithmetic."""
from fractions import Fraction as Q
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
def check(path):
    result=json.loads(path.read_text())
    assert 0<Q(result["tolerance"])<=Q(1,10**11)
    low=Q("4.1")
    total=0
    for chart in result["results"].values():
        closure=chart["proof"]["closure"]
        assert 0<closure["rows"] and closure["failures"]==0
        for row in chart["projections"]:
            assert int(row["bands"])>0 and Q(row["start"])==low<Q(row["stop"])
            low=Q(row["stop"])
            total+=int(row["bands"])
    assert result["bands"]==total
    data=json.loads((ROOT/"data"/"intervals.json").read_text())
    assert list(map(Q,data["target"]))==[Q("4.1"),Q("4.52")]
    chain=[]
    while low<Q("4.52"):
        nxt=max((r for r in data["intervals"] if r["status"] in ("verified","upstream-reported")
                 and Q(r["lower"])<=low<Q(r["upper"])),key=lambda r:Q(r["upper"]))
        assert (ROOT/nxt["proof_path"]).is_file()
        low=Q(nxt["upper"]);chain.append(nxt["id"])
    return {"strict_width_bound":str(2*Q(result["tolerance"])),"registry_join":chain}
if __name__=="__main__":
    assert __debug__
    print(json.dumps(check(Path(sys.argv[1]) if len(sys.argv)>1 else HERE/"verification.replay.json"),indent=2))
