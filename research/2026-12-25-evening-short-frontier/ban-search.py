"""Rank-free height screening: additional single state-aware words.
No row/closure verification. Use complete exact-max digit paths as necessary
witnesses: any extra word not occurring on them leaves at least one max.
"""
import sys, json
from pathlib import Path
from collections import defaultdict,deque
from fractions import Fraction as F
from math import isqrt
import importlib.util
p=Path('../guard22/research/2026-12-25-unranked-four-guard/check.py').resolve()
spec=importlib.util.spec_from_file_location('g',p);g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
adj=g.chart_data();nodes,edges=g.machine(adj)
out=defaultdict(list)
for i,d,j in edges:
    out[('R',i)].append((d,('R',j)));out[('L',j)].append((d,('L',i)))
for i,w,j in [(1,'11111131231',32),(32,'13213111111',1)]:
    cur=('L',i)
    for k,d in enumerate(w):
        nxt=('R',j) if k==len(w)-1 else ('S',i,k)
        out[cur].append((int(d),nxt));cur=nxt
alive=set(out)
while True:
    new={i for i in alive if any(j in alive for d,j in out[i])}
    if new==alive:break
    alive=new
def extreme(start):
    states=frozenset([start]);parity=0;seen={};word=[]
    while (states,parity)not in seen:
        seen[states,parity]=len(word)
        opts=[(d,j)for i in states for d,j in out[i] if j in alive]
        digit=(min if parity==0 else max)(d for d,j in opts)
        states=frozenset(j for d,j in opts if d==digit)
        word.append(digit);parity^=1
    k=seen[states,parity];return word[:k],word[k:]
def walk_periodic(start,prefix,cycle):
    # A labeled lasso realizing the extremal digit sequence. Keep all
    # possible finite-prefix destinations. In the product with cycle
    # phase, choose any reachable directed cycle.
    cur={start:[]}
    for d in prefix:
        nxt={}
        for i,path in sorted(cur.items()):
            for a,j in out[i]:
                if a==d and j in alive:nxt.setdefault(j,path+[(i,d,j)])
        cur=nxt
    for root,p in sorted(cur.items()):
        parent={};stack=[];on={};done=set()
        def dfs(x):
            if x in on:return x,stack[on[x]:].copy()
            if x in done:return None
            on[x]=len(stack);i,ph=x;d=cycle[ph]
            for a,j in out[i]:
                if a!=d or j not in alive:continue
                e=(i,d,j);stack.append(e)
                nxt=(j,(ph+1)%len(cycle));res=dfs(nxt)
                if res:
                    mark,cyc=res
                    if x==mark:return mark,cyc
                    return res
                stack.pop()
            on.pop(x,None);done.add(x)
            return None
        # DFS stack captures full path on success (including cycle).
        res=dfs((root,0))
        if res:
            mark,cyc=res;pre=stack[:-len(cyc)]
            assert pre+cyc==stack
            assert cyc[0][0]==cyc[-1][2]
            return p+pre,cyc
    raise AssertionError('no cycle')
def ordinary_events(path):
    # Forward L graph means reversed ordinary direction. A seed crosses
    # the central block and separates two arms; ignore synthetic seed edges.
    ev=[]
    for u,d,v in path:
        if u[0]==v[0]=='R': ev.append(('R',nodes[u[1]][2][-1],d,nodes[v[1]][2][-1]))
        elif u[0]==v[0]=='L':ev.append(('L',nodes[v[1]][2][-1],d,nodes[u[1]][2][-1]))
        else:ev.append(('S',-1,d,-1))
    return ev
