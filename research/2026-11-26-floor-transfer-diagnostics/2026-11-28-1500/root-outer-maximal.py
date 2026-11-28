"""Necessary-only exact outer hull test for selected concrete root models."""
from fractions import Fraction as Q
from functools import cache
import json,sys
B=sys.argv[1].split(','); R=int(sys.argv[2]);lo,hi=map(Q,sys.argv[3:5])
roots=[tuple(x.split('/')) for x in sys.argv[5:]]
J=(Q(1,4),Q(4,5));h=max(map(len,B))
def good(w):return all(b not in w for b in B)
assert all(good(p) and good(q) for p,q in roots)
@cache
def f(w):
    a,b=J
    for j in reversed(w):a,b=1/(int(j)+b),1/(int(j)+a)
    return a,b
for p0,q0 in roots:
    S=[(p0,q0)];n=0; leaves=0; first=None; cap_reject=0
    while S:
        p,q=S.pop();n+=1
        if n>150000:break
        a,b=f(p);c,d=f(q)
        if 3+b+d<lo or 3+a+c>hi:continue
        whole=p[::-1]+"3"+q
        if any(d=="3" and j!=len(p) and 3+f(whole[:j][::-1])[0]+f(whole[j+1:])[0]>hi
               for j,d in enumerate(whole)):
            cap_reject+=1
            continue
        x,y=len(p)-len(p0),len(q)-len(q0)
        if x==R==y:
            leaves+=1
            if first is None:first=[p,q,float(3+a+c),float(3+b+d)]
            continue
        if y==R or x<R and b-a>=d-c:
            S.extend((p+j,q) for j in '123' if good(p[-h:]+j))
        else:
            S.extend((p,q+j) for j in '123' if good(q[-h:]+j))
    print(json.dumps({"roots":[p0,q0],"nodes":n,"leaves":leaves,"unfinished":bool(S),
                     "excludes_in_model":not S and not leaves and n<=150000,
                     "first":first,"cap_reject":cap_reject}),flush=True)
