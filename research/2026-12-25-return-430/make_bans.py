#!/usr/bin/env python3
"""Build reflection-invariant necessary forbidden words for lambda <= t.
A ban is witnessed by a centered 3 with lower height above t, only
using unrestricted ternary exteriors [1/4,4/5]. No discovery pruning is
needed to validate a list; every word is checked independently.
"""
import sys,json
from fractions import Fraction as F
S=10**18
INIT=(S//4,4*S//5)
def cf(w):
    lo,hi=INIT
    for a in w[::-1]:
        d=int(a)*S
        lo,hi=S*S//(d+hi),-(-S*S//(d+lo))
    return lo,hi

def scan(t,depth):
    stack=[('','',INIT,INIT)]
    bans={}
    n=[0,0,0,0]
    while stack:
        x,y,X,Y=stack.pop()
        n[0]+=1
        # no reflection reduction necessary here
        bot=3*S+X[0]+Y[0]
        top=3*S+X[1]+Y[1]
        if bot>t:
            w=x[::-1]+'3'+y
            bans[w]=(len(x),bot)
            n[1]+=1
            continue
        if top<=t:
            n[2]+=1
            continue
        if len(x)==len(y)==depth:
            n[3]+=1
            continue
        left=len(y)==depth or len(x)<depth and X[1]-X[0]>=Y[1]-Y[0]
        for a in '123':
            if left:
                xx=x+a
                stack.append((xx,y,cf(xx),Y))
            else:
                yy=y+a
                stack.append((x,yy,X,cf(yy)))
    for w in list(bans):
        if w[::-1] not in bans:
            pos,low=bans[w]
            bans[w[::-1]]=(len(w)-1-pos,low)
    keep={}
    for w,(pos,bot) in sorted(bans.items(),key=lambda kv:(len(kv[0]),kv[0])):
        if any(w[i:j] in keep for i in range(len(w)) for j in range(i+1,len(w)+1)):
            continue
        keep[w]=(pos,bot)
    assert all(w[::-1] in keep for w in keep)
    # Independent exact Fraction proof of each kept witness
    out=[]
    for w,(pos,bot) in keep.items():
        def bound(s):
            lo,hi=F(1,4),F(4,5)
            for d in reversed(s): lo,hi=1/(int(d)+hi),1/(int(d)+lo)
            return lo,hi
        lo=3+bound(w[:pos][::-1])[0]+bound(w[pos+1:])[0]
        assert w[pos]=='3' and lo>F(t,S)
        out.append([w,pos,str(lo)])
    return dict(threshold=str(F(t,S)),depth=depth,stats=n,ban=out)
if __name__=='__main__':
    f=F(sys.argv[1]); assert S%f.denominator==0
    d=int(sys.argv[2])
    o=scan(int(f*S),d)
    print(json.dumps(o,indent=2))
