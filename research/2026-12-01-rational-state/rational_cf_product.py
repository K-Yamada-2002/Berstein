"""Exact finite-state rational membership for a marked two-arm CF model.

This is not an interval finder. It decides rational heights when the reachable
graph fits the search cap; it returns an exact legal lasso on acceptance.
"""
from fractions import Fraction as Q
from functools import cache
from itertools import product
import sys,json,time
from pathlib import Path

lo=(5,19);hi=(19,24)
CORNERS=tuple(product((lo,hi),repeat=2))
# Normalize so the first nonzero coefficient is positive.
def canon(t):
    for x in t:
        if x:
            return t if x>0 else tuple(-y for y in t)
    raise AssertionError("all-zero bilinear state")

def act(t,i,a):
    A,B,C,D=t
    return canon((C,D,A+a*C,B+a*D) if i==0 else (B,A+a*B,D,C+a*D))

def split(path):
    return ["".join(str(z) for j,z in path if j==i) for i in range(2)]

def cf(prefix):
    a,b,c,d=1,0,0,1
    for x in map(int,prefix):a,b,c,d=b,a+x*b,d,c+x*d
    return a,b,c,d

def main(height,bans,root,cap=700000,protect_core=False):
    cap=int(cap);start=time.monotonic();S=Q(height)-3;u,v=S.numerator,S.denominator
    bans=(tuple(Path(bans[1:]).read_text().split()) if bans.startswith('@') else tuple(bans.split(','))) if isinstance(bans,str) else tuple(bans)
    bylen={n:{w for w in bans if len(w)==n} for n in {len(w) for w in bans}}
    roots=root.split('/')
    assert len(roots)==2 and all(not any(b in w for b in bans) for w in roots)
    # Completeness for the 11/11 root and any comparably balanced fixed seed.
    _,_,_,l=cf(roots[0]);_,_,_,r=cf(roots[1])
    assert max(l,r)<=4*min(l,r)
    assert all(Q(*lo)<=1/(x+Q(*hi))<=1/(x+Q(*lo))<=Q(*hi)for x in (1,2,3))
    K=max(map(len,bans),default=1)-1
    def suffix(w): return w[-K:] if K else ''
    t=(0,v,v,-u)
    for i,w in enumerate(roots):
        for a in map(int,w):t=act(t,i,a)
    @cache
    def possible(t):
        if max(map(abs,t))>9*v:return False
        A,B,C,D=t
        return min(a:=tuple(A*x*y+B*x*w+C*y*z+D*z*w for (x,z),(y,w) in CORNERS))<=0<=max(a)
    if not possible(t):
        return dict(status='excluded-at-root',height=height,states=0)
    init_heads=tuple(w[:K] for w in roots) if protect_core else None
    @cache
    def core_safe(p,q):
        w=p[::-1]+'3'+q
        return not any(w[i:i+n] in h for n,h in bylen.items() for i in range(len(w)-n+1))
    if init_heads and not core_safe(*init_heads):
        return dict(status='excluded-at-core',height=height,states=0)
    if init_heads and min(map(len,init_heads))==K:init_heads=None
    init=(t,*[suffix(w) for w in roots],init_heads)
    @cache
    def options(w):
        return [(a,suffix(w+a))for a in '123' if not any((w+a)[-n:] in forbidden for n,forbidden in bylen.items())]
    def outgoing(state):
        t,x,y,heads=state
        opts=[(0,a,z)for a,z in options(x)]+[(1,a,z)for a,z in options(y)]
        R=[]
        for i,a,z in opts:
            t1=act(t,i,int(a))
            if possible(t1):
                # Prefer states with smaller coefficients for a fast lasso.
                hh=heads
                if heads and len(heads[i])<K:
                    hh=(heads[0]+a,heads[1]) if i==0 else (heads[0],heads[1]+a)
                    if not core_safe(*hh):continue
                    if min(map(len,hh))==K:hh=None
                R.append((max(map(abs,t1)),i,int(a),(t1,z,y,hh) if i==0 else (t1,x,z,hh)))
        return iter(sorted(R))
    on={init:0}; visited={init}; stack=[(init,outgoing(init),None)]
    while stack:
        s,child,edge=stack[-1]
        r=next(child,None)
        if r is None:
            del on[s];stack.pop();continue
        _,i,a,z=r
        if z in on:
            k=on[z]
            h=[e for _,_,e in stack[1:k+1]]
            g=[e for _,_,e in stack[k+1:]]+[(i,a)]
            x,y=split(h);p,q=split(g)
            assert p and q, "matrix invertibility forces both arms to advance in a cycle"
            return dict(status='exact-positive',height=height,language=bans,prefixes=(roots[0]+x,roots[1]+y),periods=(p,q),
                        states=len(visited),cycle=len(g),seconds=time.monotonic()-start)
        if z in visited:continue
        if len(visited)>=cap:
            return dict(status='capped-no-conclusion',height=height,states=len(visited),seconds=time.monotonic()-start)
        visited.add(z);on[z]=len(stack);stack.append((z,outgoing(z),(i,a)))
    return dict(status='excluded-relative-to-root',height=height,states=len(visited),seconds=time.monotonic()-start)
if __name__=='__main__':
    print(json.dumps(main(*sys.argv[1:])))
