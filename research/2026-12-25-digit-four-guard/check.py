"""Independent finite guard check using continuant matrices (not generator).
Requires every radius-35 case, exact leaf inequalities, no trailing data.
"""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import json,sys
HERE=Path(__file__).resolve().parent
R=35
BANS=('111213112','111312','1313','211312111','21131212','21131213','21213112',
      '213111','21312','31213112','3131','3211213112313','3211312112313',
      '23132113121123','33132113121123','231321121311231','331321121311231')
CAP=F('4.31180159050316831821968748')
@lru_cache(None)
def upper(w):
    a,b,c,d=1,0,0,1
    for x in w:
        z=int(x);a,b,c,d=b,a+z*b,d,c+z*d
    assert abs(a*d-b*c)==1
    # Both endpoints of the possible remote tail; inverse digit map
    # is monotone on each parity. All actual tails in [1/4,4/5].
    return max(F(a*t+b,c*t+d) for t in (F(1,4),F(4,5)))

def check(lines,bans=BANS,cap=CAP):
    spec=[('B',0,'','')]+[(s,c,l,r)for s,l,r in [('R','111111','1231'),('L','1231','111111')]for c in range(1,R+1)]
    assert len(lines)==len(spec)
    total=leaves=0;maxdepth=0
    for line,(side,ptr,lr,rr) in zip(lines,spec):
        ss,ct,tree=line.split();assert (ss,int(ct))==(side,ptr)
        pos=0
        def violation(l,r):
            # Index the local window by signed physical positions.
            word=l[::-1]+'3'+r
            if side=='B':return any(b in word for b in bans)
            start=ptr-len(l)
            for k,d in enumerate(word):
                n=start+k
                if n==0 and d!='3':return True
                if 1<=n<=len(rr) and d!=rr[n-1]:return True
                if -len(lr)<=n<=-1 and d!=lr[-n-1]:return True
            # Extract the two oriented arms, ignoring the marked 3.
            left=''.join(d for k,d in enumerate(word) if start+k<0)[::-1]
            right=''.join(d for k,d in enumerate(word) if start+k>0)
            return any(b in left or b in right for b in bans)
        def walk(l,r):
            nonlocal pos,total,leaves,maxdepth
            assert pos<len(tree)
            z=tree[pos];pos+=1;total+=1
            maxdepth=max(maxdepth,len(l),len(r))
            if z=='.':
                leaves+=1
                assert violation(l,r) or 3+upper(l)+upper(r)<=cap,('invalid leaf',side,ptr,l,r)
                return
            assert z in 'LR'
            assert len(l if z=='L' else r)<R,('depth',side,ptr)
            for d in '123':walk(l+d,r) if z=='L'else walk(l,r+d)
        walk('','');assert pos==len(tree)
    return dict(cases=len(spec),nodes=total,leaves=leaves,max_depth=maxdepth,cap=str(cap))
def reject(lines,**kwargs):
    try:check(lines,**kwargs)
    except (AssertionError,ValueError):return True
    raise AssertionError('malformed or inadequate manifest accepted')
def main():
    lines=(HERE/'guard17.txt').read_text().splitlines()
    r=check(lines)
    control=dict(false_bulk=reject(['B 0 .']+lines[1:]),
                 missing_near=reject(lines[:-1]),
                 trailing_token=reject([lines[0]+'.']+lines[1:]),
                 cap_too_low=reject(lines,cap=F('4.3118015905031683182196874')))
    r['negative_controls']=control
    print(json.dumps(r,indent=2))
if __name__=='__main__':
    assert __debug__
    main()
