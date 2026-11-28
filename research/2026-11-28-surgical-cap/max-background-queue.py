"""Independent optimal background guard using raw priority bounds and exact periodic extremal tails."""
from fractions import Fraction as Q
from functools import cache
from heapq import heappop,heappush
from math import isqrt
import json,sys
B=tuple(sys.argv[1].split(','))
P={w[:i] for w in B for i in range(len(w))}
M=max(map(len,B))-1
J=Q(1,4),Q(4,5)
assert set(B)=={w[::-1] for w in B}
def legal(w):return all(x not in w for x in B)
def ctx(w):return max((p for p in P if w.endswith(p)),key=len)
def dfa(s,d):
    if legal(s+d):return ctx(s+d)
S=P.copy()
while True:
    n={p for p in S if any(dfa(p,j) in S for j in "123")}
    if n==S:break
    S=n
@cache
def cyc(s,odd):
    a=[];seen={}
    while (s,odd) not in seen:
        seen[s,odd]=len(a)
        j=next(d for d in ("321" if odd else "123") if dfa(s,d) in S)
        a.append(j)
        s,odd=dfa(s,j),not odd
    k=seen[s,odd]
    return ''.join(a[:k]),''.join(a[k:])
@cache
def fold(w):
    lo,hi=J
    for j in reversed(w):lo,hi=1/(int(j)+hi),1/(int(j)+lo)
    return lo,hi
@cache
def exact(w):
    a,b=cyc(ctx(w),len(w)%2)
    lo,hi=fold((w+a+b*120)[:100])
    return lo,hi,w+a,b
def upper(p,q):return 3+fold(p)[1]+fold(q)[1]
q=[(-upper("",""),"","")]
wins=[];best=Q(0);n=0;final=0
while q:
    H,p,r=heappop(q);H=-H
    if H<best:break
    n+=1
    if len(p)==M==len(r):
        a,b,u,v=exact(p);c,d,x,y=exact(r)
        l,h=3+a+c,3+b+d
        if h<best:continue
        best=max(best,l)
        wins.append((l,h,p,r,u,v,x,y))
        final+=1
        continue
    a,b=fold(p);c,d=fold(r)
    sides=([(p+j,r)for j in "123"] if len(r)==M or len(p)<M and b-a>=d-c
           else [(p,r+j)for j in "123"])
    for x,y in sides:
        if (ctx(x) in S and ctx(y) in S and legal(x[::-1]+"3"+y)):
            h=upper(x,y)
            if h>=best:heappush(q,(-h,x,y))
W=[(l,h,p,r,u,v,x,y) for l,h,p,r,u,v,x,y in wins if h>=best]
assert W
pairs=sorted({tuple(sorted(((u,v),(x,y)))) for _,_,p,r,u,v,x,y in W})
assert len(pairs)==1
def mat(w):
    a,b,c,d=1,0,0,1
    for j in map(int,w):a,b,c,d=b,a+j*b,d,c+j*d
    return a,b,c,d
def radical(t):
    f,p=t;a,b,c,d=mat(p)
    D=(a+d)**2-4*(a*d-b*c);U=1
    for j in range(2,isqrt(D)+1):
        while D%(j*j)==0:D//=j*j;U*=j
    r,s=Q(a-d,2*c),Q(U,2*c)
    a,b,c,d=mat(f)
    n,m=a*r+b,a*s
    p,q=c*r+d,c*s
    return (str((n*p-m*q*D)/(p*p-q*q*D)),str((m*p-n*q)/(p*p-q*q*D)),D)
print(json.dumps({"bans":B,"radius":M,"visited":n,"closed_leaf_comparisons":final,"win":pairs[0],
                  "near":[float(best),float(max(h for _,h,*_ in W))],"radicals":[radical(x)for x in pairs[0]]}))
