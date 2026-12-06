"""Exact positive Cantor product inside a narrow window; no interval inference."""
from fractions import Fraction as Q
from functools import cache
from collections import defaultdict
from pathlib import Path
import json,sys,time
from point_guard import hull,check_center
from audit_rational_lasso import mat
a,b=map(Q,sys.argv[1:3]);full=Path(sys.argv[3]).read_text().split()
bad={w for w in full if any(d=='3' and 3+hull(w[:k][::-1])[0]+hull(w[k+1:])[0]>b for k,d in enumerate(w))}
start=time.monotonic(); R=25
pad='2'*52
@cache
def denom(w):return mat(w)[3]
for phase in range(9):
    B=defaultdict(set)
    for w in bad:B[len(w)].add(w)
    N=max(B)
    @cache
    def core(p,q):
        w=p[::-1]+'3'+q
        return all(not any(w[j:j+k]in v for j in range(len(w)-k+1))for k,v in B.items())
    @cache
    def suffix(w):return all(w[-k:]not in v for k,v in B.items())
    stacks=[('','')];visited=0;offender=set();cands=0
    while stacks:
        p,q=stacks.pop();visited+=1
        ll,lh=hull(p);rl,rh=hull(q)
        lo,hi=3+ll+rl,3+lh+rh
        if hi<a or b<lo:continue
        if visited>65000 or len(p)+len(q)>100:
            print(json.dumps(dict(status='capped-no-conclusion',round=phase,visits=visited,inside_boxes=cands)),flush=True);break
        if a<=lo and hi<=b:
            cands+=1
            # A real 3 lies only within these two concrete prefixes and the
            # fixed mark. Every window around such a 3 is unchanged if the
            # 52-digit pad is followed by arbitrary binary digits.
            d=lambda k: 3 if k==0 else int((p if k<0 else q)[abs(k)-1]) if abs(k)<=len(p if k<0 else q) else 2
            sites=[k for k in range(-len(p),len(q)+1)if k and d(k)==3]
            caps=[(k,*check_center(d,k,R)) for k in sites]
            U=max((x[2] for x in caps),default=Q(43,12))
            if U<lo:
                print(json.dumps(dict(status='guarded-binary-product',interval=[str(a),str(b)],prefixes=[p,q],
                    pad='2'*52,outer=[str(lo),str(hi)],rival_upper=str(U),round=phase,visits=visited,
                    old_necessary=len(bad),seconds=time.monotonic()-start)),flush=True)
                sys.exit(0)
            for k,L,H in caps:
                if L<=b:continue
                # The local word is learned only if it lies in already consumed
                # concrete prefixes, not in the optionally padded extension.
                rmax=min(R,k+len(p),len(q)-k)
                for r in range(1,rmax+1):
                    if check_center(d,k,r)[0]>b:
                        v=''.join(str(d(k+j))for j in range(-r,r+1))
                        offender.update((v,v[::-1]));break
            if offender-bad:break
        if denom(p)<=denom(q):
            for z in '123':
                if suffix(p+z)and core((p+z)[:N],q[:N]):stacks.append((p+z,q))
        else:
            for z in '123':
                if suffix(q+z)and core(p[:N],(q+z)[:N]):stacks.append((p,q+z))
    if not offender-bad:
        print(json.dumps(dict(status='no-product-found',round=phase,visits=visited,inside_boxes=cands,seconds=time.monotonic()-start)));break
    bad|=offender
else: print(json.dumps(dict(status='round-cap',seconds=time.monotonic()-start)))
