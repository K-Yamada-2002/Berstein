"""Exact candidate root/competitor screen on the new mapped table.
Conditional until all local covers close; no new interval assertion.
"""
import argparse,sys,json,itertools,bisect
from pathlib import Path
from fractions import Fraction as F
import transfer as m
from transfer import BASE, Mapped, roots, raw, cover
from screen import legal
# Prior PR's exceptional period B is greater than this upper endpoint.
B_UP=F("4.377195833022159576")
L0=F("4.281744193")
H0=F("4.311775")
def interval(w):
    a,b,c,d=raw(w);l=F(a+4*b,c+4*d);h=F(4*a+5*b,4*c+5*d)
    return min(l,h),max(l,h)
def run():
    pa=argparse.ArgumentParser();pa.add_argument('mask');pa.add_argument('--bans',nargs='+',default=['1312','2131']);pa.add_argument('--max',type=int,default=6);pa.add_argument('--count',type=int,default=12000)
    a=pa.parse_args();t=Mapped(BASE+tuple(a.bans),True);m.loadmask(t,a.mask)
    stems=[]
    for n in range(2,a.max+1):
        for w in cover.words(n):
            if t.state(w)<0:continue
            l,h=interval(w);stems.append((w,l,h,h-l))
    # Reuse known guarded roots, even if not among short stems.
    for p in ('1122121/1211122','111111/1231','11/112312','121/23123','1212/231211'):
        for w in p.split('/'):
            if t.state(w)>=0 and all(s[0]!=w for s in stems):
                l,h=interval(w);stems.append((w,l,h,h-l))
    c=[]
    for i,(x,l,h,w) in enumerate(stems):
        for y,j,k,v in stems[i:]:
            if min(w,v)*10<max(w,v):continue
            lo=max(l+j+3,L0);hi=min(h+k+3,H0)
            if lo>=hi:continue
            # Prioritize broad hulls near the desired window, not overclaimed proof.
            c.append((hi-lo,hi,x,y))
    c.sort(reverse=True)
    print('candidate hull pairs',len(c),flush=True)
    best=[];queries=0;physical=0;guards=0
    for _,_,x,y in c[:a.count]:
        queries+=1
        v=[(max(l,L0),min(h,H0),r,z,b) for l,h,r,z,b in roots.intervals(t,x,y) if l<H0 and h>L0]
        if not v:continue
        physical+=1
        guard,costs=roots.competitors(t,x,y)
        if 0 in costs:guard=max(guard,B_UP)
        for lo,hi,row,z,b in v:
            lo=max(lo,guard)
            if lo>=hi:continue
            guards+=1;best.append(dict(x=x,y=y,row=row,atom=[z,b],lo=str(lo),hi=str(hi),guard=str(guard),width=float(hi-lo),decimal=[float(lo),float(hi)]))
    best.sort(key=lambda t:t['width'],reverse=True)
    print(json.dumps(dict(queries=queries,physical=physical,guarded=guards,conditional=best[:80])))
if __name__=='__main__':run()
