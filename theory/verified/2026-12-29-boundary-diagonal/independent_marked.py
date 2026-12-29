"""Alternative finite verification of full marked arm projections.
Only shared computational input is candidate Chart (and exact reference
period words). Rebuild entrances, projected/inward graphs, greedy
bounds and determinization/minimization here.
"""
import json, sys
from fractions import Fraction as F
from math import gcd,lcm
from pathlib import Path
from collections import defaultdict, deque
from functools import lru_cache
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'pinned/research/2026-12-28-double-430'))
from common import chart,A41,A43, RULES, g
J=(F(2637,10000),F(3957,5000))
def cf(w,domain=J):
    lo,hi=domain
    for a in reversed(w):
        lo,hi=1/(int(a)+hi),1/(int(a)+lo)
    return lo,hi
def window(w,j):
    lo,hi=cf(w[:j][::-1]);l,h=cf(w[j+1:])
    return int(w[j])+lo+l,int(w[j])+hi+h
def trim_sinks(edges):
    live=set(edges)
    while True:
        nxt={u for u in live if any(v in live for a,s,v in edges[u])}
        if nxt==live:return live
        live=nxt
def rev(E):
    R={u:[] for u in E}
    for u,edges in E.items():
        for a,s,v in edges:
            R[v].append((a,s,u))
    return R
def reach(E,u):
    seen={u};todo=[u]
    for v in todo:
        for a,s,w in E[v]:
            if w not in seen:seen.add(w);todo.append(w)
    return seen
def audit_chart(t,q):
    # Validate completeness of the supplied vertex list and every
    # legal transition independently; the candidate schedule may pick
    # either side, but no digit on that side is omitted.
    rules=g.FULL if q==F(41,10) else RULES
    assert t.rules==rules and rules=={w[::-1] for w in rules}
    assert all(J[0]<=cf(a)[0]<cf(a)[1]<=J[1] for a in '123')
    assert all(max(window(w,j)[0] for j,a in enumerate(w) if a=='3')>q for w in rules)
    S={w[:i] for w in rules for i in range(len(w))}
    E={}
    for u in S:
        E[u]={}
        for a in '123':
            v=u+a
            if any(w in v for w in rules):continue
            E[u][a]=max((w for w in S if v.endswith(w)),key=len)
    while True:
        dead={u for u,row in E.items() if not row}
        if not dead:break
        E={u:{a:v for a,v in row.items() if v not in dead} for u,row in E.items() if u not in dead}
    assert E==t.trans
    def extreme(u,low):
        w=''
        for j in range(48):
            a=(max if low==(j%2==0) else min)(E[u])
            w+=a;u=E[u][a]
        return cf(w)[0 if low else 1]
    bounds={u:(extreme(u,True),extreme(u,False)) for u in E}
    assert bounds==g.tail_ranges(t.rules)[1]
    def normalize(m):
        a,b,c,d=m
        assert gcd(*m)==1 and abs(a*d-b*c)==100
        return m if next(x for x in m if x)>0 else tuple(-x for x in m)
    def meet(p,q,m):
        a,b,c,d=m
        vals=[c*x*y-a*x+d*y-b for x in bounds[p] for y in bounds[q]]
        return min(vals)<=0<=max(vals)
    def schedule(p,q,m):
        # Independently isolate all possible X using the endpoints where
        # a corner of its vertical segment vanishes.
        a,b,c,d=m
        l,h=bounds[p]; Y=bounds[q]
        cuts={l,h}
        for y in Y:
            A=c*y-a; B=d*y-b
            if A and l<-B/A<h:cuts.add(-B/A)
        C=sorted(cuts)
        def valid(x):return (c*x*Y[0]-a*x+d*Y[0]-b)*(c*x*Y[1]-a*x+d*Y[1]-b)<=0
        xs=[x for x in C if valid(x)]
        for x,y in zip(C,C[1:]):
            if valid((x+y)/2):xs.extend([x,y])
        assert bool(xs)==meet(p,q,m)
        if not xs:return None
        x=(min(xs)+max(xs))/2
        return (c*x+d)**2<=100
    def moves(p,q,m,s):
        a,b,c,d=m
        if s: # M F_digit
            for digit,v in E[p].items():
                k=int(digit)
                yield digit,1,(v,q,normalize((b,a+k*b,d,c+k*d)))
        else: # adj(F_digit) M
            for digit,v in E[q].items():
                k=int(digit)
                yield digit,0,(p,v,normalize((k*a-c,k*b-d,-a,-b)))
    raw={}
    assert t.vertices[0]==('','',normalize((-10,int((q-3)*10),0,10)))
    assert len(t.ids)==len(t.vertices) and all(t.ids[v]==i for i,v in enumerate(t.vertices))
    for i,(p,q,m) in enumerate(t.vertices):
        side=schedule(p,q,m)
        assert side is not None
        row=[]
        for a,s,v in moves(p,q,m,side):
            if not meet(*v):continue
            assert v in t.ids
            row.append((a,s,t.ids[v]))
        raw[i]=row
    assert reach(raw,0)==set(raw)
    live=trim_sinks(raw)
    assert set(t.live)==live
    for i in live:
        assert set(t.live[i])=={(a,s,j) for a,s,j in raw[i] if j in live}
    return len(raw),sum(map(len,raw.values()))

