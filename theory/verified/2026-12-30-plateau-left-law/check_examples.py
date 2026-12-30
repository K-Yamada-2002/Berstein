"""Independent exact endpoint orientation, exclusion, and seam checks.
Uses already reviewed standalone rational routines from the largest-gap audit;
literal new gap inputs are from pinned PR #152 endpoint-laws/example.md.
No import of owner code.
"""
from pathlib import Path
import sys,json
from math import isqrt
from fractions import Fraction as F
here=Path(__file__).resolve().parent
audit = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else here.parent.parent.parent / 'research/2026-12-28-codex-audit'
sys.path.insert(0,str(audit))
from audit_pr152_largest import (DATA,mat,height,arm_text,exact_bound,window_search,arm_algebraic,seam_guard,periodic_exact,qsign)
NEW=((('12134431','131312131311'),('13123122131312','12131312')),(('12134443113131','213131113131'),('13123123313121','313111313121')))
def dev(pair,i,side,hi,prefix=12,context=18):
    h,p=pair[i];w=arm_text(h,p);other=arm_text(*pair[1-i],context)[::-1]+'3'
    assert len(p)%2==0
    checked=[]
    def close(word,k=0):
        low=max(height(word,j)[0] for j in range(len(word)))
        if low>hi:checked.append(low-hi);return True
        return k<2 and all(close(word+d,k+1) for d in '1234')
    for n in range(prefix,len(h)+context+len(p)):
        for d in '1234':
            increase=(d<w[n] if n%2==0 else d>w[n])
            decrease=(d>w[n] if n%2==0 else d<w[n])
            if (increase if not side else decrease):
                assert close((other+w[:n])[-context:]+d),(pair,n,d)
    return dict(leaves=len(checked),minimum_margin=str(min(checked)))
def pure_pad(lo):
    p='31312121'; vals=periodic_exact(p,103037);top=vals[0]
    ties=[j for j,(a,b) in enumerate(vals) if qsign(a-top[0],b-top[1],103037)==0]
    assert ties==[0,2] and all(qsign(top[0]-a,top[1]-b,103037)>=0 for a,b in vals)
    # Any padded repetition from the chosen rotation has strictly smaller
    # left tail at either tie (1->2, even prefix) and right tail (3->2, odd).
    assert p[-1]=='1' and p[0]=='3'
    for j in ties:assert j%2==0 and (len(p)-1-j)%2==1
    k=18;s=p*12;pad='2'*(2*k);word=pad+s+pad
    vals=[height(word[j-k:j+k+1],k)[1] for j in range(k,len(word)-k)
          if not (len(pad)<=j<len(pad)+len(s) and (j-len(pad))%len(p) in ties)]
    assert max(vals)<lo
    return dict(ties=ties,other_count=len(vals),other_cap=str(max(vals)))
res=[]
for rank,pair in enumerate([*DATA,NEW],1):
    alo,ahi=exact_bound(pair[0]);blo,bhi=exact_bound(pair[1]);assert ahi<blo
    # Strictly larger finite cap; all change exclusions and upper guards
    # are tested against this cap or strict lower bound, not a rounded equality.
    assert 4.1<alo<ahi<blo<bhi<F('4.528')
    cap=bhi+F(1,10**15);low=alo-F(1,10**15)
    pfx=14 if rank==5 else 12
    targets={}
    for side,end in enumerate(pair):
        a,b=(arm_text(*t,pfx) for t in end)
        v=a[::-1]+'3'+b
        targets[v]=side;targets[v[::-1]]=side
    rows,counts=window_search(low,cap,17)
    shrink=17-pfx
    actual={w[shrink:-shrink] for w in rows}
    assert actual==set(targets),(rank,len(actual),targets,actual)
    tests=[];algebra=[]
    for side,end in enumerate(pair):
        for i,arm in enumerate(end):
            rad=103037 if (rank,side)==(1,0) or (rank,side,i)==(5,0,1) else 49321
            aa,bb=arm_algebraic(*arm,rad)
            assert bb
            h,p=arm;av,bv,cv,dv=mat(p);assert av*dv-bv*cv==1
            assert p[::-1] in p*2 # cycle is reversible up to rotation
            algebra.append([side,i,rad,str(aa),str(bb),av+dv])
            tests.append(dev(end,i,side,cap,pfx))
    if rank==5:
        assert all(isqrt(d)**2<d for d in (49321,103037,49321*103037))
        left=algebra[:2];right=algebra[2:]
        assert (3+sum(F(x[3]) for x in left),F(left[0][4]),F(left[1][4]))==(F(14897869529071335,3295007670499246),F(-4,535858471),F(-1,6149026))
        assert 3+sum(F(x[3]) for x in right)==F(7910582823919640473,1749630386671209705)
        assert sum(F(x[4]) for x in right)==F(39188975192,1749630386671209705)
    guards=[pure_pad(low) if rank==1 else seam_guard(pair[0],low),seam_guard(pair[1],low)]
    res.append(dict(rank=rank,radius=17,prefix=pfx,counts=counts,oriented_prefixes=sorted(actual),
                    deviation_checks=tests,guards=guards,arm_algebra=algebra,
                    gap_lo_bracket=[str(alo),str(ahi)],gap_hi_bracket=[str(blo),str(bhi)],cap=str(cap)))
print(json.dumps(res,indent=2))
