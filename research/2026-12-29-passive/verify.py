"""Exact replay for four stationary gaps. No extrapolation to the full spectrum."""
from models import CASES, Graph, HERE, F, WINDOW, json, stationary
from one import bans, ceilings
from right import data
import sys


def matrix(x):
    a,b,c,d = 1,0,0,1
    for s in x:
        a,b,c,d = b,a+int(s)*b,d,c+int(s)*d
    assert abs(a*d-b*c)==1
    return sorted((F(b,d),F(a+b,c+d)))


def cross(arms,enclosure):
    x,y = ((r+p*161)[:160] for r,p in arms)
    l,h = [3+a+b for a,b in zip(matrix(x),matrix(y))]
    u,v = map(F,enclosure)
    assert u<l<h<v and v-u==F(1,10**48)


def verify(case):
    name,k,b,q,_,words = case
    base = Graph(k,b)
    first = stationary(base,q,words)
    first.update(graph=[len(base.live),len(base.edges),len(base.core())])
    result = data(case)
    cross(first["lower"],first["below"])
    cross(first["upper"],first["above"])
    cross(result["left"],result["below"])
    cross(result["right"],result["above"])
    assert F(result["below"][1])<F(first["below"][0])
    assert F(first["above"][1])<F(result["above"][0])
    result.update(single=first,one_ban=bans(case))
    if q==WINDOW:
        result["ceilings"] = ceilings(case)
        for enclosure,arms in result["ceilings"].values():
            cross(arms,enclosure)
    return result


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    results = [verify(c) for c in CASES]
    assert results[-1]["below"]==results[-2]["below"]
    assert F(results[-1]["above"][0])>F(results[-2]["above"][1])
    report = json.dumps(results,indent=2,sort_keys=True)+"\n"
    if sys.argv[1:]==["--print"]:
        print(report,end="")
    else:
        assert len(sys.argv)==1 and report==(HERE/"checked.json").read_text()
        for r in results:
            print(r["name"],r["below"][0],r["above"][1])
