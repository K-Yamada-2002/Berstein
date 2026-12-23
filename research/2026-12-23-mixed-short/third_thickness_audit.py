"""Third-party arithmetic audit for the uniform ternary/A/B thickness bounds."""
from fractions import Fraction as F
from itertools import product,combinations
from math import isqrt
from functools import cache
from collections import deque
import json
Q=2**72;n=isqrt(21*Q*Q)
assert n*n<21*Q*Q<(n+1)**2
m0=(F(n,Q)-3)/6;M1=(F(n+1,Q)-3)/2
# No state/CF implementation imported.
def simple_cap(hulls):
    result=F(0)
    for k in range(2,len(hulls)+1):
        for occupied in combinations(sorted(hulls,reverse=True),k):
            a=hulls[occupied[0]][0];b=hulls[occupied[-1]][1]
            # Use endpoints of r, with no r subdivision.
            caps=[]
            for u,v in zip(occupied,occupied[1:]):
                L=hulls[u][1];R=hulls[v][0];assert R>L
                caps.append(min((L-a)/(R-L)*(1+R)/(1+a),(b-R)/(R-L)))
            result=max(result,min(caps))
    return result
universal=simple_cap({j:(1/(j+M1),1/(j+m0)) for j in (1,2,3)})
assert universal<F('0.884')
print('universal coarse independent max',str(universal),float(universal))
for name,add in [('A',('1123121','2123121')),('B',('1123121','1231212','1231213'))]:
    bans=set(('131','2313','21322','21323')+add)
    bans.update(w[::-1] for w in list(bans))
    N=max(map(len,bans))-1
    legal=lambda w:not any(b in w for b in bans)
    allstates=set(w for w in map(''.join,product('123',repeat=N)) if legal(w))
    T={v:{d:(v+d)[-N:] for d in '123' if legal(v+d)} for v in allstates}
    while True:
        dead={v for v in allstates if not (set(T[v].values())&allstates)}
        dead|=allstates-{v for u in allstates for v in T[u].values() if v in allstates}
        if not dead:break
        allstates-=dead
    T={s:{d:t for d,t in T[s].items() if t in allstates} for s in allstates}
    @cache
    def endpoint(s,maximize):
        seq=[]
        for j in range(48):
            d=(min if maximize==(j%2==0) else max)(T[s]);seq.append(int(d));s=T[s][d]
        a,b=F(0),F(1)
        for d in reversed(seq):a,b=1/(d+b),1/(d+a)
        return a,b
    worst=(F(0),None)
    for s,ts in T.items():
        v=simple_cap({int(d):(1/(int(d)+endpoint(t,True)[1]),1/(int(d)+endpoint(t,False)[0])) for d,t in ts.items()})
        if v>worst[0]:worst=(v,s)
    assert worst[0]<F('0.806')
    print(name,len(T),str(worst[0]),float(worst[0]),worst[1],flush=True)
    hub='2'*N
    reachable={hub}
    while True:
        p=reachable|{s for s,ts in T.items() if set(ts.values())&reachable}
        if p==reachable:break
        reachable=p
    assert reachable==allstates
    def extrema(w,maximize):
        s=hub
        for d in w:s=T[s][d]
        lo,hi=endpoint(s,maximize==(len(w)%2==0))
        for d in reversed(w):lo,hi=1/(int(d)+hi),1/(int(d)+lo)
        return lo,hi
    a,b,c,d=extrema('3312',True),extrema('3313',False),extrema('3',True),extrema('2',False)
    assert a[1]<b[0] and b[1]<c[0] and c[1]<d[0]
    gmax=b[1]-a[0];gmin=b[0]-a[1];hmin=d[0]-c[1]
    ratio=gmax/hmin*(1+c[1])*(1+d[1])/((1+a[0])*(1+b[0]))
    bridge=(c[1]-b[0])/gmin
    assert ratio<F('0.004') and bridge<F('0.072')
    print(name,'gap-ratio',str(ratio),float(ratio),'bridge-ratio',str(bridge),float(bridge),flush=True)
