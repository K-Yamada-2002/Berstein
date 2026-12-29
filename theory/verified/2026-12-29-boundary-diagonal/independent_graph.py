from fractions import Fraction as F
import json,sys
from pathlib import Path
from collections import deque
from itertools import product
B3=("1313","3131","21312")
B9=("121321","123121","131","21322","21323","22312","2313","3132","32312")
def graph(bans):
    S={w[:i] for w in bans for i in range(len(w))}
    E={}
    for u in S:
        E[u]={}
        for a in '123':
            v=u+a
            if any(v.endswith(w) for w in bans):continue
            E[u][a]=max((w for w in S if v.endswith(w)),key=len)
    while True:
        drop={u for u in E if not E[u] or not any(u in R.values() for R in E.values())}
        if not drop:break
        E={u:{a:v for a,v in R.items() if v not in drop} for u,R in E.items() if u not in drop}
    for u in E:
        seen={u}; q=[u]
        for v in q:
            for z in E[v].values():
                if z not in seen:seen.add(z);q.append(z)
        assert seen==set(E)
    assert any(E[u].get('1')==u for u in E)
    assert any(E[u].get('2')==u for u in E)
    return E
def maxword(E,start,n):
    s=set(start); out=''
    for i in range(n):
        a=(min if i%2==0 else max)(a for u in s for a in E[u])
        s={E[u][a] for u in s if a in E[u]}
        out+=a
    return out
def revgraph(E):
    R={u:{} for u in E}
    for u,row in E.items():
        for a,v in row.items():
            # reverse may not be deterministic: encode sets
            R[v].setdefault(a,set()).add(u)
    return R
def revmax(R,u,n):
    s={u};out=''
    for i in range(n):
        a=(min if i%2==0 else max)(a for u in s for a in R[u])
        s=set.union(*(R[u][a] for u in s if a in R[u]))
        out+=a
    return out
def range_cf(w):
    l,h=F(0),F(1)
    for a in reversed(w):l,h=1/(int(a)+h),1/(int(a)+l)
    return l,h
def geometry_check(E):
    here=Path(__file__).resolve().parent
    cfg=json.loads((here/"pinned/research/2026-12-28-projective/ordinary.json").read_text())
    labels=cfg["labels"]
    assert set(labels)==set(E)
    assert cfg["edges"]==[[labels.index(row[a]) if a in row else -1 for a in '123'] for row in (E[u] for u in labels)]
    assert cfg["unit"]==2**32
    R=revgraph(E)
    def extrema(table,u,reverse,low):
        S={u};w=''
        for j in range(100):
            a=(max if low==(j%2==0) else min)(a for v in S for a in table[v])
            w+=a
            if reverse:S=set.union(*(table[v][a] for v in S if a in table[v]))
            else:S={table[v][a] for v in S if a in table[v]}
        return range_cf(w)
    past={u:(extrema(R,u,True,True),extrema(R,u,True,False)) for u in labels}
    tail={u:(extrema(E,u,False,True),extrema(E,u,False,False)) for u in labels}
    sys.path.insert(0,str(here/"pinned/research/2026-12-28-boundary-fibers"))
    from bounds import one_step
    costs=one_step(11,50)
    for i,u in enumerate(labels):
        a,b,c,d=cfg["charts"][i]
        rho=F(cfg["radii"][i],cfg["unit"])
        def C(x):
            assert c*x+d>0
            return (a*x+b)/(c*x+d)
        assert a*d-b*c>0
        low=past[u][0][0];high=past[u][1][1]
        for x in (low,high):
            assert F(1,4)<x<F(4,5) and a-b*x>0
            k=abs((d*x-c)/(a-b*x))
            assert k<F(15,1000) and k<F(991,1000)*rho
        for end,sign in zip(tail[u],(-1,1)):
            for x in end:assert abs(C(x)-F(sign,2))<F(1,10**9)
        for digit,v in E[u].items():
            # Decreasing digit then increasing chart; use interior bounds of tails.
            x=tail[v][0][1];y=tail[v][1][0];k=int(digit)
            assert C(1/(k+x))-C(1/(k+y))>F(41,1000)
        for k in (1,2,3):
            assert F(costs[i][k-1],10**12)**50*(low+k)**11>=1
    print("independent greedy past/future enclosures: 10 charts and 30 cost factors checked")
def bounds():
    assert F(38,1000)/F(105,100)>F(32,1000)
    assert F(991,1000)*(1+F(505,1000)*F(15,1000)/F(984,1000))<1
    assert F(999990903961,10**12)/(1-F(53,10**7)*F(14,10))<1
def main():
    bounds()
    for B in (B3,B9):
        E=graph(B)
        print(B,len(E),sum(map(len,E.values())),sorted(u for u in E if E[u].get('1')==u),sorted(u for u in E if E[u].get('2')==u))
    # All nine bans contain 3. A full binary three-digit block system
    # has positive pressure at 1/2 by minimum derivative powers.
    assert all('3' in w for w in B9)
    total=F(0)
    for w in product((1,2),repeat=3):
        c,d=0,1
        for k in w:c,d=d,c+k*d
        total+=1/(d+F(4,5)*c)
    assert total>1
    print("binary pressure minimum-derivative sum at 1/2:",total,">1")
    E=graph(B3);R=revgraph(E);geometry_check(E)
    vals=[]
    for u,row in E.items():
        if '3' not in row:continue
        v=row['3']
        w,z=revmax(R,u,100),maxword(E,[v],100)
        l,h=map(sum,zip(range_cf(w),range_cf(z)))
        vals.append((3+l,3+h,u,w,z))
    ml=max(x[0] for x in vals); mh=max(x[1] for x in vals)
    # Show unique exact maximal periodic pair up to ties at 100 digits,
    # with all other candidates smaller than the common exact value.
    top=sorted((x for x in vals if x[1]>=ml),key=lambda x:x[2])
    for l,h,u,w,z in top:
        print("max candidate",repr(u),w[:32],z[:32])
        assert 53**2*l*l < 36*1495 < 53**2*h*h
    assert len(top)==2
    assert all(x[1] < ml for x in vals if x not in top)
    print("height bounds",float(ml),float(mh),"strictly contain 6sqrt(1495)/53")
    # Origins of periodic maximizing words: detect periods, then verify
    # periodicity with exact finite reachable-subset recurrence.
    for l,h,u,w,z in top:
        for side,word in enumerate((w,z)):
            for p in range(1,50):
                if all(word[i]==word[i%p] for i in range(len(word))):break
            else: raise AssertionError(word)
            print("period",side,word[:p])
            a,b,c,d=1,0,0,1
            for digit in map(int,word[:p]):a,b,c,d=b,a+digit*b,d,c+digit*d
            assert c==53 and (d-a)**2+4*b*c==36*1495
            assert (d-a)==(164 if word[:p]=="11131213" else 154)
            assert word[:p] in {"11131213","12131113"}
            s={u if side==0 else E[u]['3']}
            table=R if side==0 else E
            seen=set()
            for i in range(10000):
                key=(frozenset(s),i%2,i%p)
                if key in seen:break
                seen.add(key)
                a=(min if i%2==0 else max)(a for k in s for a in table[k])
                assert a==word[i%p]
                s=(set.union(*(table[k][a] for k in s if a in table[k])) if side==0 else {table[k][a] for k in s if a in table[k]})
            else:raise AssertionError
    assert 3*106==164+154  # sum of the two quadratic roots plus central 3
    print("exact maximum = 6 sqrt(1495)/53 (period matrices)")
if __name__=='__main__':main()
