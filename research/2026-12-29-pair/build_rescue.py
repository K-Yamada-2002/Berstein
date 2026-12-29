"""Generate the history and restart variant for the two active cores."""
from hashlib import sha256
from pathlib import Path
import sys

from build_pair import HERE, RULES, sub, substitute
sys.path.insert(0,str(HERE.parent / "2026-12-29-trim"))
import build_trim as d

w = d.w


class Pair:
    class old:
        SIMPLE = RULES

    @staticmethod
    def expansions():
        return [[(i,"") for i in states] for states,_,_,_ in RULES]

    @staticmethod
    def graph():
        g = w.postwindow.G
        return g.machine(g.q.chart_data(), RULES)


def sizes(path):
    rows = [tuple(map(int,row.split())) for row in path.read_bytes().splitlines()]
    assert all(len(row)==5 for row in rows) and len(set(rows))==len(rows)>0
    assert {r[-1] for r in rows} <= set(range(-2,3))
    return len(rows),len({r[:2] for r in rows}),sum(7 if r[-1]==0 else 1 for r in rows)


def source(counts,cross):
    code = sub(substitute(w.base.source(cross)), "count==2512758&&extra==5769",
               "count==1829241&&extra==5772")
    geometry = w.read("geometry","5be70e44da52c0de7e17577948de2f5084b565cec950bd8f1af01342b1b49861")
    geometry = sub(geometry,"G.size()==110&&edges==274&&live==100",
                   "G.size()==50&&edges==126&&live==47")
    layers = w.read("layers","6e7f744ed5bb325f0f67f65e69a87ea984f72f990fa31fc46c8c2b708e4c1fc4")
    rounds = sub(d.rounds(counts),"if(j==guarded_rule||j==8)","if(j==guarded_rule)")
    headers = ("layers",layers),("geometry",geometry),("cover",d.combine.combine(w.focus())),(
        "restart",rounds)
    for n,header in headers:
        code = sub(code,f'#include "{n}.hpp"',header)
    code = sub(code,'#include "specialization.inc"',w.base.specialization(Pair))
    if cross:
        code = w.base.check_reuse(code)
        code = sub(code,"check(0<=k&&k<7&&(f.rule==5||f.rule==8)",
                   "check(0<=k&&k<7&&f.rule==guarded_rule")
    return code


def write(root, pending, cross=False):
    out = root/"rescue.cpp"
    out.write_text(source(sizes(pending),cross))
    return out


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    path = write(Path(sys.argv[1]),Path(sys.argv[2]),"--cross" in sys.argv[3:])
    print(sha256(path.read_bytes()).hexdigest())
