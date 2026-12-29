"""Minimum subfamilies for the E11 height cap. No central cover test."""
from collections import deque
from fractions import Fraction as F
from importlib.util import module_from_spec, spec_from_file_location
import json
from math import isqrt
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-28-run"))
import eleven as run

G = run.d.guard
RULES = run.SIMPLE
NINE = RULES[2:]
ALL = run.d.literal.OLD + run.LITERALS
REMOVED = (0, 1, 10, 15)
WORDS = tuple(w for k,w in enumerate(ALL) if k not in REMOVED)
STEMS = ("111111", "1231")
BASE = tuple(json.loads((HERE.parent / "2026-12-20-width/hazel.json").read_text())["bans"])
ADJ = G.q.chart_data()
SEPARATE = F("4.311389")


def minimum(word):
    def value(t):
        for d in reversed(word):
            t = F(1, int(d)+t)
        return t
    return min(value(0),value(1))


def witnesses():
    # Check the finite input directly with ordinary transitions and
    # string membership, independently of how the words were found.
    hard = {(k,i) for k,(s,_,_,_) in enumerate(RULES,1) if k >= 3 for i in s}
    assert len(hard) == 19 and len(WORDS) == 15
    by_source, by_word, lower = set(), set(), []
    for row in (HERE / "words.txt").read_text().splitlines():
        rule, origin, idx, path = row.split()
        k,i,t = map(int,(rule,origin,idx))
        assert set(path) <= set("123") and 0 < t < len(path)-1 and path[t] == "3"
        # From this point on append only 2. Detect the first repetition
        # of the ordinary state, and include enough digits to check every
        # possible start of a forbidden string up to that repetition.
        assert max(map(len,BASE+ALL)) < 24
        assert max(len(x+y+z) for _,x,y,z in RULES) < 24
        arm = path+"2"*64
        state, hits = 1,set()
        for p,d in enumerate(arm[:len(path)+40]):
            for j,(s,x,y,z) in enumerate(RULES,1):
                if state in s and arm.startswith(x+y+z,p):
                    hits.add((j,state))
            state = ADJ[state][int(d)-1]
            assert 0 <= state < 34
        if k:
            assert hits == {(k,i)} and (k,i) not in by_source
            by_source.add((k,i))
        left, right = STEMS[0]+arm, STEMS[1]+"2"*64
        assert all(w not in left and w not in right for w in BASE)
        assert all(w not in right for w in ALL)
        word, = [w for w in ALL if w in left]
        if not k:
            assert ALL[i] == word
        by_word.add(word)
        m = 3+minimum(path[:t][::-1])+minimum(path[t+1:])
        assert m > SEPARATE > run.BOUND
        lower.append(m)
    assert by_source == hard and by_word == set(WORDS) and len(lower) == 22
    return dict(examples=len(lower), conditions=len(hard), words=len(WORDS),
                common_lower=str(SEPARATE), minimum_lower=str(min(lower)))



def supremum():
    # The two common directed cycles are already available with
    # all eleven prohibitions, before removing any of them.
    nodes, edges = G.machine(ADJ,RULES)
    go = {(i,str(d)):j for i,d,j in edges}
    def read(i,w):
        for d in w:
            i = go[i,d]
        return i
    assert read(32,"3231") == 32
    past, future = ["121122131123","1323"], ["112311","1311"]
    assert read(32,past[0][::-1]+"3"+future[0]) == 0
    assert read(0,future[1]) == 0
    pair = [tuple(list(map(int,s)) for s in w) for w in (past,future)]
    assert run.exact(*pair) == run.VALUE
    assert len(G.padding(nodes,edges)) == 87
    return dict(inward=past, outward=future, exact=list(map(str,run.VALUE)))


def cap():
    rec = G.guard(NINE,run.exact)
    assert (rec["states"],rec["edges"],rec["candidates"]) == (72,180,54)
    assert rec["ties"] == [[44,49],[45,50]]
    assert rec["graph_sha256"] == "114dd5f3c7abd68de431ec3c35e6822eacde85ee5463c2bc3fe422e3a7684ace"
    assert max(map(len,rec["pads"])) <= 4
    den = 10**90
    x,y,w = run.VALUE
    hi = x+y*isqrt(10*den**2)/den+w*isqrt(165*den**2)/den
    lo = hi+(y+w)/den
    assert F(rec["lower"]) < lo < hi < F(rec["upper"]) < run.BOUND
    # Use a fresh instance of the literal checker so its default
    # four older restrictions can be supplied here as individual words.
    spec = spec_from_file_location("literal_nine", run.d.literal.__file__)
    other = module_from_spec(spec)
    spec.loader.exec_module(other)
    other.OLD = ()
    full = other.audit(ALL, RULES)
    saved = json.loads(run.RECEIPT.read_text())
    assert full["comparison"] == saved["comparison"]
    literal = other.audit(WORDS, NINE)
    assert literal["extra"] == WORDS
    bound = literal["bound"]
    assert F(bound["fixed_upper"],bound["denominator"]) < lo
    assert hi < F(bound["arm_upper"],bound["denominator"]) < run.BOUND
    return rec,literal



def strict():
    # Test each of the two omitted restrictions separately.
    # A surviving finite path can be padded by G.padding.
    examples, equality = [], {}
    for unwanted in (0,1):
        short = RULES[:unwanted]+RULES[unwanted+1:]
        nodes,edges = G.machine(ADJ,short)
        finish = G.padding(nodes,edges)
        good = {(i,d):j for i,d,j in edges}
        full = {(i,d):j for i,d,j in G.machine(ADJ,RULES)[1]}
        route = {(i,i):(i,"") for i in (1,32)}
        q = deque(route)
        found = False
        while q:
            u,v = q.popleft()
            source,w = route[u,v]
            for d in (1,2,3):
                if (u,d) not in good:
                    continue
                a = good[u,d]
                if (v,d) not in full:
                    examples.append([unwanted+1,source,w+str(d),finish[a]])
                    found = True
                    q.clear()
                    break
                pair = a,full[v,d]
                if pair not in route:
                    route[pair] = source,w+str(d)
                    q.append(pair)
        if not found:
            equality[str(unwanted+1)] = len(route)
    assert set(equality) == {"1"}
    assert examples == [[2,1,"23211312112313","22"]]
    return dict(equal=equality, strict=examples)


def check():
    guard,literal = cap()
    assert (literal["states"],literal["edges"]) == (133,323)
    assert literal["comparison"] == dict(paired_states=135,transitions=329)
    assert ALL[10].endswith(ALL[11]) and ALL[15].endswith(ALL[16])
    return dict(witnesses=witnesses(), strict=strict(), limit=supremum(),
                guard=guard, literal=literal)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable Python assertions")
    print(json.dumps(check(),indent=2))
