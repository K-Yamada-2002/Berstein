"""Finite-error test of the new pivot ratio, separately replayable."""
import argparse, hashlib, json
from pathlib import Path
from functools import lru_cache
import bottlenecks as t
from periodic_pivots import new_ratio, grid

NEW=grid(new_ratio())
t.qlo,t.qhi=NEW
ENTRIES=(None,None)

def entry(j):
    tag=ENTRIES[j]
    if tag is None:return '',''
    k,ab=tag.split('/'); assert int(k)%2==j and len(ab)==2 and ab!='11'
    w,z=('1'*int(k)+d for d in ab)
    assert t.context(w) is not None and t.context(z) is not None
    return w,z
S=t.S

@lru_cache(200000)
def attained(i,w,high=False,exact=False):
    v=w+t.tail(t.context(w),(len(w)%2==0)^high)
    l,h=t.pointbound(v,exact)
    l,h=t.transform(l,t.ghi,False,exact),t.transform(h,t.glo,True,exact)
    if i: l,h=min(l*t.qlo,l*t.qhi)//S,-(-max(h*t.qlo,h*t.qhi)//S)
    return l,h

def nearest(x,e,root,cap=18000):
    todo=[root];n=0
    while todo:
        u,v=todo.pop();n+=1
        if n>cap: raise RuntimeError('cap')
        a,b=t.side(0,u,True,False); c,d=t.side(1,v,True,False)
        if b+d<x-e or a+c>x+e: continue
        if (b+d)-(a+c)<=e:
            l,p=attained(0,u);m,q=attained(1,v)
            if x-e<=l+m and p+q<=x+e:return u,v,n,l+m,p+q
        if len(u)+len(v)>=90: raise RuntimeError('depth')
        if b-a>=d-c: nexts=[(w,v) for w in t.opts(u)]
        else: nexts=[(u,w) for w in t.opts(v)]
        def score(wz):
            l,h=t.side(0,wz[0],True,False)
            a,b=t.side(1,wz[1],True,False)
            return abs(l+h+a+b-2*x)
        todo.extend(sorted(nexts,key=score,reverse=True))
    raise LookupError('outer search exhausted')

def bands():
    lo,hi=map(t.inward,('.00229','.006'))
    return [(-hi,-lo),(lo,hi)]

def generate(e,filename):
    with open(filename,'w') as f:
        for j,(start,stop) in enumerate(bands()):
            n=nv=0;front=start
            while front<stop:
                x=min(stop,front+3*e//4)
                try:u,v,vis,l,h=nearest(x,e//4,entry(j))
                except (RuntimeError,LookupError) as problem:
                    print(json.dumps(dict(status=str(problem),j=j,n=n,position=front,target=x)),flush=True)
                    return
                assert h-e<=front<l+e
                n+=1; nv+=vis; front=l+e
                print(j,u,v,sep='\t',file=f)
            print(json.dumps(dict(status='covered to error',j=j,n=n,visits=nv)),flush=True)

def check(e,filename):
    intervals=[[],[]];digs=[hashlib.sha256(),hashlib.sha256()]
    for row in Path(filename).read_text().splitlines():
        j,w,z=row.split('\t');j=int(j);assert j in (0,1)
        assert t.context(w) is not None and t.context(z) is not None
        u,v=entry(j); assert w.startswith(u) and z.startswith(v)
        a,b=attained(0,w,exact=True);c,d=attained(1,z,exact=True)
        intervals[j].append((b+d-e,a+c+e))
        digs[j].update((w+'/'+z+'\n').encode())
    for j,(start,stop) in enumerate(bands()):
        front=start
        for a,b in sorted(intervals[j]):
            if a>front:break
            front=max(front,b)
        print(json.dumps(dict(complete=front>=stop,j=j,n=len(intervals[j]),
                              reached=front,sha256=digs[j].hexdigest())),flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('epsilon');p.add_argument('receipt')
    p.add_argument('--verify',action='store_true');p.add_argument('--negative');p.add_argument('--positive');a=p.parse_args()
    ENTRIES=a.negative,a.positive
    (check if a.verify else generate)(t.inward(a.epsilon),a.receipt)
