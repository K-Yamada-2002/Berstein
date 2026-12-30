"""Necessary entrance count for the eight rigorously excluded windows."""
from pathlib import Path
from itertools import product
from fractions import Fraction as F
from bisect import bisect_right
import json,sys,os
from functools import cache
from inspect_wave import c
from chart import digits,cf_matrix,ratio_cuts,UNIT
from verify import Binding,inward
from wave_outer import hull,unit

wins=[tuple(map(F,w)) for w in json.load(open(os.getenv('WAVE_WINDOWS','restricted-windows.json')))]
bind=object.__new__(Binding);bind.chart=c
cuts=ratio_cuts(c.width,1,c.scale)
base={}
for n in range(4,8):
    z=[]
    for p in product((1,2,3),repeat=n):
        if c.lg.scan(p) is None:continue
        k=c.index.get(c.key(p))
        if k is None:continue
        _,_,d,r=cf_matrix(p)
        lo,hi=c.shapes[k]
        if not lo*d<=r*UNIT<=hi*d:continue
        w=''.join(map(str,p))
        z.append((w,bind.side(w)))
    base[n]=z

def optimistic(a,b):
    lo=3+a[2][0]+b[2][0]; hi=3+a[3][1]+b[3][1]
    return sum(1<<i for i,(l,h) in enumerate(wins) if not (h<lo or hi<l))
raw="--raw" in sys.argv
rawBans=tuple(c.bans)
@cache
def raw_hull(w):
    if any(x in w for x in rawBans):return None
    # Unrestricted residuals, evaluated independently via reversed digits.
    def at(p,q):
        for d in reversed(w):p,q=q,int(d)*q+p
        return p*unit,q
    x,a=at(0,1); y,b=at(1,1)
    return min(x//a,y//b),max(-((-x)//a),-((-y)//b))

cap=400
def has_possible(w,v,lo,hi):
    work=[(w,v)];visited=0
    while work:
        a,b=work.pop();visited+=1
        outer=raw_hull if raw else hull
        L,R=outer(a),outer(b)
        if L is None or R is None:continue
        x,y=3*unit+L[0]+R[0],3*unit+L[1]+R[1]
        if hi<x or y<lo:continue
        if visited>=cap or y-x<=unit//10**10:return True
        if (len(a)<=len(b) if raw else L[1]-L[0]>=R[1]-R[0]):work.extend((a+d,b) for d in '123')
        else:work.extend((a,b+d) for d in '123')
    return False
dy=[(-int((-lo*unit)//1),int(hi*unit//1)) for lo,hi in wins]
assert all(lo<=hi for lo,hi in dy)
dp_masks={}
sizes=[0]*9
cc=0
for i in base:
 for j in base:
    if i>j:continue
    for (w,a),(v,b) in product(base[i],base[j]):
        if i==j and v<w:continue
        m=optimistic(a,b)
        if not m:continue
        if b[4][0]>a[4][0]:a,b=b,a;w,v=v,w
        lo,hi=(F(1),F(1)) if w==v else (b[4][0]/a[4][1],b[4][1]/a[4][0])
        if not F(cuts[0],UNIT)<=lo<=hi<=1:continue
        k=bisect_right(cuts,UNIT*lo)-1
        if lo==hi==1:k-=1
        if hi*UNIT>cuts[k+1]:continue
        cc+=1
        n=sum(1<<p for p,(l,r) in enumerate(dy) if m>>p&1 and
              has_possible(w,v,l,r))
        sizes[n.bit_count()]+=1
        name=w+'/'+v
        dp_masks.setdefault(n,name)
        if cc%512==0:hull.cache_clear();raw_hull.cache_clear()
dp={0:[]}
for m,name in dp_masks.items():
    for k,chosen in list(dp.items()):
        j=k|m
        if j not in dp or len(chosen)+1<len(dp[j]):dp[j]=chosen+[name]
assert len(dp[255])>=3
k2=max((a|b).bit_count() for a in dp_masks for b in dp_masks)
print(json.dumps(dict(method='raw' if raw else 'greedy', physical_roots_hull_relevant=cc,possible_hits=sizes,
                      max_hits_two=k2,masks=sorted(dp_masks),
                      optimistic_minimum=len(dp[255]),example=dp[255]),indent=2))
