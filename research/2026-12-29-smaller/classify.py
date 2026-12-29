"""Rule out all further single-word extensions, including arbitrarily long ones."""
from fractions import Fraction as F
from hashlib import sha256
from math import prod
import json

from families import FAMILIES, REF
from limits import G, language, paths, arms, bracket, equivalent, prepare, inputs


def options(word,limit):
    return {limit[a:b] for a in range(len(limit)) for b in range(a+1,len(limit)+1)
            if word in limit[a:b]}


def frontier(word,last):
    permitted = set().union(*(options(word,x) for x in last))
    if not permitted:
        assert last=={""}
        return set(),set()
    assert word in permitted and "" not in last
    for u in permitted:
        assert any(u in v for v in last)
    excluded = {c+u for c in "123" for u in permitted}|{u+c for c in "123" for u in permitted}
    return permitted,excluded-permitted


def witness(key,bans):
    g = language(bans)
    arcs = paths(g)
    prepare(g,arcs)
    h = bracket(REF[key])[1]
    # At the first strict witness, no other site needs to be checked.
    for pair in arms(g,arcs):
        u,v = bracket(pair)
        if u>h:
            return pair,u-h
    raise AssertionError((key,bans))


def outside(key,base,orig,variants):
    assert all(len(v)==len(orig) for v in variants)
    assert all(not z or u in z for v in variants for u,z in zip(orig,v))
    multi = [i for i,u in enumerate(orig) if len({v[i] for v in variants})>1]
    assert len(multi)<=1
    report = []
    for i,w in enumerate(orig):
        endings = {v[i] for v in variants}
        ok,bad = frontier(w,endings)
        if not ok:
            report.append(dict(original=w,removable=True))
            continue
        # All other slots use the original restriction, even removable ones.
        rest = base+orig[:i]+orig[i+1:]
        pair,gap = witness(key,rest)
        exclusions = [("",pair)]
        for u in sorted(bad):
            pair,width = witness(key,rest+(u,))
            exclusions.append((u,pair))
            gap = min(gap,width)
        text = json.dumps(exclusions,separators=(",",":"))
        assert gap>F(1,10**52)
        report.append(dict(original=w,options=len(ok),longest=sorted(endings),
                           checks=len(exclusions),gap=G.q.decimal_bound(gap,52),
                           witnesses=sha256(text.encode()).hexdigest()))
    return dict(restrictions=sum("options" in r for r in report),
                choices_without_optional=prod(r.get("options",1) for r in report),
                checks=sum(r.get("checks",0) for r in report),slots=report)


def difference(langs):
    result = {}
    for name,bans in langs.items():
        g = language(bans)
        answer = {}
        for other,words in langs.items():
            def possible(x):
                q = set(g)
                for d in x:
                    q = {g[s][d] for s in q if d in g[s]}
                return bool(q)
            hit = [v for v in words if possible(v)]
            if hit:
                answer[other] = min(hit,key=lambda s:(len(s),s))
        assert name not in answer
        result[name] = answer
    return result


def check():
    inputs()
    langs,results = {},{}
    for key,(base,orig,variants) in FAMILIES.items():
        results[key] = outside(key,base,orig,list(variants.values()))
        for name,ws in {key:orig,**variants}.items():
            langs[name] = base+tuple(filter(bool,ws))
    diff = difference(langs)
    for k,(_,_,variants) in FAMILIES.items():
        for name in variants:
            assert name not in diff[k] and k in diff[name]
    assert "A1" in diff["A2"] and "A2" in diff["A1"]
    assert "B1" in diff["P31"] and "P31" in diff["B1"]
    assert "P3" not in diff["B"] and "B" in diff["P3"]
    for name in ("B1","P31"):
        assert "C" not in diff[name] and name in diff["C"]
        assert "C1" not in diff[name] and name in diff["C1"]
    assert "P21" not in diff["C1"] and "C1" in diff["P21"]
    return dict(analysis=results,difference=diff)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(check(),indent=2))
