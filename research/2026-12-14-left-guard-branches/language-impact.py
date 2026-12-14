"""Compare equal-guard ban sets in exact finite-word and growth diagnostics."""
import argparse, collections, json
from fractions import Fraction as Q
from importlib.machinery import SourceFileLoader
g=SourceFileLoader("g","front-guard.py").load_module()

def graph(bans):
    P=sorted({w[:i] for w in bans for i in range(len(w))},key=lambda w:(-len(w),w))
    T={s:[next(t for t in P if (s+d).endswith(t)) for d in "123"
          if not any((s+d).endswith(w) for w in bans)] for s in P}
    return T

def score(extra):
    bans=set(g.COMMON+[extra,extra[::-1]]) if extra else set(g.COMMON)
    T=graph(bans)
    # Count finite allowed words, including those without infinite continuations.
    counts=collections.Counter({"":1}); f={}
    for n in range(1,65):
        nxt=collections.Counter()
        for s,v in counts.items():
            for t in T[s]: nxt[t]+=v
        counts=nxt
        if n in (16,32,64): f[n]=sum(counts.values())
    # Trim states which cannot extend indefinitely. T on all live states has this exact Collatz enclosure
    # for the growth rate of its path count. No irreducibility assumed.
    alive=set(T)
    while True:
        new={s for s in alive if any(t in alive for t in T[s])}
        if new==alive:break
        alive=new
    v={s:1 for s in alive}
    for n in range(100):
        w={s:sum(v[t] for t in T[s] if t in alive) for s in alive}
        if n==99:
            low=min(Q(w[s],v[s]) for s in alive)
            high=max(Q(w[s],v[s]) for s in alive)
        v=w
    return {"word":extra or "base", "live_contexts":len(alive),
       "finite_words":f,"growth_lower":str(low),"growth_upper":str(high),
       "growth_estimate":float((low+high)/2)}

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("words",nargs="+")
    a=p.parse_args()
    for w in a.words:print(json.dumps(score(w if w!="base" else "")))
