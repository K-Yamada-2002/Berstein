"""Exact finite outer coverage of fixed rooted arm sums (not global M)."""
from fractions import Fraction as Q
from pathlib import Path
from functools import lru_cache
from heapq import heappop,heappush
import json,sys,time
base=json.load(open(Path(__file__).resolve().parents[2]/'2026-12-20-width/hazel.json'))['bans']
def solve(bans,left,right,target_lo,target_hi,res,cap):
    B=set(base+bans);states={''}|{w[:k] for w in B for k in range(1,len(w))}
    def state(w):return max((s for s in states if w.endswith(s)),key=len)
    g={s:[(int(d),state(s+d))for d in '123'if not any((s+d).endswith(w)for w in B)]for s in states}
    # remove states with no infinite forward continuation
    while True:
        ng={s:[(d,v)for d,v in a if v in g and g[v]]for s,a in g.items()if a}
        if ng==g:break
        g=ng
    assert all(g.values())
    # independent rational outward tail envelopes
    e={s:(Q(1,4),Q(4,5))for s in g}
    for _ in range(30):
        e={s:(min(1/(d+e[v][1])for d,v in a),max(1/(d+e[v][0])for d,v in a))for s,a in g.items()}
    def extend(m,k):a,b,c,d=m;return b,a+k*b,d,c+k*d
    def mat(w):
        m=(1,0,0,1)
        for d in map(int,w):m=extend(m,d)
        return m
    def hull(m,s):
        a,b,c,d=m
        def at(t):return (a*t+b)/(c*t+d)
        return tuple(sorted(map(at,e[s])))
    def node(m,s):
        return m,s,hull(m,s)
    assert not any(v in left or v in right for v in B)
    a=node(mat(left),state(left));b=node(mat(right),state(right))
    L,H,res=map(Q,(target_lo,target_hi,res));heap=[];kept=[];serial=0;visits=0;pruned=0;start=time.monotonic()
    def add(a,b):
        nonlocal serial,pruned
        l=3+a[2][0]+b[2][0];h=3+a[2][1]+b[2][1]
        if h<L or l>H:pruned+=1;return
        # Keep the full width, not clipped by target, for branch priority.
        if h-l<=res:kept.append((max(l,L),min(h,H)));return
        serial+=1;heappush(heap,(-(h-l),serial,a,b))
    add(a,b)
    while heap and visits<cap:
        _,_,a,b=heappop(heap);visits+=1
        if a[2][1]-a[2][0]>=b[2][1]-b[2][0]:
            for d,v in g[a[1]]:add(node(extend(a[0],d),v),b)
        else:
            for d,v in g[b[1]]:add(a,node(extend(b[0],d),v))
        if visits%10000==0:print('visits',visits,'pending',len(heap),'leaves',len(kept),'elapsed',round(time.monotonic()-start,2),file=sys.stderr,flush=True)
    # Incomplete refinement is still a valid outer cover: keep all frontier hulls.
    for _,_,a,b in heap:
        l=3+a[2][0]+b[2][0];h=3+a[2][1]+b[2][1];kept.append((max(l,L),min(h,H)))
    holes=[];cursor=L
    for l,h in sorted(kept):
        if l>cursor:holes.append((cursor,l))
        cursor=max(cursor,h)
    if cursor<H:holes.append((cursor,H))
    holes.sort(key=lambda p:p[1]-p[0],reverse=True)
    return dict(bans=bans,root=[left,right],target=[str(L),str(H)],resolution=str(res),visits=visits,pruned=pruned,frontier=len(heap),leaves=len(kept),holes=len(holes),largest=[dict(lo=str(l),hi=str(h),width=str(h-l),approx=[float(l),float(h)]) for l,h in holes[:8]],elapsed=time.monotonic()-start)
if __name__=='__main__':
    cfgs=[(['3211'],'111111','1231','4.311749578315074','4.311765156010497'),(['21123','31123'],'111111','1231','4.311749578315074','4.311765156010497'),(['3211','21123','31123'],'112221','1211112','4.308880827041767','4.308882393436712')]
    i,n=int(sys.argv[1]),int(sys.argv[2]);print(json.dumps(solve(*cfgs[i],sys.argv[3],n),indent=2))
