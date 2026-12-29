"""Rank-one quadratic forms, two exact returns and all ordinary seams."""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from math import gcd
import json
import sys

if not __debug__:
    raise SystemExit("Enable assertions")
HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-29-tangencies"))
from contact import (A41, A43, F, Q41, Q43, M, g, chart, entrances,
                     interval, LEFT, RIGHT)

spec = spec_from_file_location("steep",HERE.parent/"2026-12-28-steep"/"check.py")
st = module_from_spec(spec)
spec.loader.exec_module(st)
sys.path.insert(0,str(HERE.parent/"2026-12-28-rational-variation"))
from polynomial import test as polynomial_test
Q7 = F(31,7)
REPLACE = (-1,1,0,1)
MARK = F(1,50000)
JOIN = "12112"
START = "1221121111131","121111121122113"
LOOP = "322122113"


def complement(w):
    if w[:2] == "11":
        z = "2"+w[2:]
    elif w[:2] == "12":
        z = "3"+w[2:]
    else:
        assert w[0] == "2"
        z = "11"+w[1:]
    assert g.matrix(z)==g.mul(REPLACE,g.matrix(w))
    return z


def residual(a,b,q):
    z = g.matrix(complement(b))
    p,n = (q-4).as_integer_ratio()
    t = g.mul(g.inv(z),g.mul((n,-p,0,n),g.matrix(a)))
    return tuple(g.det(z)*k for k in t)


def symbol(q,a,b,u):
    # Ordinary block before adding the free digit.
    z = complement(b)
    w = a+u+z[::-1]
    v = a+u+b[::-1]
    h,i,j,d = g.matrix(w)
    assert abs(h*d-i*j)==1
    r = 4+F(i-j,d)
    c1,d1 = g.matrix(b)[2:]
    if q in (Q41,Q43):
        assert residual(a,b,q)==M
        assert u==JOIN and g.mul(M,g.matrix(u))==(21,53,73,189)
        assert d*10==21*(c1+3*d1)**2
        assert (c1+3*d1)%10==0
        m = (c1+3*d1)//10
        assert d==210*m*m
        assert r==q+F((-1)**len(b),105*m*m)
    else:
        assert q==Q7 and u=="2"
        h0 = residual(a,b,q)
        assert h0==(-21,16,7,-3)
        assert g.mul(h0,g.matrix(u))==(16,11,-3,1)
        assert d*7==(4*c1+d1)**2
        assert (4*c1+d1)%7==0
        m = (4*c1+d1)//7
        assert d==7*m*m
        assert r==q-F(2*(-1)**len(b),d)
    # Test the shift identity projectively for both separators.
    for digit in "12":
        t = (F(1),4-r,0,F(1))
        assert g.mul(t,g.matrix(w+digit))==g.mul(g.matrix(w[::-1]+digit),t)
    return dict(a=a,b=b,ordinary=w,marked=v,m=m,D=d,value=str(r))


def binary():
    assert LEFT=="12221" and RIGHT=="21122"
    for u,v in [(LEFT,RIGHT),("2211221","1122122")]:
        assert g.mul(g.matrix(u),M)==g.mul(M,g.matrix(v))
    assert g.matrix("1112")== (2,5,3,8) and g.matrix("2111")== (2,3,5,8)
    result={}
    for q,a,b in [(Q41,"12122","21221"),(Q43,"12111111122","112132221")]:
        assert g.matrix(LEFT)==(12,17,17,24)
        assert all(st.height(w,i)[1]<F("4.14")
                   for w in (b,complement(b)) for i,x in enumerate(w) if x=="3")
        assert set(a+JOIN)<=set("12")
        examples = [symbol(q,a+RIGHT*j,b+LEFT*j,JOIN) for j in range(4)]
        m = [t["m"] for t in examples]
        assert m[:2]==([10,360] if q==Q41 else [182,6556])
        assert all(l==36*k+h for h,k,l in zip(m,m[1:],m[2:]))
        result[str(q)] = examples
    return result


@lru_cache(None)
def upper(w):
    return st.hull(w,3)[1]


def ceiling(q):
    # Margin for ordinary joins. At the mark use the earlier mixed bound.
    t = chart(q,marked=True)
    all_entries,_ = entrances(t,q)
    entries = [(i,v) for i,v in all_entries if v[0].startswith("12")]
    assert len(entries)*2==len(all_entries)==(202 if q==Q41 else 38)
    assert all(sorted(w[:2] for w in v)==
               (["12","21"] if q==Q41 else ["11","12"]) for _,v in all_entries)
    cap = interval(A41 if q==Q41 else A43)[1]
    out = []
    for side in (0,1):
        for k in "12":
            queue=[(i,p[side]) for i,p in entries]
            worst,far = F(4),cap
            lengths=Counter()
            for i,w in queue:
                z = complement(w) if side else w
                # The changes in the digits at the seam end by the start
                # of this common suffix. Both inner tails there lie in J.
                v = z[2:] if not side or q==Q41 else z[1:]
                assert w.endswith(v)
                a,b = st.hull(v[::-1],3)
                future = cap+2*(b-a)
                visible = max([F(4)]+[3+upper(z[:j][::-1]+k)+upper(z[j+1:])
                                      for j,c in enumerate(z) if c=="3"])
                if max(visible,future)<q-MARK:
                    worst=max(worst,visible)
                    far=max(far,future)
                    lengths[len(w)]+=1
                else:
                    assert len(w)<30 and len(queue)<1000
                    more=sorted(set(g.expand(t.fwd,{i},side)))
                    assert more
                    queue.extend((j,w+d) for d,j in more)
            assert max(worst,far)+F(1,2**45)<q-MARK
            out.append(dict(side=side,separator=k,visits=len(queue),
                            leaves=sorted(lengths.items()),visible=str(worst),later=str(far)))
    assert [v["visits"] for v in out]==([160,160,166,166] if q==Q41 else [41,41,43,43])
    return dict(oriented=len(entries),bounds=out)

