"""Construct exact disjoint graphs. Mixed product never changes its tail language."""
import sys
from pathlib import Path
import json
from blend import A,B
from chart import Chart,ratio_cuts,UNIT
HERE=Path(__file__).resolve().parent

def make(left,right, width,grid,scale,parts, memory=1, group='23+12'):
    a=Chart(tuple(left),width,grid,scale,memory=memory,group=group)
    b=Chart(tuple(right),width,grid,scale,memory=memory,group=group)
    if not group: a.second=[-1]*a.n; b.second=[-1]*b.n
    elif group!='23+12':
        a.second=[-1]*a.n; b.second=[-1]*b.n
    # The "second" array may omit partial states created subsequently; pad.
    off=a.n; n=off+b.n
    combined=[]
    for C,shift in [(a,0),(b,off)]:
        for i,(tr,r,ends) in enumerate(zip(C.edges,C.shapes,C.ends)):
            move=lambda k: k+shift if k>=0 else -1
            word=''.join(map(str,C.reps[i])) if i<len(C.reps) else '-'
            p=move(C.partial[i])
            s=move(C.second[i]) if i<len(C.second) else -1
            combined.append((tuple(move(k) for k in tr),r,ends,word,p,s))
    # Search: identify which of the two (disjoint) graphs a state belongs to
    assert all((i<off)==(t<off) for i,(tr,r,e,w,p,s) in enumerate(combined) for t in tr+(p,s) if t>=0)
    return combined,off
def write(out,left,right,width,grid,scale,parts,memory,group):
    rows,off=make(left,right,width,grid,scale,parts,memory=memory,group=group)
    d=Path(out)
    with d.with_suffix('.graph').open('w') as f:
        print(len(rows),UNIT,file=f)
        for tr,r,e,w,p,s in rows:print(*tr,*r,*e,w,p,file=f)
        print(*[s for tr,r,e,w,p,s in rows],file=f)
    with d.with_suffix('.chart').open('w') as f:
        print(len(rows),width,grid,parts,UNIT,file=f)
        for tr,r,e,w,p,s in rows: print(*tr,*r,*e,file=f)
        print(*ratio_cuts(width,parts,scale),file=f)
        print(*[p for tr,r,e,w,p,s in rows],file=f)
        print(*[s for tr,r,e,w,p,s in rows],file=f)
    print("state_count",len(rows),"split",off)
    return off
if __name__=='__main__':
    out,w,D,s,T,mem,g=sys.argv[1:]
    write(out,A,B,int(w),int(D),s,int(T),int(mem),g)
