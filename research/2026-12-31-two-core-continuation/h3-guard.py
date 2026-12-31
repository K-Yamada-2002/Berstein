"""Independent literal-state automaton, all-position guard, padding for pair.
No original graph construction or extremum routine imported.
"""
from pathlib import Path
from collections import defaultdict,deque
from fractions import Fraction as F
from math import isqrt
import json
Q=1<<40
chart=Path('../rescache/state/chart').read_text().splitlines();ADJ=[tuple(map(int,l.split()[:3])) for l in chart[1:35]]
S=[(17,'11312112'),(21,'21311231'),(17,'1121311232')]
# state + simultaneous monitored nonempty path prefixes. Each word starts
# at the specified state before the first character. Full match is forbidden.
def make():
    states=[(1,frozenset()),(32,frozenset())];index={s:i for i,s in enumerate(states)};edges=[]
    for i,(t,live) in enumerate(states):
        for d,j in enumerate(ADJ[t],1):
            if j<0:continue
            d=str(d);possible=set(live)|{(n,0) for n,(s,w) in enumerate(S) if s==t}
            next0=frozenset((n,k+1) for n,k in possible if S[n][1][k]==d)
            if any(k==len(S[n][1]) for n,k in next0):continue
            new=(j,next0)
            if new not in index:index[new]=len(states);states.append(new)
            edges.append((i,d,index[new]))
    living=set(range(len(states)))
    while True:
        more={i for i,d,j in edges if j in living}
        if more==living:break
        living=more
    assert {0,1}<=living
    return states,[(i,d,j) for i,d,j in edges if i in living and j in living],living
states,edges,live=make();out=defaultdict(list)
for i,d,j in edges:out[i].append((d,j));out[~j].append((d,~i))
# Traversing inward from each root crosses fixed connector to opposite root.
z=len(states)
for src,word,dst in ((0,'11111131231',1),(1,'13213111111',0)):
    at=~src
    for k,d in enumerate(word):
        next0=dst if k+1==len(word) else z
        out[at].append((d,next0));at=next0;z+=1
assert all(j in out for i in out for _,j in out[i])

def greedy(nodes):
    left=frozenset(nodes);seen={};w=''
    while (left,len(w)%2) not in seen:
        seen[left,len(w)%2]=len(w);v=defaultdict(set)
        for i in left:
            for d,j in out[i]:v[d].add(j)
        d=(min if len(w)%2==0 else max)(v);w+=d;left=frozenset(v[d])
    i=seen[left,len(w)%2];return w[:i],w[i:]

def digits_bound(word):
    def cf(t):
        p,q=t.numerator,t.denominator
        for d in reversed(word):p,q=q,p+int(d)*q
        return F(p,q)
    return sorted([cf(F(0)),cf(F(1))])
def enclosure(path):
    a,b=path;return digits_bound((a+b*160)[:160])
def alg_add(x,y):return (x[0]+y[0],x[1]+y[1])
def alg_mul(x,y):return (x[0]*y[0]+10*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def alg_div(x,y):
    den=y[0]*y[0]-10*y[1]*y[1]
    return tuple(v/den for v in alg_mul(x,(y[0],-y[1])))
def matrix(w):
    a,b,c,d=1,0,0,1
    for k in map(int,w):a,b,c,d=b,a+b*k,d,c+d*k
    return a,b,c,d

def exact(path):
    f,p=path;a,b,c,d=matrix(p);disc=(d-a)**2+4*b*c;z=isqrt(disc//10)
    assert disc==10*z*z,(p,disc)
    t=(F(a-d,2*c),F(z,2*c));assert t[1]>0
    a,b,c,d=matrix(f)
    return alg_div(alg_add(alg_mul((F(a),F(0)),t),(F(b),F(0))),alg_add(alg_mul((F(c),F(0)),t),(F(d),F(0))))
h2=(F(64569934,14777748),-F(273689,14777748))
D=10**100;t=isqrt(10*D*D)
lo=h2[0]+h2[1]*F(t+1,D);hi=h2[0]+h2[1]*F(t,D)
all0=[];ties=[];non_ties=[]
for i,d,j in edges:
    if d!='3':continue
    l,r=greedy([~i]),greedy([j]);x,y=enclosure(l),enclosure(r);v=(3+x[0]+y[0],3+x[1]+y[1]);all0.append((i,j))
    if v[1]<lo:non_ties.append(v[1]);continue
    assert alg_add((F(3),F(0)),alg_add(exact(l),exact(r)))==h2,(l,r,v)
    ties.append(dict(edge=[i,j],left=l,right=r))
# The single other digit 3 is third in right stem 1231. Its inward
# prefix 213111111 and outward prefix 1 both have odd length; maximizing
# their continued fractions uses minimum remaining root tail.
def greedy_min(nodes):
    left=frozenset(nodes);seen={};w=''
    while (left,len(w)%2) not in seen:
        seen[left,len(w)%2]=len(w);v=defaultdict(set)
        for i in left:
            for d,j in out[i]:v[d].add(j)
        d=(max if len(w)%2==0 else min)(v);w+=d;left=frozenset(v[d])
    i=seen[left,len(w)%2];return w[:i],w[i:]
left=greedy_min([0]);right=greedy_min([1]);fixed3=3+enclosure(('213111111'+left[0],left[1]))[1]+enclosure(('1'+right[0],right[1]))[1]
assert fixed3<lo
normal={(i,d):j for i,d,j in edges};twos=[i for i in live if states[i][0]==16 and normal.get((i,'2'))==i];assert twos
reach=set(twos);steps=0
while reach!=live:
    reach|={i for i,d,j in edges if j in reach};steps+=1;assert steps<30
print(json.dumps(dict(states=len(states),live=len(live),edges=len(edges),height_candidates=len(all0),ties=ties,next_upper=str(max(non_ties)),fixed_upper=str(fixed3),max_pad=steps,twos=twos,H3=list(map(str,h2))),indent=2))
