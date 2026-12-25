"""Generate finite-height guard trees for the six digit-word reformulations.
Untrusted generator; independent exact checker required for each leaf.
"""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import json,sys,time
p=Path(__file__).resolve().parents[1]/'2026-12-20-width'
cfg=json.load(open(p/'hazel.json'))
bans=set(cfg['bans'])|{'3211213112313','3211312112313','23132113121123',
                       '33132113121123','231321121311231','331321121311231'}
cap=F('4.31180159050316831821968748')
radius=int(sys.argv[1]) if len(sys.argv)>1 else 35
@lru_cache(maxsize=1<<18)
def bounds(w):
    if not w:return F(1,4),F(4,5)
    a,b=bounds(w[1:])
    return 1/(int(w[0])+b),1/(int(w[0])+a)
@lru_cache(maxsize=1<<16)
def legal(w):return not any(b in w for b in bans)

def tree(ctr,leftroot,rightroot):
    calls=leaves=0;maxdepth=0
    known={0:'3',**{i+1:d for i,d in enumerate(rightroot)},**{-i-1:d for i,d in enumerate(leftroot)}}
    def bad(l,r):
        w=l[::-1]+'3'+r
        if ctr==0:return not legal(w)
        start=ctr-len(l);mark=-start
        if any(known.get(start+i,d)!=d for i,d in enumerate(w)):return True
        if mark<0:return not legal(w)
        assert mark<len(w)
        return not legal(w[:mark][::-1]) or not legal(w[mark+1:])
    def visit(l,r):
        nonlocal calls,leaves,maxdepth
        calls+=1;maxdepth=max(maxdepth,len(l),len(r))
        if bad(l,r) or 3+bounds(l)[1]+bounds(r)[1]<=cap:
            leaves+=1;return '.'
        assert len(l)<radius or len(r)<radius,(l,r,ctr)
        if len(l)<=len(r):return 'L'+''.join(visit(l+d,r)for d in '123')
        return 'R'+''.join(visit(l,r+d)for d in '123')
    s=visit('','')
    return s,dict(calls=calls,leaves=leaves,max_depth=maxdepth)
manifest=[];results=[]
start=time.monotonic()
for side,left,right in [('B','',''),('R','111111','1231'),('L','1231','111111')]:
    for ctr in ([0] if side=='B' else range(1,radius+1)):
        enc,stats=tree(ctr,left,right);manifest.append(f'{side} {ctr} {enc}')
        results.append(dict(side=side,center=ctr,**stats))
        print(side,ctr,stats,flush=True)
out=Path(__file__).parent
(out/'guard17.txt').write_text('\n'.join(manifest)+'\n')
(out/'guard17-stats.json').write_text(json.dumps(dict(cap=str(cap),bans=sorted(bans),radius=radius,cases=len(results),calls=sum(r['calls']for r in results),leaves=sum(r['leaves']for r in results),max_depth=max(r['max_depth']for r in results),per_case=results),indent=2)+'\n')
print('done',len(results),sum(r['calls']for r in results),time.monotonic()-start)
