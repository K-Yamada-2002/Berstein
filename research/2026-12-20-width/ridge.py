"""Zero-error applications to the 17 bans and the physical example of Dec 17."""
from fractions import Fraction as F
import json
from pathlib import Path

from chart import Language, UNIT, digits, cf_outer

RESEARCH = Path(__file__).resolve().parent.parent
OLD = RESEARCH/"2026-12-17-inner-slices"
L, U = "4.343461952988399153", "4.343891464532065090"


def tangent(bind, example):
    c = bind.chart
    i = c.index[c.key((1,1,1))]
    g0,g1 = F("0.6180339887498948"),F("0.6180339887498949")
    assert g0*g0+g0 < 1 < g1*g1+g1
    r,s = c.shapes[i]
    assert r <= g0*UNIT < g1*UNIT <= s
    a,b = F("1.145865534"),F("1.145865536")
    q0,q1 = map(F, example["box"]["golden"]["q"])
    assert a <= q0 <= q1 <= b
    z,k,bands = bind.cell(i,0,i,0,1/b,1/a)
    assert (9,76) in bands and c.grid == 80
    # Enclose H(m) and H(M) at the two tail extrema.
    _,m,M,_ = c.ends[i]
    x,y = F(m, UNIT),F(M, UNIT)
    assert x < g0 < g1 < y
    left = (x-g0)*(1+g0*g0)/(1+g1*x)
    right = (y-g1)*(1+g0*g0)/(1+g1*y)
    M1 = F(c.ends[i][3], UNIT)
    maximum = (M1-g0)*(1+g1*g1)/(1+g0*M1)
    assert (1+a)*(71*left+9*maximum) < -80*F("0.74")
    m0 = F(c.ends[i][0], UNIT)
    minimum = (m0-g1)*(1+g1*g1)/(1+g0*m0)
    assert (1+a)*(4*minimum+76*right) > 80*F("0.27")
    return dict(q=[str(a), str(b)], cell=z, bin=k, run=[9,76], interval=["-0.74","0.27"])


def verify(bind):
    c = bind.chart
    G = json.loads((RESEARCH/"2026-12-15-wide-step"/"ridge.json").read_text())["bans"]
    assert all(any(f in w for f in c.bans) for w in G)
    lg = Language([1,2,3], [digits(w) for w in G])
    example = json.loads((OLD/"inner.json").read_text())
    repair = json.loads((OLD/"repair.json").read_text())
    p,q = example["pair"]
    assert lg.scan(digits(p)) == lg.scan(digits(q)) == digits("111")
    assert c.lg.scan(digits(p)) == c.lg.scan(digits(q)) == digits("111")
    # Targets measured in the old 17-ban hull. Round outwards.
    def at(i, side):
        lo, hi = (3+sum(lg.endpoint_outer(digits(w), low)[side] for w in (p,q))
                  for low in (True, False))
        return ((64-i)*lo+i*hi)/64
    atom = bind.chain([(p+"23",q)],at(36,0),at(37,1))
    a,b = repair["donor"]
    endpoints = example["literal"]["gap_heights"]
    hole = bind.chain([(a+"12",b)],F(endpoints[0][0]),F(endpoints[1][1]))
    # Check both physical tails and a small explicit centered interval.
    u,v = p+"2312"+"1"*6,q+"3"+"1"*8
    tails = [cf_outer(digits(w+"1"*80)) for w in (u,v)]
    target = [3+sum(x[i] for x in tails) for i in (0,1)]
    assert at(36,1)<target[0]<target[1]<at(37,0)
    point = bind.chain([(u,v)],target[0]-F(2,10**18),target[1]+F(7,10**18))

    # The first four rows are alternatives for X. The remaining five are common.
    schedule = [
        ("1112",L,"4.3434722",["/"]),
        ("1113",L,"4.3434722",["2/"]),
        ("1322",L,"4.3434722",["/"]),
        ("1323",L,"4.3434722",["3/"]),
        ("1111","4.3434722","4.343705",["13/13","1/1","/"]),
        ("1122","4.343705","4.34376",["1/"]),
        ("1121","4.34376","4.343815",["/"]),
        ("1122","4.343815","4.3438335",["21/"]),
        ("1121","4.3438335",U,["2/","3/"]),
    ]
    results = []
    for idx,(label,start,stop,extensions) in enumerate(schedule):
        assert start == (L if idx<4 else schedule[idx-1][2])
        pairs = [("12211"+label[:2]+w, "11132"+label[2:]+v)
                 for w,v in (item.split("/") for item in extensions)]
        covered = bind.chain(pairs,F(start),F(stop))
        results.append(dict(label=label, start=start, stop=stop, bands=covered))
    for chain in [atom,hole,point]:
        for record in chain:
            assert record["pair"][0].startswith("12211")
            assert record["pair"][1].startswith("11132")
    return dict(schedules=results, atom36=atom, gap50=hole, golden=point,
                tangent=tangent(bind, example))
