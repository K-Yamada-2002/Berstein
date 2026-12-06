import sys,json
from pathlib import Path
from itertools import product
from bisect import bisect_left,bisect_right
from fractions import Fraction as Q
src=sys.argv[1];code=Path(src).read_text()
# Preserve exactly the existing all-position guard as a predicate for each root.
aa,bb=code.split('out=[]\nfor p,q in pairs:\n',1)
body=bb.split('print(json.dumps(dict(radius=N',1)[0]
body=body[:body.rindex('    out.append')]
sys.argv=[src,'1313,21312,3131,31113','20','10933/2500']
exec(aa+'\ndef verified(p,q):\n'+body+'    return nodes,tested\n')
@cache
def edges(word):
 vals=(box(word+next_extreme(ctx(word),len(word)%2==0)),box(word+next_extreme(ctx(word),len(word)%2!=0)))
 return min(v[0] for v in vals),max(v[1] for v in vals)
vis=[]
windows=[('low',Q('4.37332'),Q('4.37345')),('seam',Q('4.37354458'),Q('4.37354486')),('north',Q('4.37360'),Q('4.373678'))]
for ell in (5,6,7):
 words=[''.join(p) for p in product(A,repeat=ell)]
 xs=sorted((*edges(p),p) for p in words if good(p) and ctx(p) in live)
 los=[a for a,b,p in xs];his=[b for a,b,p in xs];assert his==sorted(his)
 for k,lo,hi in windows:
  info=dict(window=k,length=ell,pairs=0,guarded=0,roots=[],not_old=0)
  for a,b,p in xs:
   x,y=bisect_left(his,lo-3-b),bisect_right(los,hi-3-a)
   for c,d,q in xs[x:y]:
    if p>q:continue
    info['pairs']+=1
    try:n,tested=verified(p,q)
    except AssertionError:continue
    info['guarded']+=1
    old=any((p.startswith(i) and q.startswith(j) or q.startswith(i) and p.startswith(j)) for i,j in [('111332','121321'),('111321','121331')])
    if not old:info['not_old']+=1
    info['roots'].append([p,q,float(3+a+c),float(3+b+d),n,tested,old])
  print(json.dumps(info),flush=True)
  vis.append(info)
Path('guard-parents.json').write_text(json.dumps(vis,indent=2)+'\n')
