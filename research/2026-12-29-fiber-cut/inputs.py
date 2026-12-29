"""Validated rational bounds for the one-coordinate steps of a simultaneous cut."""
from fractions import Fraction as F
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-29-twos"))
import branches
from constants import Chart, Q, S

UNIT = 1<<24


def cost(hi,exponent):
    a,b = exponent.numerator,2*exponent.denominator
    assert 0<hi<=S and 0<a<b<=10000
    x = hi**a*UNIT**b
    y = S**a
    lo,h = 0,UNIT
    while h-lo>1:
        i = (h+lo)//2
        if i**b*y>=x:
            h=i
        else:
            lo=i
    assert (h-1)**b*y < x <= h**b*y
    return h



BINARY = (1,2,4,5,7,15,16,18,19,21)
PROMOTED = (15,18,21)
RESERVE = HERE.parent/"2026-12-29-reserved"/"cells.txt"
PLAN = branches.PLAN


def binary_states(chart,active):
    step=chart.next[:34]
    assert step==[list(x) for x in branches.G.q.chart_data()]
    summary={}
    for name,rules in (("window",branches.post.SIMPLE),
                       ("eleven",branches.old.SIMPLE),("pair",branches.TWO)):
        nodes,edges=branches.G.machine(step,rules)
        table=branches.TWO if name=="pair" else branches.old.SIMPLE
        follow={(i,d):j for i,d,j in edges}
        assert len(follow)==len(edges)
        assert nodes[5]==(5,()) and nodes[7]==(7,())
        assert follow[5,1]==7 and follow[7,2]==5
        live={16}
        for _ in nodes:
            live |= {j for i,x,j in edges if i in live}
        assert {1,32,5,7}<=live
        core=live
        for _ in range(10):
            core={j for i,d,j in edges if i in core and d<=2}
        assert {nodes[i][0] for i in core}==set(BINARY)
        for i in core:
            v,t=nodes[i]
            assert all(follow[i,d] in core for d in (1,2))
            assert branches.cost(v,t,table,active,step)>=(6 if v in PROMOTED else 19)
            if v in (5,7):
                assert i==v
        summary[name]=[len(live),len(core)]
    return summary


def eligible(w):
    i,j=divmod(w//838,42)
    return i in BINARY and j in BINARY


def restrictions(path):
    old=branches.old
    assert PLAN.filehash(path)=="587950b23f475a37490331863f15b54149a739a24dfa4e1d347ee9717db44d21"
    assert PLAN.filehash(old.CUTS)=="0f82ddf68451104ecc3f964cf5a688140ee465e17a68eecfc36c4312be632a47"
    assert PLAN.filehash(RESERVE)=="0929d6eb5eee4888c6b7c998a316ae1e15b1d47c6a5cbc31648cbd8453315597"
    skip={tuple(map(int,r.split())) for r in RESERVE.read_bytes().splitlines()}
    assert len(skip)==265
    skip.update(tuple(map(int,r.split()[:2])) for r in old.CUTS.read_bytes().splitlines())
    skip.update(((1133777,53),(1372592,173),(559058,3)))
    with path.open("rb") as f:
        active=list(map(int,next(f).split()))
        assert int(next(f))==len(old.SIMPLE)==11
        for v,x,w,p in old.SIMPLE:
            assert next(f).split()==[str(a).encode() for a in (len(v),*v,x or "-",w,p or "-")]
        assert int(next(f))==2512758
        for r in f:
            i,z,h,k,j=map(int,r.split())
            if j==-1 or not old.SIMPLE[j][1] and k==0:
                assert not eligible(i)
                skip.add((i,z))
    assert set(old.d.three.DELETE)<=skip
    assert all(x for _,x,_,_ in branches.TWO)
    filtered={p for p in skip if eligible(p[0])}
    assert len(filtered)==157
    return active,filtered,skip


def binary_digits(chart):
    assert F("0.088")<chart.cuts[0]<F("0.09")
    a,b=F(0),F(1)
    for _ in range(4):
        a,b=1/(2+b),1/(1+a)
    # Uniform endpoint clearance after four future binary digits.
    for i in BINARY:
        r,t,m,n,u,v=chart.box[i]
        assert n<a<=b<u
        x,y=chart.place(i,r,t,a,a)
        l,h=chart.place(i,r,t,b,b)
        assert x*100>S and 100*h<99*S
        for d in (1,2):
            lo,hi=chart.edge(i,d)[4:]
            assert S<6*lo and 5*hi<2*S
    assert F(2,5)**3<F(88,1000)
    assert 10**70>100*6**86
    return 86


def instance(chart,exponent,stride,step,small,*,binary=False,skip=(),restricted=None):
    edges=chart.next[:34]
    assert restricted is None or not binary
    indices=list(BINARY) if binary else sorted(restricted) if restricted else list(range(34))
    data=[]
    def put(*r):
        data.append(" ".join(map(str,r))+"\n")
    assert 1<=stride<=72 and 1<=step<=208 and 0<=small<=100
    addend=min(int(x*Q) for x in chart.cuts)
    a=Q//50
    assert a<addend
    low=[(a*(small-i)+i*addend)//small for i in range(small)]
    assert binary or low[0]*50<=Q
    put(S,Q,UNIT,step,len(indices))
    for i in indices:
        row=edges[i][:2] if binary else edges[i]
        budget=6 if binary and i in PROMOTED else 19
        if restricted:
            budget,digits=restricted[i]
            row=[j if d in digits else -1 for d,j in enumerate(row,1)]
        put(i,budget,sum(j>=0 for j in row))
        for d,j in enumerate(row,1):
            if j<0:
                continue
            p,q,u,v,l,h=chart.edge(i,d)
            assert l*50>S
            put(indices.index(j),p,q,u,v,l,h,cost(h,exponent))
    put(small,stride)
    if low:
        put(*low)
    put(*(int(x*Q) for x in chart.cuts))
    put(len(skip))
    for i,z in sorted(skip):
        put(i,z)
    return "".join(data).encode()



def no131(chart,active,skip):
    step=chart.next[:34]
    rules=branches.old.SIMPLE
    nodes,edges=branches.G.machine(step,rules)
    live={16}
    for _ in nodes:
        live |= {j for i,d,j in edges if i in live}
    assert len(live)==77
    def advance(v):
        return {(j,(h+str(d))[-2:]) for i,h in v for l,d,j in edges
                if l==i and h+str(d)!="131"}
    t={(i,"") for i in live}
    for _ in range(9):
        t=advance(t)
    assert t==advance(t) and len(t)==41
    states={}
    for i,h in t:
        u,w=nodes[i]
        budget=branches.cost(u,w,rules,active,step)
        digits=tuple(d for d in (1,2,3) if h+str(d)!="131")
        assert all(step[u][d-1]>=0 for d in digits)
        c,r=states.get(u,(19,digits))
        assert r==digits and budget>=5
        states[u]=min(c,budget),r
    assert len(states)==24
    bad={(i,z) for i,z in skip if set(divmod(i//838,42)) <= states.keys()}
    return states,bad


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    table,e,h,t,sm=sys.argv[1:]
    chart=Chart(Path(table))
    chart.past()
    sys.stdout.buffer.write(instance(chart,F(e),int(h),int(t),int(sm)))
