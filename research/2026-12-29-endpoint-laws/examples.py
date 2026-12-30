"""Finite endpoint and junction checks using the four-gap data."""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-28-largest"))
import ends
from largest import heights, matrix, survivors
import order as gaps


def periodic_check():
    p = "31312121"
    a,b,c,d = matrix(p)
    assert (a+d)**2-4==103037 and b==71
    entries = [matrix(p[j:]+p[:j])[1] for j in range(len(p))]
    active = [j for j,u in enumerate(entries) if u==min(entries)]
    assert active==[0,2]
    # From the end at either side, the first changed digits are
    # 1 to 2 (outward left), 3 to 2 (outward right).
    assert p[-1]=="1" and p[0]=="3"
    assert all(j%2==0 and (len(p)-j-1)%2==1 for j in active)
    k = 14
    s = p*10
    w = "2"*(2*k)+s+"2"*(2*k)
    checked = []
    for j in range(-k,len(s)+k):
        if 0<=j<len(s) and j%len(p) in active:
            continue
        i = 2*k+j
        checked.append(heights(w[i-k:i+k+1],k)[1])
    assert max(checked)<ends.LO
    return dict(trace=a+d,entries=entries,ties=active,radius=k,
                count=len(checked),upper=str(max(checked)))


def details(rank):
    if rank==1:
        pair = ends.LEFT,ends.RIGHT
        lo,hi,n = ends.LO,ends.HI,8
    else:
        window,counts,a,b = gaps.ADDITIONAL[rank]
        pair = ((a[:2],a[2:]),(b[:2],b[2:]))
        lo,hi = map(F,window)
        n = len(counts)
    ban = gaps.THIRD if rank==3 else ends.BANS
    greedy,_ = gaps.automaton(ban,hi)
    rows,_ = survivors(lo,hi,n)
    (l0,l1),(r0,r1) = map(ends.bracket,pair)
    assert lo<l0<l1<r0<r1<hi
    count = [0,0]
    tight = [[],[]]
    for w in rows:
        side = int(heights(w,n)[0]>=(lo+hi)/2)
        assert w[n]=="3"
        ext = tuple(greedy(u,not side) for u in (w[:n][::-1],w[n+1:]))
        if all(ends.same(a,b) for a,b in zip(ext,pair[side])):
            tight[side].append(w)
        elif side:
            assert ends.bracket(ext)[0]>r1
        else:
            assert ends.bracket(ext)[1]<l0
        count[side]+=1
    assert all(len(v)==1 for v in tight)
    result = dict(rank=rank,radius=n,counts=count,tight=tight,arms=[])
    for side,arms in enumerate(pair):
        if rank==1 and side==0:
            continue
        assert ends.verify_right(arms,reference=lo)<lo
        item=[]
        for head,cycle in arms:
            main = "313121313111"
            j = (main*2).index(cycle)
            assert j<12 and len(cycle)==12
            a,b,c,d=matrix(cycle)
            assert a+d==5330 and a*d-b*c==1
            item.append([head,cycle,j])
        assert item[0]!=item[1]
        result["arms"].append(dict(side=side,data=item))
    return result


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(dict(periodic=periodic_check(),rows=[details(i) for i in range(1,5)]),indent=2))
