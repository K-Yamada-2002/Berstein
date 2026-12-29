"""Ordinary paths with and without active digits. Ignore any fixed entrance here."""
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-29-entrances"))
from ceilings import ADJ, MASKS, F, eight, interval
from reader import best, bounds
from shortest import reduced

PAIR = ((15,"13112"),(21,"31211"))
P = ("331131213","312131133")
S = ("1131213113212","1131213113213")
Q = P+S+tuple(w[::-1] for w in S)
R = ("131","21322")
WINDOW = F("4.3")
CASES = (
    ("passive41",1,(),F("4.1"),F("4.112958"),R),
    ("passive43",1,(),WINDOW,F("4.300129159"),P),
    ("pair43",0,PAIR,WINDOW,F("4.300074439"),Q),
    ("run43",5,(),WINDOW,F("4.30007443954"),Q),
)
J = lru_cache(None)(interval)


class Graph:
    """Every edge stores whether it completes a monitored literal factor."""
    def __init__(self,k,bans=(),monitor=()):
        self.nodes = [(i,0,()) for i in range(34)]
        num = {v:i for i,v in enumerate(self.nodes)}
        starts = defaultdict(set)
        for i,w in bans:
            starts[i].add(w)
        assert all(monitor) and all(w for i,w in bans)
        self.step = {}
        permitted = []
        for i,(v,c,duties) in enumerate(self.nodes):
            for d,u in enumerate(ADJ[v],1):
                if u<0:
                    continue
                r = c+1 if MASKS.get(v,0)&(1<<d) else 0
                if k and r>=k:
                    continue
                pending = {w[1:] for w in set(duties).union(starts[v],monitor)
                           if w.startswith(str(d))}
                bad = "" in pending
                pending.discard("")
                nxt = (u,r if k else 0,tuple(sorted(pending)))
                if nxt not in num:
                    num[nxt] = len(self.nodes)
                    self.nodes.append(nxt)
                j = num[nxt]
                self.step[i,str(d)] = j,bad
                if not bad:
                    permitted.append((i,d,j))
        # Histories produced by stepping over a marked completion can add
        # copies of initial states. Every retained duty is literal. A
        # bi-infinite path reads all relevant starts inside the path.
        self.edges = reduced(permitted)
        self.live = {i for i,d,j in self.edges}
        assert self.live and self.live=={j for i,d,j in self.edges}
        self.g = defaultdict(list)
        self.legal = {}
        for i,d,j in self.edges:
            self.g[i].append((str(d),j))
            self.g[~j].append((str(d),~i))
            self.legal[i,str(d)] = j
        assert len(self.legal)==len(self.edges)

    def states(self,initial,w):
        s = set(initial)
        for d in w:
            s = {j for i in s for c,j in self.g[i] if d==c}
        return s

    def run(self,i,w,allow=False):
        errors = []
        for m,d in enumerate(w):
            if (i,d) not in self.step:
                return None,None
            i,flag = self.step[i,d]
            if flag:
                if not allow:
                    return None,None
                errors.append(m)
        return i,errors

    def core(self):
        # Find the vertex approached by repeated twos. Restrict both
        # directions to legal edges when taking its strong component.
        v,flags = self.run(16,"2"*32)
        assert v in self.live and not flags and self.legal[v,"2"]==v
        def reach(i):
            seen = {i}
            queue = [i]
            for s in queue:
                for _,j in self.g[s]:
                    if j not in seen:
                        seen.add(j)
                        queue.append(j)
            return seen
        return reach(v)&{~j for j in reach(~v)}

    def ceiling(self,component=None):
        edges = self.edges
        if component is not None:
            edges = [(i,d,j) for i,d,j in edges if i in component and j in component]
        g = defaultdict(list)
        for i,d,j in edges:
            g[i].append((str(d),j))
            g[~j].append((str(d),~i))
        results = []
        for i,d,j in edges:
            if d==3:
                x,y = best(g,[~i]),best(g,[j])
                results.append((*bounds(x,y),x,y))
        lo,hi,a,b = max(results)
        assert lo>4
        for low,high,x,y in results:
            if high>=lo:
                assert eight.same((x,y),(a,b))
        return (lo,hi),(a,b)


def segments(G,q,extra=None):
    # When extra is present retain only the middle range and report
    # every prefix reaching its specified stopping rule.
    count = 0
    leaves = []
    def walk(i,x,y,s):
        nonlocal count
        count += 1
        assert len(x)+len(y)<=44 and count<=50000
        a,b = J(x)
        c,d = J(y)
        if extra is not None:
            t,matched = extra
            if 3+a+c>t or 3+b+d<=q:
                return
            if matched(x,y):
                leaves.append((i,x,y,s,True))
                return
        elif 3+a+c>q or 3+b+d<q:
            leaves.append((i,x,y,s,3+a+c>q))
            return
        side = int(d-c>b-a)
        opt = defaultdict(set)
        for v in s[side]:
            for digit,j in G.g[v]:
                opt[digit].add(j)
        assert opt
        for digit,z in sorted(opt.items()):
            if side:
                walk(i,x,y+digit,(s[0],z))
            else:
                walk(i,x+digit,y,(z,s[1]))
    for i,d,j in G.edges:
        if d==3:
            walk(i,"","",({~i},{j}))
    return count,leaves


def extremal(G,states,w,low):
    # 'low' refers to the full value including w.
    s = frozenset(states)
    pos = {}
    while (s,len(w)%2) not in pos:
        pos[s,len(w)%2] = len(w)
        opt = defaultdict(set)
        for i in s:
            for d,j in G.g[i]:
                opt[d].add(j)
        digit = (min if low==(len(w)%2==1) else max)(opt)
        w += digit
        s = frozenset(opt[digit])
        assert s
    m = pos[s,len(w)%2]
    return w[:m],w[m:]


def nearest(G,leaves,high):
    values = []
    for i,x,y,(u,v),side in leaves:
        if side==high:
            a,b = extremal(G,u,x,high),extremal(G,v,y,high)
            values.append((*bounds(a,b),a,b))
    l,h,x,y = (min if high else max)(values)
    for a,b,p,q in values:
        if b>=l and a<=h:
            assert eight.same((x,y),(p,q))
    return l,h,(x,y)


def stationary(G,q,words):
    count,leaves = segments(G,q)
    high = [x[::-1]+"3"+y for _,x,y,s,b in leaves if b]
    assert set(high)==set(words)
    for w in words:
        n = len(w)//2
        assert len(w)==2*n+1 and w[n]=="3" and G.states(G.live,w)
        assert 3+J(w[:n][::-1])[0]+J(w[n+1:])[0]>q
    l,h,lower = nearest(G,leaves,False)
    a,b,upper = nearest(G,leaves,True)
    assert h<q<a
    return dict(nodes=count,leaves=len(leaves),high_tests=len(high),words=sorted(words),
                lower=lower,upper=upper,below=eight.interval(l,h),above=eight.interval(a,b))
