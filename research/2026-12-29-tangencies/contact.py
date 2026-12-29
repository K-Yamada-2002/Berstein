"""A common periodic exit in both marked graphs and an exact matrix identity."""
from fractions import Fraction as F
from math import gcd
from hashlib import sha256
import json
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("Enable assertions")

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "2026-12-28-double-430"
sys.path.insert(0, str(SOURCE))
from arms import Q41, Q43, chart, entrances, g, A41, A43, interval

M = (-7, 8, 9, 4)
LEFT, RIGHT = "12221", "21122"
U, V = "3", "21"
P, Q, Z = map(g.matrix, (LEFT, RIGHT, U))


def contact():
    assert g.det(M) == -100 and g.mul(P, M) == g.mul(M, Q)
    assert P == (12, 17, 17, 24) and Q == (5, 12, 13, 31)
    W = g.mul(M, g.matrix(V))
    assert W == (9, 17, 17, 21)
    H = tuple(10*x-y for x,y in zip(Z,W))
    assert H == (-9,-7,-7,9) and g.det(H) == -130
    assert g.mul(g.mul(P,H), g.matrix("333")) == tuple(-x for x in H)
    assert P[0]+P[3] == 36 and g.det(P) == -1
    # The positive fixed point of Z satisfies z^2 + 3z - 1 = 0.
    l, u = F("0.3027"), F("0.3028")
    assert l*l+3*l < 1 < u*u+3*u
    assert F(1,4)<l<u<F(1,3)
    assert all(F(3,4)<g.act(W,t)<F(4,5) for t in (l,u))
    # Use the invariant hull [1/4, 4/5] at both first new 3s.
    first = 3 + F(14,19) + F(4,13)
    assert first < F("4.05")
    assert 3+F(4,9)+F(4,13)<4
    assert 3+2*F(4,9)<4
    # Outside a pad of 32 twos or a common prefix of 25 digits,
    # changing one continued fraction costs at most 2^(1-length).
    assert 2*F(1,2**24) < F(1,1000000)
    assert 609-110*(F("4.0994")) > 0
    assert (609-110*F("4.0994"))**2<31**2*26
    assert F("4.0994")+F(1,2**31)<F("4.09998")
    return dict(left=P,right=Q,relation=M,exit=W,difference=H,
                first_three=str(first))


def projected(graph, anchor, q):
    # Determinize from the single periodic state, using one transition
    # for a run of Y digits followed by one X digit.
    start=frozenset((anchor,))
    states,ids,rows=[start],{start:0},{}
    for i,s in enumerate(states):
        by_digit=[set(),set(),set()]
        for k,j in g.expand(graph,s,1):
            by_digit[int(k)-1].add(j)
        row=rows[i]=[]
        for d,new in enumerate(map(frozenset,by_digit),1):
            if not new:
                continue
            if new not in ids:
                ids[new]=len(states)
                states.append(new)
            row.append((d,1,ids[new]))
        assert row and len(states)<=3000
    assert max(map(len,states))==2
    assert g.reach(g.reverse(rows),0)==set(rows)
    dist={0:0}
    todo=[0]
    h=0
    for i in todo:
        for d,_,j in rows[i]:
            if j not in dist:
                dist[j]=dist[i]+1
                todo.append(j)
            h=gcd(h,1+dist[i]-dist[j])
    assert set(todo)==set(rows) and h==1
    assert (len(rows),g.edges(rows))==((441,593) if q==Q41 else (2335,3660))
    block=[[str(d)+str(e),k] for d,_,j in rows[0] for e,_,k in rows[j]]
    assert len(block)==len({w for w,_ in block})
    return dict(states=len(rows),edges=g.edges(rows),period=h,
                sizes=[sum(len(v)==n for v in states) for n in (1,2)],
                outgoing=block,sha256=sha256(json.dumps(rows).encode()).hexdigest())


