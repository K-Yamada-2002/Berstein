"""Exact location of the 21/5 entry equation in the projective grid.

This tests entry into a cell, **not** whether the cell has successors.
"""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import runpy
import json

grid = Path(__file__).resolve().parent.parent/"2026-12-13-projective-search"/"grid"
data = (grid/"input.txt").read_text().splitlines()
assert data[0] == "13" and data[14] == "26"
charts = [list(map(int,e.split())) for e in data[1:14]]
S = 2**21
cuts = list(map(int,data[15:]))
m = runpy.run_path(str(grid/"charts.py"))
state,legal = m["state"],m["legal"]
keys = sorted({state(w) for n in range(2,6) for w in map("".join,product("123",repeat=n)) if legal(w)})


def mat(w):
    u = (1,0,0,1)
    for x in w:
        u = mul(u,(0,1,1,int(x)))
    return u


def mul(x,y):
    a,b,c,d=x
    u,v,w,z=y
    return (a*u+b*w,a*v+b*z,c*u+d*w,c*v+d*z)


def adj(a):
    x,y,u,v=a
    return (v,-y,-u,x)


def trans(a):
    x,y,u,v=a
    return (x,u,y,v)


def raw_pair(u,v):
    i,j = (keys.index(state("11"+w)) for w in (u,v))
    l,r = (trans(adj(charts[i][:4])),adj(charts[j][:4]))
    left,right = mul(l,trans(mat(u))),mul(mat(v),r)
    P = mul(left,mul((4,3,3,-4),right))
    Q0 = mul(left,mul((-5,-10,-10,-20),right))
    return i,j,P,Q0


def locate(u,v, span):
    i,j,P,Q0 = raw_pair(u,v)
    if abs(P[1])<abs(P[2]):
        i,j,P,Q0 = j,i,trans(P),trans(Q0)
    l,r=(1 if a>0 else -1 for a in P[1:3])
    A,B,C,D = zip(P,Q0)
    scale=lambda a,c: tuple(c*z for z in a)
    add=lambda a,b: tuple(x+y for x,y in zip(a,b))
    neg=lambda a: scale(a,-1)
    a=scale(A,r)
    p=scale(B,l)
    q=scale(C,r)
    z=scale(D,-l)
    w=add(p,q)

    def val(a,e):
        return a[0]+a[1]*e

    def ratio(a,e):
        return val(a,e)/val(w,e)

    assert all(val(w,e)>0 and val(p,e)>=val(q,e)>0 for e in span)
    k=next(k for k in range(26) if Q(cuts[k],S)<=ratio(p,Q(0))<=Q(cuts[k+1],S))
    T=max(((S-c)*charts[i][-1]+c*charts[j][-1])*106 for c in cuts[k:k+2])
    c=Q(3+(T+10**9-1)//10**9,S)
    capfails=all(abs(ratio(a,e))>c and ratio(a,e)*ratio(a,Q(0))>0 for e in span)
    result=dict(states=[i,j],bin=k,sign=l*r,
                p=str(ratio(p,Q(0))),a=str(ratio(a,Q(0))),z=str(ratio(z,Q(0))),
                cap=str(c),capfails=capfails)
    if capfails:
        assert all(Q(cuts[k],S) <= ratio(p,e) <= Q(cuts[k+1],S) for e in span)
        return result
    lo,hi=span
    for atom in range(512):
        x,y=Q(atom-256,256),Q(atom-255,256)
        f=lambda x:add(scale(w,x),scale(a,x*x))
        if val(f(x),Q(0))<=val(z,Q(0))<=val(f(y),Q(0)):
            break
    else:
        raise AssertionError("No initial atom")
    inequalities = [p,q,add(p,neg(q)),w,add(p,scale(w,-Q(cuts[k],S))),
                    add(scale(w,Q(cuts[k+1],S)),neg(p)),
                    add(scale(w,c),neg(a)),add(scale(w,c),a),
                    add(z,neg(f(x))),add(f(y),neg(z))]
    for c0,c1 in inequalities:
        assert c0 >= 0
        if c1>0:
            lo=max(lo,-c0/c1)
        elif c1<0:
            hi=min(hi,-c0/c1)
    assert lo<0<hi and all(val(t,e)>=0 for t,e in product(inequalities,(lo,hi)))
    result.update(atom=atom, neighborhood=[str(lo),str(hi)])
    return result


if __name__=="__main__":
    span=(Q(-1,1000),Q(1,1000))
    a=locate("","",span)
    b=locate("2111","1112",span)
    assert a["capfails"] and not b["capfails"]
    print(json.dumps(dict(initial=a,matched_return=b),indent=2))