def topo_core(t):
    E=t.live
    assert 0 in E and set(E)==trim_sinks(E)
    assert set(E)==reach(E,0)
    R=rev(E); core=trim_sinks(R)
    assert core==set(t.fwd)
    for u in core:
        assert set(t.fwd[u])=={(a,s,v) for a,s,v in E[u] if v in core}
    p=next(iter(core))
    # The bi-infinite vertices form one suffix-closed strongly connected set.
    assert reach(E,p)==core
    Rc=rev(t.fwd)
    assert reach(Rc,p)==core
    for flag in (0,1):
        assert not trim_sinks({u:[e for e in R if e[1]==flag] for u,R in t.fwd.items()})
    return core
def entrances(t,q,core):
    size=14 if q==F(41,10) else 10
    todo=[(0,'','')]; out=[]; dropped=0
    for i,u,v in todo:
        assert max(len(u),len(v))<=30
        if i in core and min(len(u),len(v))>=size:
            w=v[::-1]+'3'+u
            if any(window(w,j)[0]>q for j,a in enumerate(w) if a=='3' and j!=len(v)):
                dropped+=1
            else:out.append((i,u,v))
            continue
        for a,s,j in t.live[i]:
            # Pair graph flag1 designates first arm (p); orientation chosen arbitrarily
            # as our two projections both included and reflected factor lists.
            if s:todo.append((j,u+a,v))
            else:todo.append((j,u,v+a))
    return out,dropped
def projections(t,ent):
    # Each state is a tagged tuple. Silent edges have flag0.
    root=('root',)
    E={root:[]}
    for side in (0,1):
        for i,row in t.fwd.items():
            E[('core',side,i)]=[(a,int(s==side),('core',side,j)) for a,s,j in row]
        for k,(i,u,v) in enumerate(ent):
            # entrance tuple u first arm=flag1, v second arm=flag0
            w=u if side==1 else v
            dest=('core',side,i)
            for z in range(len(w)-1,0,-1):
                node=('prefix',side,k,z)
                E[node]=[(w[z],1,dest)]
                dest=node
            E[root].append((w[0],1,dest))
    R=rev(E)
    R[root]=[('3',1,('opposite',root))]
    R.update({('opposite',u):[(a,s,('opposite',v)) for a,s,v in row] for u,row in E.items()})
    return E,R,root
def methods(E):
    @lru_cache(None)
    def closure(node):
        seen={node};todo=[node]
        for u in todo:
            for a,s,v in E[u]:
                if not s and v not in seen:seen.add(v);todo.append(v)
        return frozenset(seen)
    @lru_cache(None)
    def nextdigits(states):
        out=defaultdict(set)
        for u in set.union(*(set(closure(v)) for v in states)):
            for a,s,v in E[u]:
                if s:out[a].add(v)
        return {a:frozenset(v) for a,v in out.items()}
    def greedy(start,root=None):
        states=frozenset([start]);seen={};out='';visits=[];even=True
        while (states,even) not in seen:
            assert len(out)<800
            seen[states,even]=len(out)
            if root is not None and root in states:visits.append(len(out))
            nxt=nextdigits(states)
            a=(min if even else max)(nxt)
            out+=a;states=nxt[a];even=not even
        h=seen[states,even]
        return (out[:h],out[h:]),visits
    return nextdigits,greedy
