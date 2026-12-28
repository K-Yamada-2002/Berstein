"""Check both copies of every seam, including the two initial stems."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
MESH = ROOT / "2026-12-28-forms"
WIDTH = ROOT / "2026-12-20-width"
sys.path.insert(0, str(MESH))
from forms import BANS, Chart, U, image, matrix, menu, shape_image, state, v

BANS["mid"] = BANS["tri"]
BANS["local"] = ("131", "2313", "3132", "12132", "23121")
LOCAL = [
    "11/11",
    "1111/113112",
    "111121/11311113",
    "1111213211/113112",
    "1122/1122113113",
    "11221/11221131121"
]
PINS = {
    MESH/"forms.py": "0cc36e7ea256f15dc9efd5e22ff484e9d35e7843b94caa529945618fcc60b8ec",
    MESH/"verification.json": "60ca703ce771be8b5fe449a05e9526e9d8353712acea6c1bea9233d63742c497",
    MESH/"tri.json": "74569849e6fa2db87723ee6a063446a9bca1ee5b056282da453c958697a99f34",
    MESH/"extra.json": "d3fbe4e3234a7d6c847fabdf1d4fb9459490c07320a7a61436898774932560be",
    WIDTH/"hazel-span.txt": "5404a6944202e9cde39a287b6f410bff83246b3df33a4ea75d4f0657a993a42b",
    WIDTH/"hazel.json": "83e1093a6902d0c4229b42222defb4000640937c125b55bf9d5180a193752c63",
    WIDTH/"hazel-span.json": "b27fd5bcf005b19b3d67936bfff23df942e8652142f2503fb8da5d40207fa780",
}
EPS = F(1, 2*10**13+1)
CUTS = {"fine": ("4.1","4.199"), "local": ("4.1729","4.1751"),
        "mid": ("4.199","4.217"), "tri": ("4.217","4.227"),
        "one": ("4.227","4.311783"), "high": ("4.312","4.52")}
MIN_SLACK = F(1,28000)
R = 13


def denom(w):
    return matrix(w)[3]


def complement(w):
    assert len(w) >= 2
    if w[0] == "1":
        return str(int(w[1])+1)+w[2:]
    return "1"+str(int(w[0])-1)+w[1:]


def paths(g):
    """Select short connectors traversable in both directions."""
    incoming = [[] for _ in g.edges]
    for i,row in enumerate(g.edges):
        assert any(j >= 0 for j in row)
        for h,j in enumerate(row):
            if j >= 0:
                incoming[j].append((h,i))
    n = range(g.n)
    # A long periodic tail of twos is also available after any cut.
    pads = {i:"" for i in n if g.edges[i][1] == i}
    for _ in range(4):
        prev = pads.copy()
        for i in n:
            for h,j in enumerate(g.edges[i],1):
                if j in prev:
                    pads.setdefault(i,str(h)+prev[j])
    assert set(pads) == set(n)
    pairs = {(i,j) for i in n for j in n}
    safe = pairs
    while True:
        keep = {(i,j) for i,j in safe if all((g.edges[i][h],k) in safe
                                               for h,k in incoming[j])}
        if keep == safe:
            break
        safe = keep

    def follow(i,w):
        for d in w:
            i = g.edges[i][int(d)-1]
            if i < 0:
                break
        return i

    words = ["".join(v0) for h in range(6) for v0 in product("123",repeat=h)]
    words.sort(key=lambda w:(denom(w),len(w),w))
    hooks = {}
    for i,j in sorted(pairs):
        hooks[i,j] = next(w for w in words
                          if (follow(i,w),j) in safe and (follow(j,w[::-1]),i) in safe)
    return dict(pairs=len(hooks), invariant=len(safe), pad=max(map(len,pads.values())),
                max_cost=max(map(denom,hooks.values())),
                words=dict(sorted(Counter(hooks.values()).items())))


def trace_matrix(w,x,h):
    """Check the algebra again on short rational continuations."""
    for u,v0 in (("",""),("213","112"),("3","2223")):
        W, X = w+u, x+v0
        y = complement(X)
        assert complement(x)+v0 == y
        assert denom(X) == denom(y)
        for link in ("","1","31"):
            p = W+link+y[::-1]
            a,b,c,d = matrix(p)
            assert d <= 4*denom(W)*denom(link)*denom(X)
            assert abs(a*d-b*c) == 1
            assert matrix(p[::-1]) == (a,c,b,d)
            assert matrix(p+str(h)) == (b,a+h*b,d,c+h*d)
            for s,t in ((0,1),(2,3),(7,4)):
                u0 = F(s,t)
                v1 = u0-F(b-c,d)
                L = F(a+b*(h+u0),c+d*(h+u0))
                J = F(a+c*(h+v1),b+d*(h+v1))
                assert L-J == F(b-c,d)


def peak(g,I,B,i,j,skip=-1):
    """Height minus 3 at all 3s. B is read from the j side to the i side."""
    reach = {}
    def add(k,r):
        p,z = reach.get(k,r)
        reach[k] = min(p,r[0]),max(z,r[1])
    add(i,image(B[::-1],I[j]))
    add(j,image(B,I[i]))
    for _ in range(125):
        prev = reach.copy()
        for a,r in prev.items():
            for d,k in enumerate(g.edges[a],1):
                if k >= 0:
                    add(k,shape_image(r,d))
        if prev == reach:
            break
    assert prev == reach
    bounds = [h+I[k][1] for a,(_,h) in reach.items() for k in [g.edges[a][2]] if k >= 0]
    for pos,d in enumerate(B):
        if d == "3" and pos != skip:
            bounds.append(image(B[:pos][::-1],I[j])[1]+image(B[pos+1:],I[i])[1])
    return max(bounds)


def hazel():
    base = json.loads((WIDTH/"hazel.json").read_text())
    BANS["high"] = tuple(base["bans"])
    pairs = {tuple(a) for a in base["roots"]}
    pairs.update(tuple(s.split("/")) for s in (WIDTH/"hazel-span.txt").read_text().splitlines())
    assert len(pairs) == 795
    return sorted(pairs),base


def simulation(g,pairs,cfg):
    """Full digit paths of the underlying width table map into the small graph."""
    full = Chart(tuple(cfg["bans"]),cfg["width"],cfg["grid"],cfg["scale"],
                 split=tuple(cfg["split"]),memory=2,group=cfg["group"])
    assert full.n == 42
    queue = []
    for pair in pairs:
        for w in pair:
            key = full.key(tuple(map(int,w)))
            queue.append((full.index[key],state(g,w)))
    seen = set()
    edges = 0
    while queue:
        h,i = queue.pop()
        if (h,i) in seen:
            continue
        seen.add((h,i))
        for j,k in zip(full.edges[h],g.edges[i]):
            if j >= 0:
                assert k >= 0
                edges += 1
                queue.append((j,k))
    return dict(pairs=len(seen),transitions=edges)


def cover(key):
    if key == "high":
        pairs,cfg = hazel()
    elif key=="local":
        pairs = [tuple(p.split("/")) for p in LOCAL]
    elif key=="mid":
        pairs = [("11","11")]
    else:
        pairs = [tuple(p.split("/")) for p in menu(key)]
    g = Chart(BANS["five" if key == "fine" else key],48,160,"2.5",2)
    v.audit.extrema(g)
    I = [(a,d) for a,_,_,d in g.ends]
    report = dict(states=g.n, entries=len(pairs), links=paths(g))
    if key == "high":
        report["comparison"] = simulation(g,pairs,cfg)
    assert report["links"]["max_cost"] <= (5 if key == "high" else 4)
    H = 2**(44 if key=="high" else 45)
    assert 4*report["links"]["max_cost"]*(4*H)**2 <= 2**98
    lo,hi = [F(y)-3 for y in CUTS[key]]
    eps = 0 if key == "high" else EPS
    left,right = [F(y)-3 for y in CUTS["local"]]
    counts = Counter()
    rows = []
    slack = []

    def branch(w,x,i,j,n=0):
        a,b = image(w,I[i])
        u,v0 = image(x,I[j])
        lower = max(lo-eps,F(a+u,U))
        upper = min(hi+eps,F(b+v0,U))
        if key=="fine" and lower>upper:
            counts["outside"] += 1
            return
        if key=="fine" and left+eps<=lower<=upper<=right-eps:
            counts["local"] += 1
            return
        # For earlier low meshes the original center has already
        # passed forms.guard for these actual targets. For the two
        # new meshes and Hazel check a direct bound on every rival.
        if key in ("local","mid","high"):
            base = peak(g,I,x[::-1]+"3"+w,i,j,len(x))
            assert F(base,U)+MIN_SLACK < lower, (key,w,x)
            slack.append(lower-F(base,U))
        for sign in (1,-1):
            W,X,m,p = (w,x,i,j) if sign==1 else (x,w,j,i)
            tail = complement(X)
            if "4" in tail:
                continue
            safe = []
            gaps = []
            for h in (1,2,3):
                B = tail[::-1]+str(h)+W
                margin = lower-F(peak(g,I,B,m,p),U)
                if margin > MIN_SLACK:
                    safe.append(h)
                    gaps.append(margin)
            if len(safe)>=2:
                assert max(denom(w),denom(x))*4**(R-1) < H
                if key!="high":
                    trace_matrix(W,X,safe[0])
                assert denom(tail)==denom(X)
                rows.append((W,X,m,p,safe))
                slack.extend(gaps)
                counts["choices"+str(len(safe))] += 1
                return
        assert key=="fine" and n<4, (key,w,x,i,j,n)
        counts["subdivisions"] += 1
        if b-a>=v0-u:
            for d,k in enumerate(g.edges[i],1):
                if k>=0:
                    branch(w+str(d),x,k,j,n+1)
        else:
            for d,k in enumerate(g.edges[j],1):
                if k>=0:
                    branch(w,x+str(d),i,k,n+1)
    for w,x in pairs:
        branch(w,x,state(g,w),state(g,x))
    assert rows
    return dict(**report, proof=dict(sorted(counts.items())),
                max_stem=max(denom(w) for p in rows for w in p[:2]),
                min_checked_slack=str(min(slack)),
                decisions_sha256=sha256(json.dumps(rows).encode()).hexdigest())


def result():
    for file,digest in PINS.items():
        assert sha256(file.read_bytes()).hexdigest()==digest
    err = F(2,denom("1"*R)**2)
    assert err+F(1,50000)+F(2,2**60) < MIN_SLACK
    assert EPS+F(2,2**90) < F(1,2*10**13)
    assert F(2,2**60) < F(1,2*10**13)
    assert (5*2**98)**2 < 2**201
    return {k:cover(k) for k in CUTS}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    print(json.dumps(result(),indent=2))
