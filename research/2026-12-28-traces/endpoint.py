"""Seams for the complete Hazel entry certificate down to the exact endpoint."""
from fractions import Fraction as F
from hashlib import sha256
import inspect
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
PREV = HERE.parent / "2026-12-28-seventh"
sys.path.insert(0, str(PREV))
import seventh as s
from seventh import d


def denom(w):
    p,q=0,1
    for h in w:
        p,q=q,p+int(h)*q
    return q


def enclosure(w):
    a,b=F(5,19),F(19,24)
    for d0 in w[::-1]:
        a,b=1/(int(d0)+b),1/(int(d0)+a)
    return b


def check():
    for path,h in (
        (PREV/"seventh.py", "1a4e5a3d54d6af067791dedb13e5be9ff42d72df1c9484029e63a81b05c8f3a8"),
        (PREV/"verification.json", "ca847217823e9795b57d7cd2089e8dae176d787ac8efd618fd1d4d18e3e92dfe"),
        (HERE.parent/"2026-12-28-escape"/"guard.py",
         "8fce70827c89c12f11eec722abf187fa054eaafd603d26a93f52327154722498"),
    ):
        assert sha256(path.read_bytes()).hexdigest()==h
    prev=json.loads((PREV/"verification.json").read_text())
    assert s.bounds()[1]==prev["simplified"]
    graph=d.guard
    nodes,edges=graph.machine(graph.q.chart_data(),s.SIMPLE)
    pads=graph.padding(nodes,edges)
    assert len(nodes)==88 and len(edges)==221 and max(map(denom,pads))==22
    assert max(denom(w) for w in ("1231","111111"))*4**12 < 2**30
    assert 4*(4*2**30)**2 * 4*22**2*denom("2"*13) < 2**98
    assert F("4.311783")-s.BOUND > F(1,28000)
    answer={}
    source=inspect.getsource(graph.sharp)
    old="[(1, '11111131231', 32), (32, '13213111111', 1)]"
    assert source.count(old)==1
    for mark in (1,2,3):
        word="11112"+str(mark)+"1231"
        new=repr([(1,word,32),(32,word[::-1],1)])
        # The only change is the finite path between the two roots.
        namespace=dict(vars(graph))
        exec(source.replace(old,new),namespace)
        (_,hi),cap=namespace["sharp"](nodes,edges,s.exact)
        assert cap["ties"]==prev["simplified"]["ties"]
        assert cap["exact"]==list(map(str,s.VALUE)) and hi<s.BOUND
        h=max(3+enclosure(word[:i][::-1])+enclosure(word[i+1:])
              for i,k in enumerate(word) if k=="3")
        assert h<F("4.3")
        answer[word]=dict(fixed_upper=str(h),ties=cap["ties"],
                          candidates=cap["candidates"],exact=cap["exact"])
    return answer


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    print(json.dumps(check(),indent=2))
