from pathlib import Path
from fractions import Fraction as F
from itertools import product,combinations_with_replacement
from functools import cache
import json,sys,subprocess
d=Path('research/2026-12-20-width')
sys.path.insert(0,str(d.resolve()))
from chart import Chart,digits
from maxima import maximum
B="1313 3131 21312 111312 213111 13121".split()
bans=tuple(sorted(set(B)|{w[::-1] for w in B}))
c=Chart(bans,419,208,'2.42',split=("11","12","21","111"),group='23')
maxima=maximum(bans); level=F(maxima["upper"])
@cache
def arm(w):
    i=c.index.get(c.key(digits(w)))
    if i is None:return None
    a,b=(c.lg.endpoint_outer(digits(w), lo) for lo in (True,False))
    l,h=a[1],b[0]
    return l,h,h-l
def root_words(n):
    return [(''.join(p),x) for p in product('123',repeat=n) if (x:=arm(''.join(p))) is not None]
roots={n:root_words(n) for n in range(4,8)}
receipts={}
for i,j in [(4,4),(4,5),(4,6),(5,5),(5,6),(6,6),(6,7),(7,7)]:
    opts=[]
    for (w,(l,h,u)),(v,(a,b,t)) in product(roots[i],roots[j]):
        if i==j and w>v:continue
        left,right=3+l+a,3+h+b
        if not left<level-F(1,10**24)<=level<right:continue
        ratio=min(u,t)/max(u,t)
        if ratio<F(1,10):continue
        opts.append((min(level-left,right-level),w,v,ratio,left,right))
    selected=[]
    for _,w,v,ratio,left,right in sorted(opts,reverse=True)[:16]:
        root=f'{w}/{v}'
        args=[str(level+F(1,10**12)),'24',root,','.join(bans)]
        p=subprocess.run([sys.executable,'-B','-S',str(d.parent/'2026-12-04-finite-guard/finite-guard.py'),*args],capture_output=True)
        check=json.loads(p.stdout)
        assert check['padding']['pairs']>0
        selected.append(dict(root=root,passed=check['passed'],positions=[q['position'] for q in check['near'] if not q['passed']],ratio=float(ratio),hull=[float(left),float(right)]))
    receipts[f'{i},{j}']=dict(candidates=len(opts),selected=selected)
print(json.dumps(dict(maximum=maxima,receipts=receipts),indent=2))
