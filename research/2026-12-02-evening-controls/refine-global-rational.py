"""Exact rival counterexamples refine necessary bans; no cap is an exclusion."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'research/2026-12-01-rational-state'))
from rational_cf_product import main
from point_guard import run,arm,hull
source=sys.argv[1];cap=int(sys.argv[2]); rounds=int(sys.argv[3]);r=32
old=json.loads(Path(source).read_text().splitlines()[0]); T=F(old['height']); bans=set(old['bans'])
for i in range(rounds):
 z=main(str(T),tuple(sorted(bans)),'/',cap,True)
 z['round']=i
 if z['status']!='exact-positive':
  print(json.dumps(z),flush=True);break
 a=run(z,r);z['independent_guard']=a
 if not a['violations'] and not a['inconclusive'] and 'separator'in a:
  z['spectrum_confirmed']=True;print(json.dumps(z),flush=True);break
 L,R=(arm(p,q)for p,q in zip(z['prefixes'],z['periods']))
 def d(k):return str(3 if not k else L(-k-1) if k<0 else R(k-1))
 new=set()
 for k in a['sample_rivals']:
  if d(k)!='3':continue
  p=''.join(d(k-j)for j in range(1,r+1));q=''.join(d(k+j)for j in range(1,r+1))
  if 3+hull(p)[0]+hull(q)[0]<=T:continue
  while True:
   candidate=[(x,y) for x,y in ((p[:-1],q),(p,q[:-1]))if (x,y)!=(p,q) and 3+hull(x)[0]+hull(y)[0]>T]
   if not candidate:break
   p,q=max(candidate,key=lambda z:sum(hull(w)[0]for w in z))
  w=p[::-1]+'3'+q
  assert w not in bans
  new|={w,w[::-1]}
 z['new_necessary_bans']=sorted(new);print(json.dumps(z),flush=True)
 if not new:break
 bans|=new
