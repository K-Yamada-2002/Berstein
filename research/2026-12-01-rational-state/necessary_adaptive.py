"""Exact necessary windows, along a branch-pruned search instead of all words."""
from fractions import Fraction as Q
import json,sys
from pathlib import Path
from point_guard import hull
t=Q(sys.argv[1]);r=int(sys.argv[2]);output=Path(sys.argv[3])
assert Q(43,12)<t<Q(22,5)
stack=[('','')];bad=set();visited=uncertain=0
while stack:
    p,q=stack.pop();visited+=1
    a,b=hull(p);c,d=hull(q)
    if 3+b+d<=t:continue
    if 3+a+c>t:
        w=p[::-1]+'3'+q
        bad.update((w,w[::-1]))
    elif len(p)==len(q)==r:
        uncertain+=1
    elif len(q)==r or (len(p)<r and b-a>=d-c):
        stack.extend((p+x,q)for x in '123')
    else:
        stack.extend((p,q+x)for x in '123')
subs={}
for w in sorted(bad,key=lambda s:(len(s),s)):
    if not any(w[i:i+k]in v for k,v in subs.items()for i in range(len(w)-k+1)):
        subs.setdefault(len(w),set()).add(w)
W=set().union(*subs.values())
assert W=={w[::-1]for w in W}
output.write_text('\n'.join(sorted(W))+'\n')
print(json.dumps(dict(height=str(t),depth=r,visited=visited,ambiguous=uncertain,minimal_bans=len(W))))