def verify(q):
    assert q in (Q41,Q43)
    t = chart(q,marked=True)
    entries,_ = entrances(t,q)
    assert len(t.parts)==1 and set(t.fwd)==t.main
    assert (len(entries),len(t.fwd),g.edges(t.fwd)) == (
        (202,875,1023) if q==Q41 else (38,4794,6040))
    assert [g.runs(t.fwd,h) for h in (0,1)] == ([2,2] if q==Q41 else [3,3])
    T = (-10, int(10*(q-3)), 0, 10)
    assert g.mul(T,T)==(100,0,0,100)
    cap = interval(A41 if q==Q41 else A43)[1]
    assert cap + F(1,1000000)<q-F(1,50000)

    def residual(i):
        return t.vertices[i][2]

    for i,(Y,X) in entries:
        # Residual on the second coordinate gives the first in
        # the pair list. We call the s=1 stream X, and s=0 Y.
        assert residual(i)==g.norm(g.mul(g.mul(g.inv(g.matrix(Y)),T), g.matrix(X)))
    for i,row in t.fwd.items():
        m=residual(i)
        for d,s,j in row:
            mat=g.digit(d)
            v=g.mul(m,mat) if s==1 else g.mul(g.inv(mat),m)
            assert residual(j)==g.norm(v)

    # Follow one prescribed marker into the recurrent graph.
    A,B = ("21221","12122") if q==Q41 else ("112132221","12111111122")
    assert g.mul(T,g.matrix(B))==g.mul(g.matrix(A),M)
    full=(B+RIGHT*40,A+LEFT*40)
    cand=[(i,w) for i,w in entries if all(v.startswith(u) for v,u in zip(full,w))]
    assert len(cand)==1
    i,w=cand[0]
    state=i
    used=list(map(len,w))
    s0=[len(B),len(A)]
    seen={}
    cycle=[]
    for _ in range(160):
        assert all(u>=p for u,p in zip(used,s0)) or not seen
        if all(u>=p for u,p in zip(used,s0)):
            key=state,tuple((u-p)%5 for u,p in zip(used,s0))
            if key in seen:
                first,old=seen[key]
                diff=[u-p for u,p in zip(used,old)]
                assert 0<diff[0]==diff[1] and diff[0]%5==0
                break
            seen[key]=len(cycle),used.copy()
        options=[(d,s,j) for d,s,j in t.fwd[state] if full[s][used[s]]==d]
        assert len(options)==1
        d,s,j=options[0]
        used[s]+=1
        cycle.append((state,d,s,j))
        state=j
    else:
        raise AssertionError("cycle did not close")

    n=max((u-p+4)//5 for u,p in zip(old,s0))
    # Finish both prefixes at the same period number, off graph
    # if needed. The continuation is taken from the actual cycle.
    X0,Y0=full[1][:old[1]],full[0][:old[0]]
    x=full[1][old[1]:s0[1]+5*n]
    y=full[0][old[0]:s0[0]+5*n]
    assert (state,x,y)==((246,"1","2") if q==Q41 else (313,"2221","1122"))
    assert g.mul(g.matrix(X0+x),M)==g.mul(T,g.matrix(Y0+y))
    assert g.norm(g.mul(g.inv(residual(state)),g.matrix(y)))==g.norm(g.mul(g.matrix(x),M))
    cyc=cycle[first:]
    assert cyc[0][0]==state==cyc[-1][-1]
    for a,b in zip(cyc,cyc[1:]):
        assert a[-1]==b[0]
    assert first==0 and state==i
    check=projected(t.fwd,state,q)
    assert (x+LEFT)[:2] in {w for w,_ in check["outgoing"]}
    return dict(projected=check,entries=len(entries),vertices=len(t.fwd),edges=g.edges(t.fwd),
                runs=[g.runs(t.fwd,h) for h in (0,1)],
                original=sha256((SOURCE/"arms.json").read_bytes()).hexdigest(),
                start=i, vertex=state, at_vertex=[X0,Y0], matrix=residual(state),
                completion=[x,y],periods=n,cycle=cyc)


if __name__=="__main__":
    print(json.dumps(dict(identity=contact(),graphs={str(q):verify(q)
                          for q in (Q41,Q43)}),indent=2))