def candidates_for_tie(src,dst):
    L=extreme(('L',src));R=extreme(('R',dst))
    lp,lc=walk_periodic(('L',src),*L);rp,rc=walk_periodic(('R',dst),*R)
    le=ordinary_events(lp+lc*(2+12//len(lc)))
    re=ordinary_events(rp+rc*(2+12//len(rc)))
    # Inward L path before seed reverses to join the central edge; if
    # it reaches a seed then the opposite outward arm is a separate path.
    initial=[]
    while le and le[0][0]=='L':initial.append(le.pop(0))
    combined=list(reversed(initial))+[('R',nodes[src][2][-1],3,nodes[dst][2][-1])]+re
    other=[x for x in le if x[0]=='R']
    def active_words(ev):
        ret=set()
        for k,(side,i,d,j) in enumerate(ev):
            if side=='S':continue
            w='';q=i
            for side0,i0,a,j0 in ev[k:k+12]:
                if i0!=q or not g.MASKS.get(i0,0)&(1<<a):break
                w+=str(a);q=j0
                ret.add((i,w))
        return ret
    return active_words(combined)|active_words(other),dict(L=L,R=R,lp=len(lp),lc=len(lc),rp=len(rp),rc=len(rc))
cert=json.load(open('../guard22/research/2026-12-25-unranked-four-guard/check.json'))
sets=[];meta=[]
for i,j in cert['ties']:
    s,m=candidates_for_tie(i,j);sets.append(s);meta.append(m)
cand=sorted(set.intersection(*sets),key=lambda t:(len(t[1]),t))
print('candidate count',len(cand),'path info',meta,flush=True)
# Only words hitting these two concrete witnesses can reduce the cap.
# Evaluate each selected additional word from scratch in a fresh graph.
# Use relaxed graph finite interval upper bound (not exact candidate claim).
def cap_for(extra,rounds=56):
    old=g.WORDS;g.WORDS=old+tuple(extra)
    ns,es=g.machine(adj);g.WORDS=old
    A=10**45
    out=defaultdict(list)
    for i,d,j in es:
        out[('R',i)].append((d,('R',j)));out[('L',j)].append((d,('L',i)))
    for i,w,j in [(1,'11111131231',32),(32,'13213111111',1)]:
        cur=('L',i)
        for k,d in enumerate(w):
            nxt=('R',j) if k==len(w)-1 else ('S',i,k)
            out[cur].append((int(d),nxt));cur=nxt
    live=set(out)
    while True:
        new={i for i in live if any(j in live for d,j in out[i])}
        if new==live:break
        live=new
    # ensure all root outward tails exist and no prohibited zero padding
    if not {('R',1),('R',32)}<=live:return None
    idx={s:k for k,s in enumerate(sorted(live))}
    ev=[(idx[i],d,idx[j])for i in idx for d,j in out[i] if j in idx]
    v=[(0,A)]*len(idx)
    for _ in range(rounds):
        nxt=[(A,0)]*len(idx)
        for i,d,j in ev:
            a,b=v[j];l,h=nxt[i]
            nxt[i]=(min(l,A*A//(d*A+b)),max(h,-(-A*A//(d*A+a))))
        v=nxt
    cap=max(3*A+v[idx[('L',i)]][1]+v[idx[('R',j)]][1]for i,d,j in es if d==3 and ('L',i) in live and ('R',j) in live)
    # fixed entry 3, odd prefixes, use outward interval both sides
    def prep(w,iv):
        a,b=iv
        for d in reversed(w):a,b=A*A//(int(d)*A+b),-(-A*A//(int(d)*A+a))
        return a,b
    fixed=3*A+prep('213111111',v[idx[('R',1)]])[1]+prep('1',v[idx[('R',32)]])[1]
    return {'upper':str(F(max(cap,fixed),A)), 'nodes':len(ns),'edges':len(es),'live':len(live)}
rows=[]
for i,w in cand:
    # length>=1 can involve removing base edges needed in padding; guard
    # only, filter padding separately before any use in a proof.
    r=cap_for([(i,w)])
    if r is not None:rows.append(dict(i=i,w=w,**r))
    if len(rows)%20==0: print('screened',len(rows),flush=True)
json.dump(dict(candidates=len(cand),witnesses=meta,results=rows),open('ban-search.json','w'),indent=2)
for n in range(1,13):
    rr=[r for r in rows if len(r['w'])==n]
    if rr:
        a=min(rr,key=lambda r:F(r['upper']));print(n,len(rr),a,flush=True)
