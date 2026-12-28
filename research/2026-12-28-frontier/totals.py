"""Check the exact ordering of the closed bands and forbidden windows."""
from fractions import Fraction as F
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent

if not __debug__:
    raise SystemExit("enable assertions")


def T(z):
    return F("4.366461816")+F(z)/10**12


def decimal(x):
    q,r = divmod(x*10**30,1)
    assert r == 0 and q >= 0
    return f"{q//10**30}.{q%10**30:030d}".rstrip("0").rstrip(".")


def totals():
    cert = json.loads((HERE/"verification.json").read_text())
    bans = json.loads((HERE/"exclusions.json").read_text())
    prohibited = {p['start']:(F(p['cap']),T(p['end'])) for p in bans}
    assert len(prohibited) == len(bans) == 13
    for p in bans:
        assert F(p['lower']) > F(p['cap'])
    c0 = F("4.31157660")
    # The lower end of the parameter range is E, not this auxiliary number.
    for d,s in [(c0,1),(F("4.311576608"),-1)]:
        x = 28856821306276-6692860130892*d
        assert x > 0 and (x*x-10*13322981**2)*s > 0

    def join(names, cap, start=None):
        rows = [cert[key] for key in names.split()]
        left = T(rows[0]["start"]) if start is None else start
        right = left
        for r in rows:
            assert F(r["cap"]) <= cap
            assert T(r["start"]) <= right < T(r["end"])
            right = T(r["end"])
        return left, right

    first = F("4.36646181646658")
    xl = join("first",c0,first)[1]
    cap, xu = prohibited["524.3072"][0],T("524.3072")
    assert xl < xu and xu-xl == F(4,10**16)
    assert cap == F("4.31185")
    previous = cap
    windows = []
    for source, top, route, inside in [
        ("524.33","4.311938062","H31194","g"),
        ("526.719095","4.312075128","H31207 H312075128","I2"),
        ("527.45","4.31208","H31208","I3"),
        ("53600","4.3121","H3121","I4"),
        ("440000","4.3125","H3125","I5"),
        ("4660000","4.314","H314","I6"),
        ("55675465.687357","4.32563046802168765",
         "H314 Hmin Hpeak","Ipre I7 Ipost"),
    ]:
        low, x = prohibited[source]
        assert previous < low < F(top)
        previous = F(top)
        a,b = join(inside,low)
        assert xl < T(source) < x < a < b
        assert join(route,F(top),xl)[1] >= a
        windows.append(dict(lower=decimal(low),upper=top,excluded=decimal(T(source)),
                            a=decimal(a),b=decimal(b),jump_min=decimal(b-a)))

    left = join("H314 Hmin",low,xl)[1]
    high, _ = prohibited["117744450274.583601348"]
    right = T("117744450274.583601348")
    assert F(top) < high and b < right < F("4.52")
    assert left < T(source) < a and a-left == F(1,10**16)
    assert F(top)-low == F("0.00000000000000463")
    assert b-a == F("0.11768877480889624134759916")
    assert right-left == F("0.117688774808896341348")
    fraction = (b-a)/(F("4.52")-xl)
    assert fraction > F("0.766")
    blocks = cert["I7"]["blocks"]
    cycles = [w for w in blocks if "heads" in w]
    bands = [w for w in blocks if "rows" in w]
    assert (len(blocks),len(cycles),len(bands)) == (22,7,15)
    assert sum(w["rows"] for w in bands) == 4866
    assert sum(z["templates"] for w in cycles for z in w["sides"]) == 167
    assert all(z["n"]==4 and z["slack_floor"] > 0 for w in cycles for z in w["sides"])
    assert join("I7",F("4.32224")) == (F("4.366521027"),F("4.484206227"))
    return dict(first=[decimal(xl),decimal(xu)], windows=windows,
                before=[decimal(left),decimal(a)],after=[decimal(b),decimal(right)],
                jump_max=decimal(right-left), permille_floor=int(1000*fraction),
                visits=sum(p["trace"]["visited"] for p in bans))


if __name__ == "__main__":
    print(json.dumps(totals(),indent=2))
