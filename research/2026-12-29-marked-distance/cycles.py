"""Binary loops in both marked graphs and comparison pasts after the loops."""
from collections import deque
from fractions import Fraction as F
from pathlib import Path
import json
from subprocess import check_output
import sys

HERE=Path(__file__).resolve().parent


def check_cycle(q,periods):
    t=arms.chart(q,marked=True)
    assert len(t.parts)==1
    n=len(periods[0])
    assert n==len(periods[1])==9
    assert all(set(w)==set("12") and "22" in w and "11" in w for w in periods)

    def follow(i,j,k,l):
        if k==l==n:
            return [] if i==j else None
        for d,h,x in t.fwd[j]:
            m=(k,l)[h]
            if m<n and periods[h][m]==d:
                tail=follow(i,x,k+(h==0),l+(h==1))
                if tail is not None:
                    return [[j,d,h,x]]+tail
        return None
    for i in sorted(t.fwd):
        path=follow(i,i,0,0)
        if path:
            break
    assert path
    dist={i:0}
    todo=deque([i])
    while todo:
        j=todo.popleft()
        for d,h,x in t.bwd[j]:
            if x not in dist:
                dist[x]=dist[j]+1
                todo.append(x)
    assert set(dist)==set(t.fwd)
    critical=arms.A41 if q==arms.Q41 else arms.A43
    entries,_=arms.entrances(t,q)
    fwd,back=arms.both(t,entries)
    record=arms.rivals(fwd,back,critical,q)
    baseline=json.loads((HERE.parent/"2026-12-28-double-430"/"arms.json").read_text())
    assert json.loads(json.dumps(record))==baseline[str(q)]["rivals"]
    assert all(isinstance(a,tuple) and isinstance(b,tuple) and
               a[1] in t.fwd and b[1] in t.fwd for a,b in record["hits"])
    limit=arms.interval(critical)[0]
    assert limit>F(record["below"])+F(1,3000000)>4
    assert all("3" in period and len(stem)+len(period)<100 for stem,period in critical)
    assert F(2,2**99)<F(1,6000000)
    return dict(rivals=record,level=str(q),loops=periods,edges=path,states=len(dist),max_steps=max(dist.values()))


def tuning():
    m=(-7,8,9,4)
    out=[]
    for a,b in [("12221","21122"),("2211221","1122122")]:
        p,q=map(arms.g.matrix,(a,b))
        assert arms.g.mul(p,m)==arms.g.mul(m,q)
        assert len(a)%2==len(b)%2==1
        assert set(a+b)==set("12")
        out.append([a,b,p,q])
    assert all(out[0][k][0]!=out[1][k][0] for k in (0,1))
    return out


def pasts():
    sys.path.insert(0,str(HERE.parent/"2026-12-29-fiber-cut"))
    from inputs import branches as b
    out={}
    for name,rules in (("window",b.post.SIMPLE),("eleven",b.old.SIMPLE),("pair",b.TWO)):
        nodes,edges=b.G.machine(b.G.q.chart_data(),rules)
        step={(i,d):j for i,d,j in edges}
        assert nodes[1]==(1,()) and nodes[16]==(16,())
        live={1,16}
        for _ in nodes:
            live|={step[i,d] for i in live for d in (1,2)}
        assert all(step[step[i,2],2]==16 for i in live)
        out[name]=len(live)
    return out


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    if sys.argv[1:]==["--pasts"]:
        print(json.dumps(pasts()))
        raise SystemExit
    info=json.loads(check_output([sys.executable,"-BS",__file__,"--pasts"]))
    sys.path.insert(0,str(HERE.parent/"2026-12-28-double-430"))
    import arms
    data=dict(pasts=info,returns=tuning(),first=check_cycle(arms.Q41,["121111122","111112122"]),
              second=check_cycle(arms.Q43,["111112212","112122111"]))
    print(json.dumps(data,indent=2))
