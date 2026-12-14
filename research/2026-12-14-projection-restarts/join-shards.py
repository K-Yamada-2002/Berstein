"""Join exact range reports; refuse partial results."""
from fractions import Fraction as Q
import json
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
def check(path):
    rows=[json.loads(line) for line in path.read_text().splitlines() if line]
    assert rows
    edge=Q("4.1")
    bands=0
    n=0
    for row in rows:
        assert row["status"]=="accepted",row
        assert row["B"]==2*10**11
        assert 0<row["proof"]["closure"]["rows"] and row["proof"]["closure"]["failures"]==0
        r=row["projection"]
        assert edge==Q(r["start"])<Q(r["stop"])
        edge=Q(r["stop"]);n+=1
        assert r["final"] >= (edge-3)*2**48
        assert r["bands"]>0 and sum(r["uses"].values())==r["bands"]
        bands+=r["bands"]
    assert edge==Q("4.343892032320643313")
    data=json.loads((ROOT/"data"/"intervals.json").read_text())
    assert [Q(v) for v in data["target"]]==[Q("4.1"),Q("4.52")]
    chain=[]
    while edge<Q("4.52"):
        nxt=max((r for r in data["intervals"] if r["status"] in ("verified","upstream-reported") and Q(r["lower"])<=edge<Q(r["upper"])),key=lambda r: Q(r["upper"]))
        assert (ROOT/nxt["proof_path"]).is_file()
        edge=Q(nxt["upper"]);chain.append(nxt["id"])
    return dict(shards=n,bands=bands,strict_width_bound="1/100000000000",exact_join=chain)
if __name__=="__main__":
    assert __debug__
    print(json.dumps(check(Path(sys.argv[1])),indent=2))
