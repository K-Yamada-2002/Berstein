"""Emit raw-label enclosures and one finite transport table per DAT side."""
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from math import floor, ceil
from pathlib import Path
import json, sys

data=Path(sys.argv[1]).read_bytes()
assert sha256(data).hexdigest()=="30c9ab07fc65114f4291227fa6fa4351ff5aee9263e9c2df3d7fcf8fdc426bf2"
meta=json.loads(Path(sys.argv[2]).read_bytes())
bans=sorted(meta["forbidden"])
assert bans==["1313","21312","3131"]
ps=sorted({v[:i] for v in bans for i in range(len(v))})
def ctx(w): return max((p for p in ps if w.endswith(p)),key=len)
def legal(w): return not any(v in w for v in bans)
def canon(p,c):
    c=next(c[:j] for j in range(1,len(c)+1) if len(c)%j==0 and c[:j]*(len(c)//j)==c)
    while p and p[-1]==c[-1]:
        p,c=p[:-1],c[-1]+c[:-1]
    return p,c
@cache
def cycle(p,par):
    seen,w={},""
    while (p,par) not in seen:
        seen[p,par]=len(w)
        d=next(d for d in ("321" if par==0 else "123") if legal(p+d))
        p,par=ctx(p+d),1-par
        w+=d
    n=seen[p,par]
    return canon(w[:n],w[n:])
@cache
def fold(p,c,n,a,b):
    for d in reversed((p+c*n)[:n]):
        a,b=F(1,int(d)+b),F(1,int(d)+a)
    return a,b
Q=2**48
def code(t):
    a,b=fold(*t,90,F(2637,10000),F(7914,10000))
    return floor(Q*a),ceil(Q*b)
def pair(ctx0,par,u):
    s=ctx(ctx0+u); k=(par+len(u))%2
    a,b=cycle(s,k),cycle(s,1-k)
    return canon(u+a[0],a[1]),canon(u+b[0],b[1])

ls=iter(data.decode().splitlines())
magic,N,E,L,H,T,P,A=next(ls).split()
assert magic=="FREIMAN_DYADIC_GRAPH_V1"
N,E,L,H,T,P,A=map(int,(N,E,L,H,T,P,A))
for _ in range(T+P+H-L+2): next(ls)
pool={}
per_state=[]
side_moves=[]
side_maps=[]
for i,(p,k,s) in enumerate(meta["geometry"]):
    next(ls); pk,_,_,pid,n=map(int,next(ls).split())
    assert k==pk
    tails=[tuple(map(int,next(ls).split())) for _ in range(n)]
    assert tails[pid]==code(cycle(p,k))
    labels={}
    def bind(j,t):
        assert labels.setdefault(j,t)==t
        assert tails[j]==code(t)
        assert pool.setdefault(t,tails[j])==tails[j]
    moves=[]
    for j,u in enumerate(meta["ext"]):
        r=list(map(int,next(ls).split()))
        if r==[-1]:
            assert not legal(p+u); continue
        assert legal(p+u)
        a,b=pair(p,k,u)
        bind(r[-2],a); bind(r[-1],b)
        c=r[0]
        cp,ck,cs=meta["geometry"][c]
        assert cp==ctx(p+u) and ck==(k+len(u))%2
        if k:
            assert code(b)[1] < code(a)[0]
        else:
            assert code(a)[1] < code(b)[0]
        l,rp=cycle(cp,ck),cycle(cp,1-ck)
        assert not l[0] and not rp[0]
        moves.append((j,c,u,r[-2],r[-1],l[1],rp[1]))
    assert len(moves)>0 and moves[0][2]=="" and moves[0][3]==pid
    side_maps.append([labels[j] for j in range(n)])
    side_moves.append(moves)
    assert set(labels)==set(range(n))
    per_state.append(n)
assert next(ls,None) is None
failures={}
for n in range(26,41):
    bad=set()
    for t,(a,b) in pool.items():
        l,h=fold(*t,n,F(1,4),F(4,5))
        if not F(a,Q)<=l<=h<=F(b,Q): bad.add(t)
    failures[n]=len(bad)
    if not bad:break
print("total raw IDs",sum(per_state),"unique raw labels",len(pool),"max finite prefix",max(len(p) for p,c in pool))
print("underlength failures",failures)

assert failures[28]==0 and sum(per_state)==8256 and len(pool)==398
assert sum(map(len,side_moves))==6462 and len(side_moves)==26
def csv(s): return ",".join(map(str,s))
def arr(s): return "#["+csv(s)+"]"
def lst(s): return "["+csv(s)+"]"
def literal(t):
    a,b=pool[t]
    p,c=t
    assert len(p)<=10 and 8%len(c)==0
    return f"⟨{arr((p+c*18)[:18])}, {a}, {b}⟩"
labels=list(pool)
ids={t:i for i,t in enumerate(labels)}
rindex={}
mappings=[]
for mapping,moves,st in zip(side_maps,side_moves,meta["geometry"],strict=True):
    rel=[]
    for ext,child,u,a,b,p,q in moves:
        key=(mapping[a],mapping[b],u,child,st[1])
        j=rindex.setdefault(key,len(rindex))
        rel.append((ext,a,b,j))
    mappings.append({"labels":[ids[t] for t in mapping],"moves":rel})
assert len(rindex)==676
Path("raw-certificate-map.json").write_text(json.dumps(mappings,separators=(",",":"))+"\n")

for n in range(0,len(labels),40):
    j=n//40
    Path(f"Mixed39RawBounds{j:02d}.lean").write_text(f"""-- Generated from the pinned DAT by emit_raw.py.
import Mixed39RawCore

namespace Berstein.Mixed39.Raw.Bounds{j:02d}

def labels : List Label := [
"""+",\n".join("  "+literal(t) for t in labels[n:n+40])+"""]

set_option maxRecDepth 12000 in
set_option maxHeartbeats 0 in
theorem checked : labels.all (fun t => decide (checkBox t)) = true := by decide +kernel

theorem sound {t : Label} (h : t ∈ labels) : (code t).mem (actual t) :=
  box_sound t (of_decide_eq_true (List.all_eq_true.mp checked t h))

#print axioms sound
"""+f"end Berstein.Mixed39.Raw.Bounds{j:02d}\n")

moves=list(rindex)
for n in range(0,len(moves),34):
    j=n//34
    rows=[]
    for a,b,u,c,k in moves[n:n+34]:
        rows.append(f"  ⟨{literal(a)}, {literal(b)}, {lst(u)}, {c}, {str(k==1).lower()}⟩")
    Path(f"Mixed39RawMoves{j:02d}.lean").write_text(f"""-- Generated from the pinned DAT by emit_raw.py.
import Mixed39RawMove

namespace Berstein.Mixed39.Raw.Moves{j:02d}

def rows : List Move := [
"""+",\n".join(rows)+"""]

set_option maxRecDepth 12000 in
set_option maxHeartbeats 0 in
theorem checked : rows.all checkMove = true := by decide +kernel

theorem sound {m : Move} (hm : m ∈ rows) : m.Semantics :=
  move_sound m (List.all_eq_true.mp checked m hm)

#print axioms sound
"""+f"end Berstein.Mixed39.Raw.Moves{j:02d}\n")
print(f"{len(rindex)} distinct checked move records cover the 6462 rows")
