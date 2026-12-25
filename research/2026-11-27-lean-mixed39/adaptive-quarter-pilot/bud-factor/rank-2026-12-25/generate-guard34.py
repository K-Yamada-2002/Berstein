"""Untrusted width-34 guard-tree generator. The Lean tree checker
recomputes the rational bounds and every pruning condition."""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import json, sys
ref=Path(sys.argv[1])
cfg=json.loads(ref.read_text());bans=set(cfg['bans']);period='2313'*5
cap=F('4.31189978244994313001117328');radius=34
@lru_cache(None)
def bounds(w):
 if not w:return F(1,4),F(4,5)
 a,b=bounds(w[1:]);return 1/(int(w[0])+b),1/(int(w[0])+a)
def legal(w):return not any(b in w for b in bans)
def tree(ctr,leftroot,rightroot):
 calls=0;leaves=0
 known={0:'3',**{i+1:d for i,d in enumerate(rightroot)},**{-i-1:d for i,d in enumerate(leftroot)}}
 def bad(l,r):
  w=l[::-1]+'3'+r
  if ctr==0:return not legal(w) or period in w
  start=ctr-len(l);mark=-start
  if any(known.get(start+i,d)!=d for i,d in enumerate(w)):return True
  if mark<0:return not legal(w) or period in w
  assert mark<len(w)
  return not legal(w[:mark]) or not legal(w[mark+1:]) or period in w[mark+1:]
 def visit(l,r):
  nonlocal calls,leaves
  calls+=1
  if bad(l,r) or 3+bounds(l)[1]+bounds(r)[1]<=cap:
   leaves+=1;return '.'
  assert len(l)<radius or len(r)<radius, (l,r,ctr)
  if len(l)<=len(r):return 'L'+''.join(visit(l+d,r)for d in '123')
  return 'R'+''.join(visit(l,r+d)for d in '123')
 s=visit('','')
 return s,dict(calls=calls,leaves=leaves)
manifest=[];results=[]
for side,left,right in [('B','',''),('R','111111','1231'),('L','1231','111111')]:
 for ctr in ([0]if side=='B'else range(1,35)):
  enc,stats=tree(ctr,left,right);manifest.append(f'{side} {ctr} {enc}');results.append(dict(side=side,center=ctr,**stats))
out=Path(__file__).parent
(out/'guard34.txt').write_text('\n'.join(manifest)+'\n')
(out/'guard34-stats.json').write_text(json.dumps(dict(cap=str(cap),radius=radius,cases=len(results),calls=sum(r['calls']for r in results),leaves=sum(r['leaves']for r in results),per_case=results),indent=2)+'\n')
print(len(results),'cases',sum(r['calls']for r in results),'nodes')
