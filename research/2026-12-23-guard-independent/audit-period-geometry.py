"""Independent checks of PR #106 periodic matching and relative-width bounds."""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from tempfile import TemporaryDirectory
import json, sys
WIDTH = Path(__file__).resolve().parent.parent/'2026-12-20-width'
sys.path.insert(0,str(WIDTH.resolve()))
sys.path.insert(0,str(WIDTH.parent.resolve()/'2026-12-23-guard'))
from chart import Chart, UNIT
import reach

cfg=json.loads((WIDTH/'hazel.json').read_text())
c=Chart(tuple(cfg['bans']),cfg['width'],cfg['grid'],cfg['scale'],
        split=tuple(cfg['split']),group=cfg['group'])
P = reach.TAIL
cycle='2313'*12
assert c.n==42 and getattr(c,'second',None) is None
after_two={e[1] for e in c.edges if e[1]>=0}
after_two |= {c.partial[i] for i in after_two if c.partial[i]>=0}
assert all(c.edges[i][2]==30 for i in after_two)

# Explicitly reproduce the donor's boolean flags; compare them to literal
# prefix matching. Neither endpoint numerical approximation is involved.
cnt=preserves=0
for i,w in P.items():
    def flags(j,word,atmin,atmax):
        global cnt,preserves
        k=len(word)
        for jj in (j,c.partial[j]):
            if jj<0: continue
            a,b=atmin,atmax
            if jj!=j:
                a=a and c.edges[jj][0 if k%2 else 2]>=0
                b=b and c.edges[jj][2 if k%2 else 0]>=0
            cpp=(a if w[0]=='3' else b)
            actual=word==(w*3)[:k] and c.edges[jj][int(w[k%4])-1]>=0
            assert cpp==actual,(i,j,jj,word,cpp,actual)
            if actual:
                assert P[jj]==w[k%4:]+w[:k%4]
                preserves+=1
            cnt+=1
        if k<8:
            avail=[d for d,jj in enumerate(c.edges[j],1) if jj>=0]
            for d in avail:
                flags(c.edges[j][d-1],word+str(d),
                      atmin and d==(min(avail) if k%2 else max(avail)),
                      atmax and d==(max(avail) if k%2 else min(avail)))
    flags(i,'',True,True)
print("period flags",cnt,preserves,flush=True)

# Compute relative-width envelopes directly by evaluating the continued
# fraction and parent prefix maps. Since g_r(t)=t/(1+r*t) has
# g_r(v)-g_r(u)=(v-u)/((1+r*u)*(1+r*v)), this difference decreases
# in r. Thus use separate shape endpoints for numerator and denominator.
# At each node use inner child endpoints for numerator min, outer for max.
@lru_cache(None)
def apply(word,x):
    if not word:return x
    return 1/(int(word[0])+apply(word[1:],x))

def width(a,b,r):
    return abs(a/(1+r*a)-b/(1+r*b))

def envelope(i,j,word):
    lo,hi=(F(x,UNIT) for x in c.shapes[i])
    ml,mh,Ml,Mh=(F(x,UNIT) for x in c.ends[i])
    xl,xh,Yl,Yh=(F(x,UNIT) for x in c.ends[j])
    low=width(apply(word,xh),apply(word,Yl),hi)/width(ml,Mh,lo)
    high=width(apply(word,xl),apply(word,Yh),lo)/width(mh,Ml,hi)
    assert 0<low<=high
    return low,high

# Enumerate word strings and possible landing restrictions independently.
# Express starts/stops by literal periodic string matches.
minimum=defaultdict(lambda:F(2))
start=defaultdict(int)
stop=defaultdict(int)
axes=0
for i in range(c.n):
    queue=[('',i)]
    while queue:
        word,j=queue.pop()
        k=len(word)
        for t in (j,c.partial[j]):
            if t<0:continue
            low,high=envelope(i,t,word)
            axes+=1
            minimum[t,k]=min(minimum[t,k],low)
            if t in P:
                # suffix of this move beginning after its first 2;
                # or the 2 was the final previously written digit.
                hist=([word] if i not in after_two else [word,'2'+word])
                for h in hist:
                    for z in range(2,len(h)+1):
                        if h.endswith(cycle[:z]) and P[t]==cycle[z:z+4]:
                            start[t,k,z]=max(start[t,k,z],high)
            if i in P:
                y=next((q for q in range(k) if word[q]!=(P[i]*3)[q]),k)
                if y!=k or c.edges[t][int((P[i]*3)[k])-1]<0:
                    stop[i,k,y]=max(stop[i,k,y],high)
        if k<8:
            queue.extend((word+str(d),j2) for d,j2 in enumerate(c.edges[j],1) if j2>=0)
    if i%8==7:print('independent geometry states',i+1,'axes',axes,flush=True)
# Confirm the independently computed bounds do not differ from the
# implementation invoked by the fixed-table checker.
with TemporaryDirectory() as tmp:
    p=Path(tmp)/'chart'
    c.write(p,cfg['ratio_parts'])
    official_exits,official_starts,cuts=reach.geometry(p)
    c0=cuts[0]
    exit_=defaultdict(int)
    start_=defaultdict(int)
    for (i,k,y),v in stop.items():
        for rank in range(1,14):
            depth=min(rank+3,8)
            if k>depth:continue
            w=min(low for (j,k2),low in minimum.items() if k2<=depth-k)
            if v>=c0*c0*w:
                exit_[i,rank]=max(exit_[i,rank],y)
    for (t,k,z),v in start.items():
        for b in range(c.n):
            w=min(minimum[b,k2] for k2 in range(9-k))
            if w<=1:start_[t,b,z]=max(start_[t,b,z],v/(c0*w))
    assert dict(exit_)==dict(official_exits)
    assert dict(start_)==dict(official_starts)
print("geometry identical; checked",axes,"axes,",len(start_),"start entries,",len(exit_),"exit entries")
