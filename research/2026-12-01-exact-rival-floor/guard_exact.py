#!/usr/bin/env python3
"""Exact all-position guard using full suffix contexts and a reverse language.

Records a guard for #44's unchanged root and admits the exact endpoint.
No reliance on old interval proof data, capping functions, or numerical search.
"""
from collections import defaultdict, deque
from functools import cache
from fractions import Fraction as Q
from itertools import product
from math import isqrt
import json
import sys

BANS = ("1313", "21312", "311131213", "312131113", "3131", "131212131")
ARMS = ("111321", "121331")
WIDTH = max(map(len,BANS)) - 1
DIGITS = "123"
J = (Q(5,19),Q(19,24))
TARGET = {1:Q(3605320,814203), 10:Q(-13996,814203)}
LIGHT = Q("4.37367678805")
assert set(BANS)=={w[::-1] for w in BANS}
assert 2 + 2*J[1] < LIGHT
assert all(J[0] <= 1/(int(d)+J[1]) <= 1/(int(d)+J[0]) <= J[1] for d in DIGITS)
assert all(1/(d+J[0]) < 1/(d-1+J[1]) for d in (2,3))

def good(w):
    return not any(v in w for v in BANS)

def edges(s):
    return {d:(s+d)[-WIDTH:] for d in DIGITS if good(s+d)}

def reachable(start):
    G={}
    pending=list(start)
    while pending:
        p=pending.pop()
        if p in G: continue
        G[p]=edges(p)
        pending.extend(b for b in G[p].values() if b not in G)
    return G

def reverse(G):
    R=defaultdict(lambda:defaultdict(set))
    for s,out in G.items():
        for d,t in out.items(): R[t][d].add(s)
    return R

@cache
def matrix(w):
    a,b,c,d=1,0,0,1
    for x in map(int,w):a,b,c,d=b,a+b*x,d,c+d*x
    return a,b,c,d

@cache
def upper(w):
    a,b,c,d=matrix(w)
    return max((a*t+b)/(c*t+d) for t in J)

def greedy(start, adj, maximize=True):
    # All live paths have one next digit, and the digit cylinders are strictly
    # ordered (see checks above). Then pick lexicographic extrema in alternating
    # order; repeated paired states give a purely exact eventual period.
    word=[]
    seen={}
    state=frozenset(start)
    while (state,maximize) not in seen:
        seen[state,maximize]=len(word)
        for d in DIGITS if maximize else DIGITS[::-1]:
            ends=frozenset(t for s in state for t in adj(s).get(d,()))
            if ends:break
        else:raise AssertionError("dead context")
        word.append(d)
        state,maximize=ends,not maximize
    i=seen[state,maximize]
    return "".join(word[:i]),"".join(word[i:])

@cache
def squarefree(n):
    h,k=1,2
    while k*k<=n:
        while n%(k*k)==0:
            h,n=h*k,n//(k*k)
        k+=1
    return h,n

@cache
def tail(pair):
    p,w=pair
    a,b,c,d=matrix(w)
    k,n=squarefree((a+d)**2-4*(a*d-b*c))
    assert n>1 and c>0
    u,v=Q(a-d,2*c),Q(k,2*c)
    a,b,c,d=matrix(p)
    r,s=c*u+d,c*v
    x,y=a*u+b,a*v
    z=r*r-s*s*n
    return (x*r-y*s*n)/z,(y*r-x*s)/z,n

def sums(a,b):
    R={1:Q(3)}
    for x,y,d in map(tail,(a,b)):
        R[1]+=x
        R[d]=R.get(d,0)+y
    return {d:c for d,c in R.items() if c}

def interval(S,k=160):
    A=B=Q(0)
    for d,c in S.items():
        if d==1:
            u=v=Q(1)
        else:
            b=1<<k;j=isqrt(d*b*b)
            u,v=Q(j,b),Q(j+1,b)
        A+=c*(u if c>=0 else v)
        B+=c*(v if c>=0 else u)
    return A,B