def unroll(z,n):
    u,v=z
    return (u+v*((n+len(v)-1)//len(v)))[:n]
def equal(z,w):
    n=max(len(z[0]),len(w[0]))+lcm(len(z[1]),len(w[1]))
    return unroll(z,n)==unroll(w,n)
def same_pair(p,q):
    return all(equal(z,w) for z,w in zip(p,q)) or all(equal(z,w) for z,w in zip(p,q[::-1]))
def check_caps(E,R,root,critical,q):
    _,out=methods(E);_,inside=methods(R)
    cap=F("4.0990652") if q==F(41,10) else F("4.2999")
    def level(pair):
        f0,f1=[cf(unroll(z,150),(F(0),F(1))) for z in pair]
        return 3+f0[0]+f1[0],3+f0[1]+f1[1]
    lo,hi=level(critical)
    assert cap<lo<hi<q
    hits=[];count=0
    for u,row in E.items():
        for a,s,v in row:
            if a!='3' or not s:continue
            count+=1
            g0,visits=inside(u,root);g1,_=out(v)
            if level((g0,g1))[1]<cap:continue
            assert same_pair((g0,g1),critical) and not visits
            hits.append((u,v))
    assert count==(823 if q==F(41,10) else 1739) and len(hits)==4
    assert {u[1] for u,v in hits}=={0,1}
    return dict(threes=count,exceptional=len(hits),cap=str(cap))
def determinize(E,root):
    nxt,_=methods(E)
    todo=[frozenset([root])]; ids={todo[0]:0}; rows=[]
    for s in todo:
        row=[]; choices=nxt(s)
        for a in '123':
            if a not in choices:row.append(-1);continue
            v=choices[a]
            if v not in ids:ids[v]=len(todo);todo.append(v)
            row.append(ids[v])
        assert any(x>=0 for x in row)
        rows.append(row)
    # Hopcroft refinement on complete automaton with reject sink.
    n=len(rows)
    complete=[[j if j>=0 else n for j in row] for row in rows]+[[n]*3]
    inverse=[defaultdict(set) for _ in '123']
    for u,row in enumerate(complete):
        for a,v in enumerate(row):inverse[a][v].add(u)
    blocks={frozenset(range(n)),frozenset([n])}
    pending={frozenset([n])}
    while pending:
        S=pending.pop()
        for a in range(3):
            pre=set().union(*(inverse[a][v] for v in S))
            for B in list(blocks):
                X=B&pre;Y=B-pre
                if not X or not Y:continue
                blocks.remove(B);blocks.update([frozenset(X),frozenset(Y)])
                if B in pending:pending.remove(B);pending.update([frozenset(X),frozenset(Y)])
                else:pending.add(frozenset(X if len(X)<=len(Y) else Y))
    blocks=sorted((B for B in blocks if n not in B),key=min)
    ids={u:k for k,B in enumerate(blocks) for u in B}
    minrows=[]
    for B in blocks:
        rs={tuple(ids.get(v,-1) for v in complete[u]) for u in B}
        assert len(rs)==1
        minrows.append(rs.pop())
    # Independently find unique recurrent core by deleting indegree-zero
    # vertices (all states have nonzero outdegree).
    live=set(range(len(minrows)));depth=0
    while True:
        nxt={v for u in live for v in minrows[u] if v>=0}
        if nxt==live:break
        assert nxt<live
        live=nxt;depth+=1
    adj={u:[(str(a),1,v) for a,v in enumerate(minrows[u]) if v>=0] for u in live}
    p=min(live);assert reach(adj,p)==live and reach(rev(adj),p)==live
    dist={p:0}; queue=[p]
    for u in queue:
        for a,s,v in adj[u]:
            if v not in dist:dist[v]=dist[u]+1;queue.append(v)
    period=gcd(*(1+dist[u]-dist[v] for u,row in adj.items() for a,s,v in row))
    assert period==1
    ids={u:k for k,u in enumerate(sorted(live))}
    core_rows=[[ids.get(v,-1) for v in minrows[u]] for u in sorted(live)]
    return dict(subsets=n,classes=len(blocks),core=len(live),depth=depth,
                edges=sum(map(len,adj.values())),period=period),core_rows
def main():
    ans={}
    for q,A in ((F(41,10),A41),(F(43,10),A43)):
        t=chart(q,marked=True); raw_vertices,raw_edges=audit_chart(t,q);core=topo_core(t)
        ent,drop=entrances(t,q,core)
        assert (len(ent),drop)==((202,4) if q==F(41,10) else (38,14))
        E,R,root=projections(t,ent)
        # Exact independent silence-cycle test.
        assert not trim_sinks({u:[(a,s,v) for a,s,v in row if not s] for u,row in E.items()})
        assert not trim_sinks({u:[(a,s,v) for a,s,v in row if not s] for u,row in R.items()})
        caps=check_caps(E,R,root,A,q)
        D,rows=determinize(E,root)
        expected=(919,145,144,1,199,1) if q==F(41,10) else (2426,436,434,2,675,1)
        assert tuple(D.values())==expected
        binary=trim_sinks({u:[e for e in row if e[0]!='3'] for u,row in t.fwd.items()})
        assert len(binary)==(387 if q==F(41,10) else 1459)
        # Broad independent pressure bounds sufficient for mobility and
        # measure-zero mixed families. This tests the reconstructed core
        # directly, not just the previously adopted pressure automaton.
        sys.path.insert(0,str(HERE/'pinned/research/2026-12-28-rational-variation'))
        from polynomial import test
        dl,du=(F(24,100),F(25,100)) if q==F(41,10) else (F(31,100),F(32,100))
        pressure=[test(rows,dl,1,12,220),test(rows,du,-1,12,220)]
        ans[str(q)]=dict(pressure=pressure,raw_vertices=raw_vertices,raw_edges=raw_edges,entries=len(ent),rejected=drop,projected_vertices=len(E),binary=len(binary),**caps,**D)
    print(json.dumps(ans,indent=2,sort_keys=True))
if __name__=='__main__':main()
