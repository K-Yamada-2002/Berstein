"""A complete list of individual bans forcing a strict ceiling in the four tests."""
from models import ADJ, Graph, MASKS, P, Q, R, eight

LOW = ((14,"131"),(5,"2132212"))
BASE = ((7,"3311312133113121"),(30,"3121311332211123"),
        (4,"3311312131131112"),(0,"31213113322111311"))
PLUS = ((10,"3123113121311"),)


def visits(i,w):
    s = []
    for d in w:
        s.append(i)
        i = ADJ[i][int(d)-1]
        assert i>=0
    return s,i


def path(i,w,k,b,words):
    assert w.startswith(words)
    m = (16+len(w)-1)//len(w)+1
    z = w*m
    a,j = visits(i,w)
    assert i==j
    run = 0
    for n,v in enumerate(a*m):
        assert not any(u==v and z.startswith(t,n) for u,t in b)
        run = run+1 if (1<<int(z[n]))&MASKS.get(v,0) else 0
        assert not k or run<k
    # The left window contains at least one full period before wraparound.
    return {(u,z[q:q+l]) for q,v in enumerate(a)
            for u,r in ((None,6),(v,3)) for l in range(1,r+1)}


def bans(case):
    name,k,b,q,t,words = case
    if words==R:
        witnesses = LOW
        largest = {"13"}
        triggered = set()
    else:
        witnesses = BASE+(PLUS if words==Q else ())
        largest = {"131","3113","31213"}|({"33"} if words==P else set())
        triggered = {(6,"13"),(6,"1"),(7,"3")}
    common = set.intersection(*(path(i,w,k,b,words) for i,w in witnesses))
    literals = {w[i:j] for w in largest for i in range(len(w))
                for j in range(i+1,len(w)+1)}
    assert common=={(None,w) for w in literals}|triggered
    assert all(len(w)<(6 if i is None else 3) for i,w in common)
    # Literal bans, including their nonempty factors, hit every high word.
    assert all(x in w for x in literals for w in words)
    # Triggered bans need not be at the beginning of a high word.
    for v in triggered:
        G = Graph(k,b+(v,))
        assert all(not G.states(G.live,w) for w in words)
    return dict(witnesses=witnesses,literal_maximal=sorted(largest),
                literal_count=len(literals),triggered=sorted(triggered))


def equivalent():
    G = Graph(0)
    a = {~6}
    for d in "213":
        assert {c for x in a for c,j in G.g[x]}=={d}
        a = G.states(a,d)
    assert {i for i in G.states(G.live,"312") if G.states({i},"13")}=={6}


def ceilings(case):
    _,k,b,q,t,words = case
    equivalent()
    out = {}
    for w in ("3113","31213"):
        G = Graph(k,b,(w,))
        (l,h),arms = G.ceiling()
        assert h<q
        out[w] = (eight.interval(l,h),arms)
    return out
