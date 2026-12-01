"""Construct a reversible sufficient tail language from exact upper comparisons."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
import json,sys
from point_guard import hull,arm,check_center
t=F(sys.argv[1]);r=int(sys.argv[2]);out=sys.argv[3]
model=[];near=[];stats=Counter()
todo=[("","")]
while todo:
    p,q=todo.pop();stats['nodes']+=1
    a,b=hull(p);c,d=hull(q)
    if 3+b+d<=t:stats['conclusive_allow']+=1;continue
    w=p[::-1]+'3'+q
    if 3+a+c>t:
        model.append(w);stats['conclusive_exclude']+=1
    elif len(p)==len(q)==r:
        near.append(w);stats['safe_side_exclude']+=1
    elif len(q)==r or (len(p)<r and b-a>=d-c):
        todo.extend((p+e,q)for e in '123')
    else:
        todo.extend((p,q+e)for e in '123')
base=set(model+near);base|={s[::-1]for s in base}
modes={};bylen={}
for w in sorted(base,key=lambda s:(len(s),s)):
    if any(w[j:j+k]in H for k,H in bylen.items() for j in range(len(w)-k+1)):continue
    bylen.setdefault(len(w),set()).add(w)
    modes[w]=1
assert set(modes)=={w[::-1]for w in modes}
from pathlib import Path
Path(out).write_text('\n'.join(sorted(modes))+'\n')
stat=dict(cap=str(t),radius=r,bans=len(modes),raw=stats)
if len(sys.argv)>4:
    fit=[]
    for i in Path(sys.argv[4]).read_text().splitlines():
        x=json.loads(i)
        if x['status']!='exact-positive':continue
        U=[p+q*(2+(2*r+1)//len(q))for p,q in zip(x['prefixes'],x['periods'])]
        if any(w in s for w in modes for s in U):continue
        L,R=[arm(p,q)for p,q in zip(x['prefixes'],x['periods'])]
        d=lambda k:3 if not k else L(-k-1) if k<0 else R(k-1)
        if any(check_center(d,k,r)[1]>t for k in range(-r,r+1) if k):continue
        fit.append(x['height'])
    stat['point_controls_compatible']=fit
print(json.dumps(stat))
