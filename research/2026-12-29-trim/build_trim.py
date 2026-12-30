"""Reuse the restart checker with the full 11-rule background and edited cuts."""
from hashlib import sha256
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / ("2026-12-29-"+name)) for name in ("window","slabs")]

import build_window as w
import combine
import restart
from build_restart import sub


class Full:
    old = restart.old

    @staticmethod
    def expansions():
        return [[(i,"") for i in states] for states,_,_,_ in Full.old.SIMPLE]

    @staticmethod
    def graph():
        g = w.postwindow.G
        return g.machine(g.q.chart_data(), Full.old.SIMPLE)


def rounds(counts):
    n, cells, length = counts
    code = sub(w.rounds(), "no==3892&&cells.size()==1533&&result.size()==18028",
               f"no=={n}&&cells.size()=={cells}&&result.size()=={length}")
    code = sub(code, "bool try_move(", """Int redone=0,retried_ok=0;
bool try_move(""")
    code = sub(code, "    successes+=ok;",
               (combine.HERE/"retry.hpp").read_text().replace("&&retry_boxes","&&params.back==21")
               + "    successes+=ok;")
    code = sub(code, '    stats();', r'''    stats();
    cout<<",\"retries\":"<<redone<<",\"retry_covers\":"<<retried_ok;''')
    # After a hard pass has certified some tests, one more pass may
    # use the new responses even with exactly the same search bounds.
    p = next(row for row in code.splitlines() if row.startswith("    {32,14,1,1780000,"))
    code = sub(code, p, p+"\n"+p)
    code = sub(code, "array<int,7>{0,0,0,5500,13000,16000,16000}",
               "array<int,8>{0,0,0,5500,13000,16000,16000,16000}")
    return code


def sizes(path):
    rows = [tuple(map(int,row.split())) for row in path.read_bytes().splitlines()]
    assert all(len(row)==5 for row in rows) and len(set(rows))==len(rows)>0
    return len(rows),len({r[:2] for r in rows}),sum(7 if r[-1] in (5,8) else 1 for r in rows)


def write(root, pending, cross=False):
    code = sub(w.base.source(cross), "&&extra==5769", "&&extra==5772")
    geometry = w.read("geometry","5be70e44da52c0de7e17577948de2f5084b565cec950bd8f1af01342b1b49861")
    geometry = sub(geometry,"G.size()==110&&edges==274&&live==100",
                   "G.size()==87&&edges==217&&live==77")
    layers = w.read("layers","6e7f744ed5bb325f0f67f65e69a87ea984f72f990fa31fc46c8c2b708e4c1fc4")
    headers = ("layers",layers),("geometry",geometry),("cover",combine.combine(w.focus())),(
        "restart",rounds(sizes(pending)))
    for n,header in headers:
        code = sub(code,f'#include "{n}.hpp"',header)
    code = sub(code,'#include "specialization.inc"',w.base.specialization(Full))
    if cross:
        code = w.base.check_reuse(code)
    out = root/"trim.cpp"
    out.write_text(code)
    return out


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    path = write(Path(sys.argv[1]),Path(sys.argv[2]),"--cross" in sys.argv[3:])
    print(sha256(path.read_bytes()).hexdigest())
