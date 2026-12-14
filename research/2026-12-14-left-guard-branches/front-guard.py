"""Exact finite upper bounds for ordinary and entry-adjacent ternary heights."""
from fractions import Fraction as Q
from functools import cache
import argparse
import json
from heapq import heappush, heappop

COMMON = "1313,3131,21312,31113121,12131113,21113121,12131112,11131213,31213111,31113122,22131113,311111312,213111113,111131212,212131111,2111113121,1213111112".split(",")
LO, HI = Q(1,4),Q(4,5)
assert all(LO <= 1/(d+t) <= HI for d in (1,2,3) for t in (LO,HI))
TH = Q("4.34389")

@cache
def box(w):
    a,b=LO,HI
    for d in w[::-1]:
        a,b=1/(int(d)+b),1/(int(d)+a)
    return a,b

def calc(word, depth=19, threshold=TH, left="11132", right="122112"):
    bans=tuple(set(COMMON+[word,word[::-1]]))
    @cache
    def legal(w):return not any(b in w for b in bans)

    def scan(j,known):
        if known.get(j,"3")!="3": return threshold,0,0,None
        heap=[(-(3+2*HI),"","")]
        n=0
        while heap:
            neg,u,v=heappop(heap)
            hi=-neg
            n+=1
            if hi <= threshold:
                return threshold,n,0,None
            if len(u)==len(v)==depth:
                return hi,n,1,(u,v)
            growleft=len(u)<=len(v)
            k=j-1-len(u) if growleft else j+1+len(v)
            for d in known.get(k,"123"):
                a,b=(u+d,v) if growleft else (u,v+d)
                w=a[::-1]+"3"+b
                at=len(a)-j
                ok=legal(w[:at]) and legal(w[at+1:]) if known and 0<=at<len(w) else legal(w)
                if ok:
                    child=3+box(a)[1]+box(b)[1]
                    assert child <= hi
                    if child > threshold:
                        heappush(heap,(-child,a,b))
        return threshold,n,0,None

    bulk=scan(0,{})
    known={0:"3",**{-i:c for i,c in enumerate(left,1)},**{i:c for i,c in enumerate(right,1)}}
    assert legal(left) and legal(right)
    near=[(j,scan(j,known)) for j in range(-depth,depth+1) if j]
    def summary(v):
        hi,n,k,u=v
        scale=10**19
        t=-(-hi.numerator*scale//hi.denominator)
        return {"upper": f"{t//scale}.{t%scale:019}", "upper_exact":str(hi),"visits":n,"leading_leaf_found":bool(k),"max_window":u}
    i,best=max(near,key=lambda j:j[1][0])
    return {"ban":word,"reverse":word[::-1],"radius":depth,"threshold":str(threshold),
       "ordinary":summary(bulk),"entry_noncentral":summary(best)|{"position":i,"total_visits":sum(v[1] for _,v in near)}}

if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("words",nargs="+")
    p.add_argument("--radius",type=int,default=18)
    p.add_argument("--threshold",type=Q,default=TH)
    a=p.parse_args()
    for w in a.words:
        box.cache_clear()
        print(json.dumps(calc(w,a.radius,a.threshold)),flush=True)
