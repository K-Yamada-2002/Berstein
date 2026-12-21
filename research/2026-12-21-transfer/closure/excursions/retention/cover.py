"""Exact inner and outer finite-horizon tests with lazy interval expansion."""
from heapq import heappop,heappush
import json
from threshold import A,B,E,Q,Node,advance


def prepare(fixed=3):
    o=Node()
    rows={(o,o):[(A-E,B+E)]}
    for _ in range(fixed):
        rows,_=advance(rows)
    return rows


def sweep(rows,k,half,err,limit=2500,fixed=3):
    # The upper endpoint of a partial history bounds all of its descendants.
    waiting=[]
    ready=[]
    index=0
    for (x,y),vs in rows.items():
        for a,b in vs:
            heappush(waiting,(a+err,-b+err,index,x,y,k-fixed))
            index+=1
    point=A
    count=selected=0
    while point<B:
        while waiting and waiting[0][0]<=point:
            u,v,*data=heappop(waiting)
            if v < -point:
                heappush(ready,(v,u,*data))
        if not ready:
            break
        v,u,_,x,y,steps=heappop(ready)
        if v>=-point:
            continue
        if not steps:
            point=-v
            selected+=1
            continue
        count+=1
        assert count<=limit
        more,_=advance({(x,y):[(u-err,-v+err)]},half=half)
        for (a,b),vs in more.items():
            for l,h in vs:
                if l+err<=h-err and h-err>point:
                    heappush(waiting,(l+err,-h+err,index,a,b,steps-1))
                    index+=1
    end=min(waiting[0][0],B) if waiting and point<B else B
    return dict(expanded=count,selected=selected,until=point,next_start=end)


def verify():
    rows=prepare()
    result=[]
    for steps,half,unit in ((5,155453425726,1),(6,173934769126,1),(7,257000000000,10**9)):
        yes=sweep(rows,steps,half,E)
        no=sweep(rows,steps,half-unit,-E)
        assert yes["until"]==B
        assert A<=no["until"]<no["next_start"]<=B
        result.append(dict(steps=steps,halfwidth=half,unit=unit,inner=yes,outer=no))
    rows=prepare(2)
    early=[]
    for steps,half in [(4,66),(5,108),(6,136),(7,180)]:
        yes=sweep(rows,steps,half*10**9,E,fixed=2)
        assert yes["until"]==B
        entry=dict(steps=steps,halfwidth=half*10**9,inner=yes)
        if steps<7:
            no=sweep(rows,steps,(half-1)*10**9,-E,fixed=2)
            assert A<=no["until"]<no["next_start"]<=B
            entry.update(outer=no,unit=10**9)
        early.append(entry)
    return dict(three=result,two=early)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    print(json.dumps(verify(),indent=2))
