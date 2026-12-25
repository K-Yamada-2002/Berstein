#!/usr/bin/env python3
"""Independent Möbius relation, suffix strings, boundary policy and SCC audit."""
from fractions import Fraction as F
from functools import lru_cache
from collections import deque
from pathlib import Path
import sys,json
J=(F(5,19),F(19,24))
def norm(q):
    return q if next(x for x in q if x)>0 else tuple(-x for x in q)
def advance(q,k,left):
    a,b,c,d=q
    return norm((b,a+k*b,d,c+k*d) if left else (c-k*a,d-k*b,a,b))
@lru_cache(maxsize=None)
def corner(q):
    a,b,c,d=q
    # Clockwise, beginning at the opposite corner to the first checker.
    pts=((J[1],J[1]),(J[1],J[0]),(J[0],J[0]),(J[0],J[1]))
    v=[(c*x+d)*y-(a*x+b) for x,y in pts]
    if min(v)>0 or max(v)<0:return None,min(map(abs,v))
    for i,t in enumerate(v):
        if t==0:return pts[i],None
    for i,t in enumerate(v):
        j=(i+1)%4
        if t*v[j]<0:
            # exact zero interpolation on a constant-coordinate edge
            p=tuple((t*y-v[j]*x)/(t-v[j]) for x,y in zip(pts[i],pts[j]))
            x,y=p
            assert (c*x+d)*y==(a*x+b)
            return p,None
    raise AssertionError
def run(s,bans):
    n=s.denominator;p=s.numerator
    root=norm((-n,p,0,n));P={''}|{w[:i]for w in bans for i in range(1,len(w))}
    B=set(bans)
    @lru_cache(maxsize=None)
    def step(w,k):
        z=w+k
        if any(z[i:] in B for i in range(len(z))):return None
        return next(z[i:] for i in range(len(z)+1)if z[i:]in P)
    if corner(root)[0] is None:return dict(s=str(s),empty=True)
    todo=[(root,'','')];idx={todo[0]:0};edges=[];failed=[]
    for q,l,r in todo:
        a,b,c,d=q;assert abs(a*d-b*c)==n*n
        assert all(abs(x)<=n*k for x,k in zip((c,a,d,b),(32,48,48,64)))
        x,y=corner(q)[0];left=abs(c*x+d)<n
        row=[];bad=[]
        for k in '123':
            z=step(l if left else r,k)
            if z is None:continue
            v=advance(q,int(k),left);P0,m=corner(v)
            if P0 is None:bad.append((int(k)+1,m));continue
            w=(v,z,r)if left else(v,l,z)
            if w not in idx:idx[w]=len(todo);todo.append(w)
            row.append((idx[w],left,k))
        edges.append(row);failed.append(bad)
        if len(todo)>1000000:raise RuntimeError("practical budget")
    N=len(todo);pred=[[]for _ in todo];deg=[len(e)for e in edges]
    for i,e in enumerate(edges):
        for j,l,k in e:pred[j].append((i,int(k)+1))
    Q=deque(i for i,d in enumerate(deg)if not d);live=[True]*N
    R=[max((F(k)/m for k,m in r),default=F(0))for r in failed]
    while Q:
        j=Q.popleft();live[j]=False
        for i,k in pred[j]:
            R[i]=max(R[i],k*R[j]);deg[i]-=1
            if not deg[i]:Q.append(i)
    if not live[0]:
        return dict(s=str(s),bans=len(B),reached=N,live=0,empty=True,uniform_residual_lower=str(1/(n*(1+J[1])**2*R[0]))if R[0]else 'arm product empty')
    # SCCs via independent iterative Kosaraju
    seen=set();order=[]
    for i in range(N):
        if not live[i] or i in seen:continue
        seen.add(i);st=[(i,0)]
        while st:
            v,k=st[-1]
            if k==len(edges[v]):
                order.append(v);st.pop();continue
            st[-1]=(v,k+1);w=edges[v][k][0]
            if live[w] and w not in seen:
                seen.add(w);st.append((w,0))
    comp=[-1]*N;comps=[]
    for i in reversed(order):
        if comp[i]>=0:continue
        cid=len(comps);q=[i];comp[i]=cid
        for j in q:
            for k,_ in pred[j]:
                if live[k] and comp[k]<0:
                    comp[k]=cid;q.append(k)
        comps.append(q)
    branch=[i for i in range(N)if live[i]and sum(comp[j]==comp[i]for j,_,_ in edges[i])>1]
    recurrent=[q for q in comps if len(q)>1 or any(j==q[0]for j,l,k in edges[q[0]])]
    # Exact eventual periodic witness, using a BFS access path and cycle.
    target=recurrent[0][0]
    def path(a,b,allowed):
        pred0={a:None};q=[a]
        for v in q:
            if v==b:break
            for j,left,k in edges[v]:
                if allowed(j) and j not in pred0:
                    pred0[j]=(v,left,k);q.append(j)
        assert b in pred0
        rev=[]
        while b!=a:
            b,left,k=pred0[b];rev.append((left,k))
        return rev[::-1]
    access=path(0,target,lambda j:live[j])
    j,left,k=next(e for e in edges[target]if comp[e[0]]==comp[target])
    cycle=[(left,k)]+path(j,target,lambda j:comp[j]==comp[target])
    def words(t):return [''.join(k for a,k in t if a==b)for b in (True,False)]
    u,v=words(access);a,b=words(cycle);assert a and b
    K=F(max([n]+[max(abs(q[0])+abs(q[2]),abs(q[2])+abs(q[3]))for (q,_,_),ok in zip(todo,live)if ok]),n)
    RR=max(R[i]for i,ok in enumerate(live)if ok);C=2*K*(J[1]-J[0])*n*(1+J[1])**2*RR
    return dict(s=str(s),bans=len(B),reached=N,live=sum(live),empty=False,components=len(comps),recurrent_components=len(recurrent),branch_vertices=len(branch),positive_dim=bool(branch),quadratic_witness=dict(stems=[u,v],returns=[a,b]),gradient_K=str(K),R=str(RR),proximity_C=str(C))
if __name__=='__main__':
    print(json.dumps(run(F(sys.argv[1]),Path(sys.argv[2]).read_text().split()),indent=2))
