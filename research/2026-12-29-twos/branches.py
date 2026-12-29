"""Relate the trial graphs to the rank data at a fresh boundary."""
from functools import lru_cache
from pathlib import Path
import sys

from constants import N,O,Q,W

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-29-window"))
import window

post = window.guard
old = post.old
G = post.G
PLAN = old.d.plan
TWO = (((8,27),"2","11312112",""),((11,13,22,30,31,33),"2","11312112",""),
       ((7,18,19,20),"1","21311231",""))
CONFIG = {"window":(3,2,300), "eleven":(2,3,320), "pair":(2,2,360)}


def needed(path):
    # Include also the three whole cells touched by insertions in
    # the new scan. Only row and cell matter, not the omitted part.
    result = {(1133777,53),(1372592,173),(559058,3)}
    result.update(tuple(map(int,s.split()[:2])) for s in old.CUTS.read_bytes().splitlines())
    assert PLAN.filehash(path)=="587950b23f475a37490331863f15b54149a739a24dfa4e1d347ee9717db44d21"
    with path.open("rb") as f:
        active = list(map(int,next(f).split()))
        assert int(next(f))==len(old.SIMPLE)==11
        for v,x,w,p in old.SIMPLE:
            assert next(f).split()==[str(a).encode() for a in (len(v),*v,x or "-",w,p or "-")]
        assert int(next(f))==2512758
        for line in f:
            # Key 1 in the old checker means every hand. There
            # are no additional such rules for the two cores.
            i,z,h,k,j = map(int,line.split())
            if j==-1 or not old.SIMPLE[j][1] and k==0:
                result.add((i,z))
    assert set(old.d.three.DELETE)<=result and all(x for _,x,_,_ in TWO)
    return active,sorted((i,z) for i,z in result if O in divmod(i//(2*W),N))


def cost(i,texts,rules,active,step):
    result = 19
    for word in texts:
        v,s = i,0
        for c in word:
            if not active[v]&(1<<int(c)):
                break
            v = step[v][int(c)-1]
            assert v>=0
            s += 1
        if not s:
            return 0
        found = False
        for source,activation,core,_ in rules:
            t, = {step[q][int(activation)-1] if activation else q for q in source}
            for k,c in enumerate(core):
                if i==t and word[:s]==core[k:]:
                    found = True
                t = step[t][int(c)-1]
        if not found:
            return 0
        result = min(result,s)
    return result


def instance(name,chart,active,bad):
    before,after,bins = CONFIG[name]
    rules = TWO if name=="pair" else old.SIMPLE
    step = chart.next[:34]
    assert step==[list(x) for x in G.q.chart_data()]
    nodes,edges = G.machine(step,post.SIMPLE if name=="window" else rules)
    live = {O}
    for _ in nodes:
        live |= {j for i,x,j in edges if i in live}
    assert {1,32}<=live
    idx = sorted(live)
    assert len(live)=={"window":133,"eleven":77,"pair":47}[name]
    assert nodes[O]==(O,()) and (O,2,O) in edges
    at = live
    for _ in range(before):
        at = {j for i,x,j in edges if i in at and x==2}
    assert at=={O}
    pad = G.padding(nodes,edges)
    assert max(map(len,pad))<=4
    budget = [cost(nodes[i][0],nodes[i][1],rules,active,step) for i in idx]
    assert budget[idx.index(O)]==19
    parts = []
    add = parts.append
    add([len(bad)])
    parts.extend(bad)
    add([int(v*Q) for v in chart.cuts])
    add([bins,*chart.data(before,after),*chart.seed()[1:]])
    add([len(idx)])
    bounds = lru_cache(None)(chart.edge)
    for i,c in zip(idx,budget):
        q = nodes[i][0]
        out = [(x,j) for h,x,j in edges if h==i]
        add([q,c,len(out)])
        for x,j in out:
            assert nodes[j][0]==step[q][x-1]
            add([idx.index(j),*bounds(q,x)])
    data = "".join(" ".join(map(str,p))+"\n" for p in parts).encode()
    return data,dict(states=len(idx),edges=sum(i in live for i,x,j in edges),
                     settings=[before,after,bins],costs=[budget.count(i) for i in range(20)])
