"""Exact rational enclosures for all unmarked positions in a one-mark shift."""
from fractions import Fraction as F
from functools import cache
import json,sys
from pathlib import Path
A='123'
def tables(bans,root=''):
    W={w[:k] for w in bans for k in range(len(w))}|{root[:k] for k in range(len(root)+1)}
    P=sorted((w for w in W if not any(z in w for z in bans)),key=lambda a:(-len(a),a))
    def state(w):return next(a for a in P if w.endswith(a))
    return P,state
def graph(B,L,R):
    LB=[b[::-1] for b in B];LR=L[::-1]
    P,ls=tables(LB,LR);Q,rs=tables(B)
    assert ls(LR).endswith(LR) and rs(R) in Q
    E=[]
    for sign,T,bs,f in [('L',P,LB,ls),('R',Q,B,rs)]:
        for s in T:
            for d in A:
                if not any((s+d).endswith(z) for z in bs):E.append(((sign,s),d,(sign,f(s+d)),False))
    for s in P:
        if s.endswith(LR):E.append((('L',s),'3',('F',0),True))
    q=''
    for i,a in enumerate(R):
        assert not any((q+a).endswith(z) for z in B)
        q=rs(q+a)
        E.append((('F',i),a,('F',i+1) if i+1<len(R) else ('R',q),False))
    assert any(e[3] for e in E)
    # The trim leaves exactly states on bi-infinite finite-graph paths.
    while True:
        ok={u for u,_,_,_ in E}&{v for _,_,v,_ in E}
        e=[(u,d,v,m)for u,d,v,m in E if u in ok and v in ok]
        if e==E:break
        E=e
    assert any(e[3] for e in E),'mark unreachable'
    return E
def endpoints(E,N):
    all_states=sorted({u for u,_,_,_ in E})
    before={u:{d:set()for d in A}for u in all_states}
    after={u:{d:set()for d in A}for u in all_states}
    for u,d,v,_ in E:
        after[u][d].add(v);before[v][d].add(u)
    def greedy(Q,s):
        seen={};w='';U=frozenset([s])
        while (U,len(w)%2)not in seen:
            seen[U,len(w)%2]=len(w)
            for d in A[::(-1 if len(w)%2 else 1)]:
                V=frozenset(v for u in U for v in Q[u][d])
                if V:U=V;w+=d;break
            else:raise RuntimeError('untrimmed dead end')
        k=seen[U,len(w)%2]
        return w[:k],w[k:]
    @cache
    def tail(a,b):
        assert b
        w=(a+b*(N//len(b)+2))[:N];l,u=F(1,4),F(4,5)
        for c in reversed(w):l,u=1/(int(c)+u),1/(int(c)+l)
        return l,u
    result=[]
    for u,d,v,mark in E:
        if d!='3' or mark:continue
        l,r=greedy(before,u),greedy(after,v)
        a,b=tail(*l);c,e=tail(*r)
        result.append(dict(edge=[u,d,v],left=l,right=r,lo=str(3+a+c),hi=str(3+b+e)))
    B=max(F(r['lo'])for r in result);H=max(F(r['hi'])for r in result)
    return dict(lower=str(B),upper=str(H),candidates=len(result),states=len(all_states),
        critical=[r for r in result if F(r['hi'])>=B],edges=E)
if __name__=='__main__':
    B=sys.argv[1].split(',');L,R=sys.argv[2].split('/')
    r=endpoints(graph(B,L,R),int(sys.argv[3])if len(sys.argv)>3 else 90)
    def dec(x,up=False,n=48):
        a=F(x);z,r=divmod(a.numerator*10**n,a.denominator)
        z+=bool(up and r);return f'{z//10**n}.{z%10**n:0{n}d}'
    r.update(bans=B,root=[L,R],dec=[dec(r['lower']),dec(r['upper'],True)])
    print(json.dumps(r,indent=2))
