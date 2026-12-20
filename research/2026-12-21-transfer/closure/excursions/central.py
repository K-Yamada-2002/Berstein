"""Finite itinerary cuts. Coordinates in integer units of 1/Q."""
from math import isqrt
from pathlib import Path
import json
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from returns import lang, hub
sys.path.pop(0)

Q=10**68
E=10**49
R=isqrt(2*Q*Q)-Q
A,B=484982147423*(Q//10**12),485861571457*(Q//10**12)


def endpoints(s):
    result=[]
    for low in (True,False):
        a,b=lang.extremal_tail(s,low).outer(180)
        assert (b-a)*Q<1
        result.append(int(a*Q))
    return result


ends={s:endpoints(s) for s in lang.states}
m,M=ends[hub]
assert M-m>Q//3


def pose(f,s):
    a,b,c,d=f
    def project(t):
        x=Q*(a*t+b*Q)//(c*t+d*Q)
        return Q*(x-m)*(Q*Q+R*M)//((M-m)*(Q*Q+R*x))
    x,y=map(project,ends[s])
    return min(x,y),max(x,y)


class Node:
    __slots__="s","word","f","a","b","w","children"

    def __init__(self,s=hub,word="",f=(1,0,0,1)):
        self.s,self.word,self.f=s,word,f
        self.a,self.b=pose(f,s)
        self.w=self.b-self.a
        self.children=None

    def next(self):
        if self.children is None:
            a,b,c,d=self.f
            self.children=[Node(lang.step(self.s,k),self.word+str(k),(b,a+k*b,d,c+k*d))
                           for k in lang.allowed_digits(self.s)]
        return self.children


def union(pieces):
    out=[]
    for a,b in sorted(pieces):
        if a>b:
            continue
        if out and out[-1][1]>=a:
            out[-1][1]=max(out[-1][1],b)
        else:
            out.append([a,b])
    return out


def advance(layer, digits=6, parents=None, trial=None, half=26000000000):
    # Merge histories at a common pair. Store nominal intervals, allowing
    # an error E on both endpoints. Require unambiguous width decisions.
    new={}
    visits=0
    for (x,y),pieces in layer.items():
        for l,h in pieces:
            stack=[(x,y,0,0)]
            while stack:
                a,b,i,j=stack.pop()
                visits+=1
                if a.a+b.a>2*(h+2*E) or a.b+b.b<2*(l-2*E):
                    continue
                if j and 2*b.w+3*E<a.w:
                    continue
                if i+j<digits:
                    if not j:
                        stack.extend((c,b,i+1,0) for c in a.next())
                    stack.extend((a,c,i,j+1) for c in b.next())
                if not i+j or a.w>2*b.w+3*E or b.w>2*a.w+3*E:
                    continue
                assert max(a.w,b.w)+3*E<2*min(a.w,b.w)
                if trial is not None:
                    trial.append((l,h,a.a+b.a,a.w+b.w))
                scale=10**12
                lo=max(l,((a.a+b.a)*scale+(scale//2-half)*(a.w+b.w))//(2*scale))
                hi=min(h,((a.a+b.a)*scale+(scale//2+half)*(a.w+b.w))//(2*scale))
                if lo>hi+2*E:
                    continue
                pair=(a,b) if a.word<=b.word else (b,a)
                new.setdefault(pair,[]).append((lo,hi))
                if parents is not None:
                    parents.setdefault(pair,[]).append((lo,hi,x,y))
    for key,items in new.items():
        out=[]
        for a,b in sorted(set(items)):
            if out and (out[-1][1]>=a+2*E or out[-1][1]>=b):
                out[-1][1]=max(out[-1][1],b)
            else:
                out.append([a,b])
        new[key]=out
    return new,visits


def report(layer,visits,l,h):
    pieces=[p for row in layer.values() for p in row]
    inner,outer=[union((max(l,x+e),min(h,y-e)) for x,y in pieces) for e in (E,-E)]
    a,b=max(inner,key=lambda p:p[1]-p[0])
    gaps=[(x,y) for x,y in zip([l]+[b for a,b in outer],[a for a,b in outer]+[h]) if x<y]
    scale=10**15
    def inward(x,y):
        return [-(-x*scale//Q),y*scale//Q]
    lengths=[sum(b-a for a,b in p)*10**9 for p in (inner,outer)]
    return dict(pairs=len(layer),visits=visits,covered_ppb=[lengths[0]//(h-l),-(-lengths[1]//(h-l))],
                components=[len(inner),len(outer)],longest=inward(a,b),
                gap=inward(*max(gaps,key=lambda p:p[1]-p[0])) if gaps else None)


def run(l,h,k):
    o=Node()
    rows={(o,o):[(l-E,h+E)]}
    result=[]
    moves=[]
    for i in range(k):
        rows,n=advance(rows,trial=moves if i+1==k else None)
        result.append(report(rows,n,l,h))
    return result,moves


def aperture(moves,uncertainty):
    scale=10**12
    def reach(k):
        raw=[]
        for l,h,a,w in moves:
            x=max(l,(a*scale+(scale//2-k)*w)//(2*scale))
            y=min(h,(a*scale+(scale//2+k)*w)//(2*scale))
            if x+uncertainty<=y-uncertainty:
                raw.append((max(A,x+uncertainty),min(B,y-uncertainty)))
        return union(raw)
    lo,hi=26*scale//1000,scale//2
    assert reach(lo)!=[[A,B]] and reach(hi)==[[A,B]]
    while hi-lo>1:
        mid=(lo+hi)//2
        if reach(mid)==[[A,B]]:
            hi=mid
        else:
            lo=mid
    return hi


def verify():
    steps,moves=run(A,B,4)
    assert steps[-1]["components"]==[285,285]
    inner,outer=aperture(moves,E),aperture(moves,-E)
    assert inner==outer
    return dict(steps=steps,halfwidth_trillionths=inner)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    print(json.dumps(verify(),indent=2))
