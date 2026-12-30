"""Nearest integer coding, exact interval guards, conversion to regular digits."""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-29-order"))
import models as reg

A="ABCDE"
Q=F("4.1")
P=F("-.382"),F(".619")
J=F(".224"),F(".45")
SIGN=(1,1,-1,1,-1)
D=(2,3,3,4,4)
if not __debug__:
    raise SystemExit("enable assertions")


def ext(c,x,past):
    i=A.index(c)
    return SIGN[i]/(D[i]+x) if past else 1/(D[i]+SIGN[i]*x)


@lru_cache(None)
def hull(w,past):
    if not w:
        return P if past else J
    x,y=hull(w[1:],past)
    a,b=ext(w[0],x,past),ext(w[0],y,past)
    return (a,b) if a<b else (b,a)


def bounds(left,c,right):
    # Both wings read outwards.
    a,b=hull(left,True)
    x,y=hull(right,False)
    i=A.index(c)
    if SIGN[i]<0:
        x,y=-y,-x
    return D[i]+a+x,D[i]+b+y


def initial():
    for side,I in ((True,P),(False,J)):
        for c in A:
            a,b=hull(c,side)
            assert I[0]<a<b<I[1]
    assert max(bounds("",c,"")[1] for c in A[:3])<F("4.07")
    assert 3+2/(1+F("0.792"))>F("4.116")


def shorten(u,c,v,t):
    for k in range(len(u)+1):
        if bounds(u[:k],c,v)[0]>t:
            for m in range(len(v)+1):
                if bounds(u[:k],c,v[:m])[0]>t:
                    yield u[:k][::-1]+c+v[:m]
                    break


def prune(words):
    ans=[]
    for w in sorted(set(words),key=lambda v:(len(v),v)):
        if not any(x in w for x in ans):
            ans.append(w)
    return frozenset(ans)


@lru_cache(None)
def forced(length,t=Q):
    assert F("4.07")<=t<=F("4.116")
    bans=set()
    def walk(u,c,v):
        a,b=bounds(u,c,v)
        if a>t:
            bans.update(shorten(u,c,v,t))
        elif b>t and len(u+v)<length-1:
            l,h=hull(u,True)
            r,s=hull(v,False)
            for z in A:
                if h-l>=s-r:
                    walk(u+z,c,v)
                else:
                    walk(u,c,v+z)
    for c in A[3:]:
        walk("",c,"")
    return prune(bans)


def compact(rows):
    # Eliminate vertices outside bilateral paths, then identify equal future sets.
    live=set(range(len(rows)))
    while True:
        arcs=[(i,j) for i in live for j in rows[i] if j in live]
        new={i for i,j in arcs}&{j for i,j in arcs}
        if new==live:
            break
        live=new
    labels={i:0 for i in sorted(live)}
    while True:
        table,groups={},{}
        for i in labels:
            row=tuple(labels.get(j,-1) for j in rows[i])
            groups[i]=table.setdefault(row,len(table))
        if groups==labels:
            return tuple(table)
        labels=groups


def signed(bans):
    heads=sorted({""}|{w[:k] for w in bans for k in range(1,len(w))},key=lambda x:(len(x),x))
    idx={w:i for i,w in enumerate(heads)}
    def go(s):
        best=None
        for k in range(len(s)+1):
            e=s[k:]
            if e in bans:
                return -1
            if best is None and e in idx:
                best=idx[e]
        assert best is not None
        return best
    return compact([tuple(go(w+c) for c in A) for w in heads])


def ordinary(bans):
    # Construct a nondeterministic graph with single-digit labels.
    graph=signed(bans)
    def outputs(cur):
        i,minus=cur
        for x,j in enumerate(graph[i]):
            if j>=0:
                neg=int(SIGN[x]<0)
                a=D[x]-minus-neg
                assert 1<=a<=4
                yield str(a)+"1"*neg,(j,neg)

    pairs={(j,int(SIGN[x]<0)) for row in graph for x,j in enumerate(row) if j>=0}
    ids={v:i for i,v in enumerate(sorted(pairs))}
    arcs=[[] for _ in ids]
    for v,i in ids.items():
        for w,u in outputs(v):
            h=i
            for c in w[:-1]:
                arcs[h].append((c,len(arcs)))
                h=len(arcs)
                arcs.append([])
            arcs[h].append((w[-1],ids[u]))
    # Determinize starting at the full set, removing transients.
    ids={frozenset(range(len(arcs))):0}
    todo=list(ids)
    rows=[]
    for s in todo:
        out=[set() for _ in range(3)]
        for i in s:
            for c,j in arcs[i]:
                assert c in "123",("missing mandatory ban",c)
                out[int(c)-1].add(j)
        row=[]
        for y in map(frozenset,out):
            if not y:
                row.append(-1)
            else:
                if y not in ids:
                    ids[y]=len(ids)
                    todo.append(y)
                row.append(ids[y])
        rows.append(tuple(row))
    return compact(rows)


def accepts(rows,w):
    cur=set(range(len(rows)))
    for c in w:
        k=A.index(c)
        cur={rows[i][k] for i in cur if rows[i][k]>=0}
    return bool(cur)


def peak(bans):
    return max(reg.paths(ordinary(bans)))[:2]