TLO,THI=interval(TARGET)
assert LIGHT < TLO <= THI < Q("4.373676788060")

def one_side(p,q):
    assert good(p) and good(q) and len(p)<WIDTH and len(q)<WIDTH
    G=reachable([p])
    H=reachable([q])
    # Direct transition tables are independent of history before the retained
    # full length-8 suffix. Short states are the initial transient contexts.
    assert all(G[s] for s in G) and all(H[s] for s in H)
    R=reverse(G)
    bridge=p[::-1]+"3"+q
    def inward(s):
        mode,u=s
        if mode=="out":
            return {d:{("out",v)} for d,v in H[u].items()}
        if mode=="traverse":
            d=bridge[u]
            return {d:{("out",q) if u+1==len(bridge) else ("traverse",u+1)}}
        prev={d:{("in",v) for v in t} for d,t in R[u].items()}
        if u==p: prev.setdefault(bridge[0],set()).add(("traverse",1))
        return prev
    def F(s):return {d:{t} for d,t in G[s].items()}
    @cache
    def fout(s,maximize=True):return greedy([s],F,maximize)
    def FF(s):return {d:{t} for d,t in H[s].items()}
    @cache
    def other(maximize):return greedy([q],FF,maximize)
    def pref(w,t):return w+t[0],t[1]
    count=checked=0; equals=[]
    def check(a,b,parent):
        nonlocal checked
        checked+=1
        S=sums(a,b)
        if S==TARGET:
            equals.append([parent,a,b]);return
        _,z=interval(S,224)
        assert z<TLO,(a,b,S,parent)
    for i,d in enumerate(p):
        if d!="3":continue
        left,right=p[:i][::-1]+"3"+q,p[i+1:]
        check(pref(left,other(len(left)%2==0)),pref(right,fout(p,len(right)%2==0)),("fixed",i+1))
    for s,out in G.items():
        if "3" not in out:continue
        t=out["3"]
        count+=1
        # The preceding suffix s is a *forced* inward prefix even when it
        # includes part of the originally fixed arm. Bound the rest by J.
        right=fout(t)
        _, z=interval({1:tail(right)[0],tail(right)[2]:tail(right)[1]})
        if 3+upper(s[::-1])+z<LIGHT:continue
        left=greedy([("in",s)],inward)
        check(left,right,("outside",s,t))
    return {"arm":p,"states":len(G),"later_centers":count,"exact_comparisons":checked,"equalities":equals}

def bulk():
    G=reachable([""])
    assert all(G[s] for s in G)
    @cache
    def ex(s,sign):
        return greedy([s],lambda s:{d:{t}for d,t in G[s].items()},sign)
    visits=0;exact=0;eq=[]
    stack=[("","")]
    while stack:
        p,q=stack.pop();visits+=1
        if 3+upper(p)+upper(q)<LIGHT:continue
        if len(p)==len(q)==WIDTH:
            a,b=ex(p,len(p)%2==0),ex(q,len(q)%2==0)
            a,b=(p+a[0],a[1]),(q+b[0],b[1])
            S=sums(a,b);exact+=1
            if S==TARGET: eq.append([p,q,a,b])
            else:assert interval(S,224)[1]<TLO,(p,q,a,b,S)
            continue
        if len(q)>=len(p) and len(p)<WIDTH:
            stack.extend((p+d,q) for d in DIGITS if good((p+d)[::-1]+"3"+q))
        else:
            stack.extend((p,q+d) for d in DIGITS if good(p[::-1]+"3"+q+d))
    assert eq
    return {"contexts":len(G),"visited":visits,"exact_comparisons":exact,"equalities":eq}

def main():
    ans={"guard":{"rational":"3605320/814203","sqrt10":"-13996/814203"},"bulk":bulk(),"root":[one_side(*ARMS),one_side(*ARMS[::-1])]}
    assert any(x["equalities"] for x in ans["root"])
    print(json.dumps(ans,indent=2))
if __name__=="__main__": main()
