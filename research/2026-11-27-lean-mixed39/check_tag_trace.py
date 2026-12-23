from collections import defaultdict
from fractions import Fraction
from functools import cache
from hashlib import sha256
from math import floor, ceil
from pathlib import Path
import json

EXPECTED = '30c9ab07fc65114f4291227fa6fa4351ff5aee9263e9c2df3d7fcf8fdc426bf2'
data = Path("candidate.dat").read_bytes()
assert sha256(data).hexdigest() == EXPECTED
meta = json.loads(Path("candidate.json").read_bytes())
assert sorted(meta["forbidden"]) == ["1313", "21312", "3131"]
bans = tuple(meta["forbidden"])
proper = {u[:i] for u in bans for i in range(len(u))}
def context(w):
    return max((s for s in proper if w.endswith(s)), key=len)
def legal(w):
    return all(s not in w for s in bans)

def canon(p, w):
    w = next(w[:i] for i in range(1,len(w)+1)
             if len(w)%i == 0 and w[:i]*(len(w)//i) == w)
    while p and p[-1] == w[-1]:
        p, w = p[:-1], w[-1]+w[:-1]
    return p,w

@cache
def anchor(p, parity):
    seen, w = {}, ""
    while (p,parity) not in seen:
        seen[p,parity] = len(w)
        a = next(a for a in ("321" if parity == 0 else "123") if legal(p+a))
        w += a
        p,parity = context(p+a),1-parity
    k = seen[p,parity]
    return canon(w[:k],w[k:])

@cache
def mat(w):
    a,b,c,d = 1,0,0,1
    for j in map(int,w):
        a,b,c,d = b,a+b*j,d,c+d*j
    return a,b,c,d

@cache
def tailbox(p,w):
    a,b,c,d = mat((p+w*90)[:90]); S=2**48
    ys = sorted((a*x+b)/(c*x+d) for x in (Fraction(2637,10000),Fraction(7914,10000)))
    return floor(S*ys[0]),ceil(S*ys[1])

lines = iter(data.decode().splitlines())
magic,N,E,L,H,types,pairs,aux = next(lines).split()
N,E,L,H,types,pairs,aux = map(int,(N,E,L,H,types,pairs,aux))
assert magic == "FREIMAN_DYADIC_GRAPH_V1" and aux == 0
assert (N,E,L,H) == (26,337,-140,140)
exts,states = meta["ext"],meta["geometry"]
reps = meta["prototypes"]
assert len(set(exts)) == E and exts[0] == "" and len(states) == len(reps) == N
for _ in range(types+pairs+H-L+2):
    next(lines)
for i,(p,k,s) in enumerate(states):
    assert (context(reps[i]),len(reps[i])%2,reps[i][-2:]) == (p,k,s)
all_rows = defaultdict(list)
nlegal = 0
for i,(p,k,s) in enumerate(states):
    next(lines) # normalized width
    pk,_,_,root,ntail = map(int,next(lines).split())
    assert pk == k and 0 <= root < ntail
    tailboxes = [tuple(map(int,next(lines).split())) for _ in range(ntail)]
    par = anchor(p,k)
    assert tailboxes[root] == tailbox(*par)
    for j,u in enumerate(exts):
        row = list(map(int,next(lines).split()))
        if not legal(p+u):
            assert row == [-1]
            continue
        nlegal += 1
        assert len(row) == 11
        child,_,tag = row[:3]
        assert 0 <= child < N
        w = reps[i]+u
        assert states[child] == [context(w),len(w)%2,w[-2:]]
        ch = anchor(*states[child][:2])
        assert tailboxes[row[-2]] == tailbox(*canon(u+ch[0],ch[1]))
        assert (tag != 0) == (canon(u+ch[0],ch[1]) == par)
        if tag:
            all_rows[tag].append((i,j,child,u,mat(u),ch,row[3:5]))
assert next(lines,None) is None
assert nlegal == 6462 and sum(map(len,all_rows.values())) == 286
assert set(all_rows) == set(range(1,109))
traces = {9:(14,1,232),24:(12,1,38),28:(12,2,1442)}
for t,rows in all_rows.items():
    if t == 1:
        assert len(rows) == 26 and all(not r[3] and r[4] == (1,0,0,1) for r in rows)
    elif t in traces:
        n,k,T = traces[t]
        assert len(rows) == n
        for _,_,_,u,(a,b,c,d),(p,w),_ in rows:
            assert not p and u == w*k and a*d-b*c == 1 and a+d == T and d > a and c >= 0
    else:
        assert len({(r[4][2:],r[5]) for r in rows}) == 1
print("tag classifications:", len(all_rows),sum(map(len,all_rows.values())), "legal transitions:", nlegal)
Path("tag-trace-table.json").write_text(json.dumps(all_rows, separators=(",",":"))+"\n")
