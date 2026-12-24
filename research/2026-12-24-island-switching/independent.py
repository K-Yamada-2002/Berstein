"""Literal-suffix independent audit, fixed-point integer outer intervals.
No minimized automaton, primary greedy enclosure, or prior switch code imported.
"""
from pathlib import Path
from fractions import Fraction as F
from collections import deque,defaultdict
from math import isqrt
import json
ABC=(1,2,3);Q=10**24
cfg=json.loads(Path(__file__).with_name('low-cap.json').read_text())
A=tuple(cfg['results'][0]['bans']);B=tuple(cfg['results'][1]['bans'])
target=F(cfg['cap']);E=json.loads(Path(__file__).with_name('safe-envelope-11-sym.json').read_text())['bans']
def digits(w):return tuple(map(int,w))
def raw(K,bans):
    bs=[tuple(map(digits,x))for x in bans];lens=[max(map(len,x))-1 for x in bs]
    starts=[(i,(),0)for i in range(len(bs))];todo=deque(starts);seen=set(starts);G={}
    while todo:
        v=todo.popleft();i,p,c=v;out=[]
        for d in ABC:
            q=p+(d,)
            if any(q[-len(w):]==w for w in bs[i]):continue
            t=min(K,c+1)if d==2 else 0;opts={(i,q[-lens[i]:],t)}
            if len(bs)==2 and t==K:opts.add((1-i,(2,)*min(K,lens[1-i]),t))
            for u in opts:
                out.append((d,u))
                if u not in seen:seen.add(u);todo.append(u)
        G[v]=out
    V=set(G)
    while True:
        inc=set();out=set()
        for v in V:
            for d,u in G[v]:
                if u in V:inc.add(u);out.add(v)
        U=inc&out
        if U==V:break
        V=U
    assert V
    vv=sorted(V);ix={v:i for i,v in enumerate(vv)}
    H=[[(d,ix[u])for d,u in G[v]if u in V]for v in vv]
    R=[[]for v in vv]
    for i,s in enumerate(H):
        for d,j in s:R[j].append((d,i))
    return H,R,vv
def tail(G,n=64):
    x=[(0,Q,0,Q)]*len(G)
    for _ in range(n):
        y=[]
        for edges in G:
            v=[(Q*Q//(d*Q+x[j][3]),-(-Q*Q//(d*Q+x[j][2])),Q*Q//(d*Q+x[j][1]),-(-Q*Q//(d*Q+x[j][0])))for d,j in edges]
            y.append((min(z[0]for z in v),min(z[1]for z in v),max(z[2]for z in v),max(z[3]for z in v)))
        x=y
    return x
def mat(w):
    a,b,c,d=1,0,0,1
    for n in w:a,b,c,d=b,a+n*b,d,c+n*d
    return a,b,c,d
def extremal(G,i):
    S=frozenset([i]);p=0;history={};w=[]
    while (S,p)not in history:
        history[S,p]=len(w)
        aset=[d for v in S for d,j in G[v]]
        d=min(aset)if p==0 else max(aset)
        S=frozenset(j for v in S for a,j in G[v]if a==d)
        w.append(d);p^=1;assert len(w)<10000
    k=history[S,p];return w[:k],w[k:]
def exact(prefix,period):
    a,b,c,d=mat(period);disc=(a-d)**2+4*b*c
    assert c>0
    k=isqrt(disc//10);assert 10*k*k==disc,(disc,period)
    x,y=F(a-d,2*c),F(k,2*c)
    a,b,c,d=mat(prefix)
    X,Y=a*x+b,a*y
    U,V=c*x+d,c*y
    den=U*U-10*V*V;assert den
    return (X*U-10*Y*V)/den,(Y*U-X*V)/den
def inspect(K,bans,sharp=False):
    G,R,labels=raw(K,bans)
    C=tail(R);D=tail(G);lo=hi=0
    rootlo=(80*Q-isqrt(10*Q*Q)-1)//18
    root_candidates=[];edges=0
    for i,es in enumerate(G):
        for d,j in es:
            if d!=3:continue
            edges+=1
            l=3*Q+C[i][2]+D[j][2];h=3*Q+C[i][3]+D[j][3]
            lo=max(lo,l);hi=max(hi,h)
            if sharp and h>=rootlo:root_candidates.append((i,j))
    if sharp:
        assert root_candidates
        result=[]
        for i,j in root_candidates:
            p,u=extremal(R,i);q,v=extremal(G,j)
            l=exact(p,u);r=exact(q,v)
            val=(3+l[0]+r[0],l[1]+r[1]);assert val==(F(40,9),F(-1,18)),val
            result.append(dict(left=[''.join(map(str,p)),''.join(map(str,u))],right=[''.join(map(str,q)),''.join(map(str,v))],coeff=list(map(str,val))))
    else:result=[]
    return dict(K=K,states=len(G),central3_edges=edges,bounds=[str(F(lo,Q)),str(F(hi,Q))],safe=F(hi,Q)<target,unsafe=F(lo,Q)>target,sharp=sharp,candidates=len(result),winning_types=sorted(set(json.dumps(x,sort_keys=True)for x in result)))
def occurs(G,w):
    S=set(range(len(G)))
    for d in digits(w):
        S={j for i in S for a,j in G[i]if a==d}
        if not S:return False
    return bool(S)
def main():
    if "--envelope-only" not in __import__("sys").argv:
        for K in (1,2):
            print(json.dumps(dict(kind='switch',**inspect(K,[A,B],False))),flush=True)
    if "--switch-only" in __import__("sys").argv:return
    assert sorted(E)==sorted(w[::-1]for w in E)
    G1,_,_=raw(0,[A]);G2,_,_=raw(0,[B])
    assert all(not occurs(G1,w)and not occurs(G2,w)for w in E)
    witness='111311132212311131112'
    assert not occurs(G1,witness)and not occurs(G2,witness)
    del G1,G2
    G,_,_=raw(0,[E]);assert occurs(G,witness);del G
    print(json.dumps(dict(kind='SFT11',bans=sorted(E),contains_both_by_raw_absence=True,strict_witness=witness,**inspect(0,[E],True))),flush=True)
if __name__=='__main__':main()
