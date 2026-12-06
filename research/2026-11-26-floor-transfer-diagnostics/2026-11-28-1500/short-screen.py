"""Exact unsafe leaf set cover with short symmetric bans, followed by independent guards."""
from fractions import Fraction as F
from pathlib import Path
import heapq,itertools,json,sys
raw=json.loads(Path(sys.argv[1]).read_text())
def key(w):return min(w,w[::-1])
leaf=[w for w,_ in raw]
words=sorted({key(w[i:i+n]) for w in leaf for n in (4,5) for i in range(len(w)-n+1)
              if "3" in w[i:i+n] and "313" not in w[i:i+n]})
which=[tuple(i for i,s in enumerate(words) if s in w or s[::-1] in w) for w in leaf]
assert all(which)
families=sorted(set(which),key=len)
M=len(families)
covers=[sum(1<<i for i,t in enumerate(families) if j in t) for j in range(len(words))]
weight=[1/(3**len(w))*(1 if w==w[::-1] else 2) for w in words]
def lcount(bans,n=11):
    z={"":1};H=max(map(len,bans))-1
    for _ in range(n):
        out={}
        for p,c in z.items():
            for a in '123':
                q=p+a
                if not any(w in q for w in bans):out[q[-H:]]=out.get(q[-H:],0)+c
        z=out
    return sum(z.values())
K=(1<<M)-1
print(len(leaf),"raw unsafe words",M,"patterns of coverage",len(words),"possible additions")
best=[];seen=set()
def visit(done,prev,limit):
    if done==K:
        j=tuple(sorted(prev))
        if j in seen:return
        seen.add(j)
        bans=sorted({"313"}|{words[i] for i in prev}|{words[i][::-1] for i in prev})
        best.append((sum(weight[i] for i in prev),bans))
        return
    if not limit:return
    missing=K^done
    k=(missing&-missing).bit_length()-1
    for i in families[k]:
        visit(done|covers[i],prev+(i,),limit-1)
for m in range(1,6):
    visit(0,(),m)
    if len(best)>=50:break
print("candidate combinations",len(best))
C=[]
for _,B in sorted(best)[:90]:
    count=lcount(B)
    C.append((count,B))
keep=sorted(C,reverse=True)[:18]
print(json.dumps(keep))
Path(sys.argv[2]).write_text(json.dumps(keep)+"\n")