def directed(graph,machine,prefix):
    start=tuple(w[:8] for w in START)
    paths={0:start}
    todo=[0]

    def state(a,b):
        h=residual(a,b,Q7)
        assert abs(g.det(h))==49
        sign=1 if next(k for k in h if k)>0 else -1
        return tuple(k*sign for k in h),machine.follow(a),machine.follow(b)

    for i in todo:
        for j,h,k in graph[i]:
            a,b=paths[i]
            v=(a,b+k) if h else (a+k,b)
            if j not in paths:
                paths[j]=v
                todo.append(j)
            else:
                assert state(*v)==state(*paths[j])
    assert len(paths)==len(graph)==1193
    assert paths[201]==START
    assert [prefix[v] for v in state(*START)[1:]]==["31","13"]
    return start


def project(graph):
    # A run on the first word, then one digit of the second.
    raw={i:[(d,s,j) for j,s,d in row] for i,row in enumerate(graph)}
    runs=[g.runs(raw,h) for h in (0,1)]
    assert runs==[3,3]
    states=[frozenset((201,))]
    ids={states[0]:0}
    rows=[]
    for z in states:
        by_digit=[set() for _ in range(3)]
        for k,j in g.expand(raw,z,1):
            by_digit[int(k)-1].add(j)
        row=[]
        for d,a in enumerate(map(frozenset,by_digit),1):
            if not a:
                continue
            if a not in ids:
                ids[a]=len(states)
                states.append(a)
            row.append((ids[a],0,str(d)))
        rows.append(row)
        assert row and len(rows)<=624
    assert len(rows)==624 and sum(map(len,rows))==1280
    rev=[[] for _ in rows]
    for i,row in enumerate(rows):
        for j,_,d in row:
            rev[j].append(i)
    todo=[0]
    dist={0:0}
    period=0
    for i in todo:
        for j in rev[i]:
            if j not in dist:
                dist[j]=dist[i]+1
                todo.append(j)
            period=gcd(period,dist[i]+1-dist[j])
    assert len(todo)==624 and period==1

    def lift(w):
        pairs={201:""}
        for k in w:
            seen=list(pairs)
            out={}
            for i in seen:
                for j,h,d in graph[i]:
                    if h==0 and j not in pairs:
                        pairs[j]=pairs[i]+d
                        seen.append(j)
                    if h and d==k:
                        out[j]=pairs[i]
            pairs=out
        assert set(pairs)=={201}
        return pairs[201]

    data={}
    for u in ("312113",LOOP):
        assert st.J[3][0] < g.act(g.matrix(u[2:]),F(4)) < st.J[3][1]
        v=lift(u)
        assert len(v)%2==len(u)%2
        data[u]=v
    check=st.pressure(rows,24,F(128,125),False,3)
    assert check["vertices"]==1315 and check["steps"]==41
    digit_rows=[[-1]*3 for _ in rows]
    for k,row in enumerate(rows):
        for j,_,d in row:
            assert digit_rows[k][int(d)-1]==-1
            digit_rows[k][int(d)-1]=j
    bounds=[polynomial_test(digit_rows,F(value),sign,15,120)
            for value,sign in [(".5121916",1),(".5121917",-1)]]
    return dict(vertices=len(rows),edges=sum(map(len,rows)),period=period,
                polynomial=bounds,
                sizes=sorted(Counter(map(len,states)).items()),
                sha256=sha256(json.dumps(rows).encode()).hexdigest(),
                runs=runs,pressure=check,returns=data)


def heavier():
    bans,cap=st.guards(Q7,3,4,True)
    assert bans=={w[::-1] for w in bans}
    assert max(map(len,bans))==9
    assert cap==F(377849,85340)<Q7-F(1,1100)
    machine=st.Machine(bans,3)
    prefix=[""]+sorted({w[:i] for w in bans for i in range(1,len(w))})
    entry=tuple(w[:8] for w in START)
    raw,_=st.relation(Q7,3,machine,3,entry)
    graph=st.live(raw)
    assert directed(graph,machine,prefix)==entry
    test=project(graph)
    a,b=START
    z=complement(b)
    assert residual(a,b,Q7)==(-21,16,7,-3)
    for u in (a,b,z,"31"+"2"+"13"[::-1],z[::-1]+"1"+a,z[::-1]+"2"+a,
              "2"*10+a,z[::-1]+"2"*10):
        assert not any(w in u for w in bans)
    assert min(len(a),len(z))>=9
    word=a[::-1]+"3"+b
    marked=max(st.height(word,i)[1] for i in range(len(a)-4,len(a)+5) if i!=len(a))
    assert marked<cap
    assert F(1,g.matrix(a)[3]**2)+F(1,g.matrix(b)[3]**2)<F(1,10**6)
    t=symbol(Q7,a,b,"2")
    u=symbol(Q7,a+test["returns"][LOOP],b+LOOP,"2")
    assert F(t["value"])>Q7>F(u["value"])
    return dict(paired=len(graph),entrance=entry,base=201,guard=str(cap),
                near=str(marked),examples=[t,u],projected=test)


if __name__=="__main__":
    print(json.dumps(dict(examples=binary(),higher=heavier(),
                          joins={str(q):ceiling(q) for q in (Q41,Q43)}),indent=2))
