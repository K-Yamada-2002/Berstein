"""Construct exact 9-local SFT chart and physical root candidates.
Only guarded physical bands are listed; no closure is claimed.
"""
import json,sys,subprocess,os
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from functools import lru_cache
from bisect import bisect_right
here=Path(__file__).resolve().parent; repo=Path(os.environ['BERSTEIN_REPO'])
sys.path.insert(0,str(repo/'research/2026-12-20-width'))
from chart import Chart,digits,UNIT,ratio_cuts,cf_matrix
from verify import inward
cfg=json.loads((here/'safe-envelope-9-sym.json').read_text());bans=cfg['bans']
target=F('4.311899782449943131');threshold=F('4.31184')
W,D,T=80,192,64
c=Chart(tuple(bans),W,D,'2.42',memory=1,group='23+12')
@lru_cache(None)
def side(w):
 z=digits(w);state=c.key(z)
 if state not in c.index:return None
 i=c.index[state];_,_,d,r=cf_matrix(z)
 lo,hi=c.shapes[i];
 if not(lo*d<=r*UNIT<=hi*d):return None
 a,b=(c.lg.endpoint_outer(z,low)for low in(True,False))
 width=(b[0]-a[1],b[1]-a[0]);assert 0<width[0]<=width[1]
 return i,len(w)%2,a,b,width
cuts=ratio_cuts(W,1,c.scale)
def bands(w,v):
 x=side(w);y=side(v)
 if x is None or y is None:return
 if x[4][0]<y[4][0]:x,y=y,x
 i,p,m,M,u=x;j,q,a,A,t=y
 lo,hi=(F(1),F(1))if w==v else (t[0]/u[1],t[1]/u[0])
 k=bisect_right(cuts,UNIT*lo)-1
 if lo==hi==1:k-=1
 if not(0<=k<W and lo<=hi<=F(cuts[k+1],UNIT)):return
 idx=(2*(i*c.n+j)+(p^q))*W+k
 # normalized physical interval at each atomic height; parity reverses
 # its indexing, matching existing Binding.bands exactly.
 m0=m[1]+a[1];M0=M[1]+A[1];m1=m[0]+a[0];M1=M[0]+A[0]
 # Float prefilter for atom index, followed by exact projection.
 frac=float((target-3-m0)/(M0-m0))*D
 candidates={int(frac)+x for x in (-2,-1,0,1,2)}
 for b in sorted(candidates):
  if not(0<=b<D):continue
  l,h=F(b,D),F(b+1,D)
  L=3+(1-l)*m0+l*M0;H=3+(1-h)*m1+h*M1
  if threshold<L<=target<=H:
   atom=D-1-b if p else b
   yield dict(pair=[w,v],row=idx,atom=atom,band=[str(L),str(H)],dec=[inward(L,True,24),inward(H,False,24)],ratio=[str(lo),str(hi)],width=float(H-L),gain=float(target-L))
def main():
 c.write(here/'chart',T)
 (here/'full.rows').write_text(f'0 {D}\n'*(2*c.n*c.n*W))
 old=json.loads((here/'config.json').read_text());pairs={tuple(r['pair'])for r in old['roots']}
 pairs.add(('1212','11211'));pairs.add(('112','1212'))
 # All short legal prefixes. Approximate raw sum/ratio solely to reject
 # obviously irrelevant pairs before exact root binding.
 ws=[]
 for l in range(2,7):
  for p in product('123',repeat=l):
   w=''.join(p);z=side(w)
   if z:ws.append((w,float(z[2][0]),float(z[3][1]),float(z[4][0])))
 for i,(w,l,h,u)in enumerate(ws):
  if l>float(target-3):continue
  for v,a,b,t in ws[i:]:
   if l+a<=float(target-3)<=h+b and min(t,u)/max(t,u)>=float(F(cuts[0],UNIT))*0.999999:
    pairs.add((w,v))
 rows=[r for w,v in sorted(pairs)for r in (bands(w,v)or())]
 rows.sort(key=lambda x:(-x['gain'],-x['width'],x['pair']))
 (here/'candidate-roots.json').write_text(json.dumps(dict(state_count=c.n,base_bans=bans,n=len(rows),roots=rows[:100]),indent=2))
 print('candidate roots',len(rows),'top',rows[:5],flush=True)
 # Try distinct root word pairs in descending gain (do not duplicate reversals).
 seen=set();guards=[];guarddir=repo/'research/2026-12-04-finite-guard'
 for r in rows:
  key=tuple(sorted(r['pair']))
  if key in seen:continue
  seen.add(key)
  if len(seen)>12:break
  args=[str(threshold),'24','/'.join(r['pair']),','.join(bans)]
  py=subprocess.run([sys.executable,'-B','-S',str(guarddir/'finite-guard.py'),*args],capture_output=True,text=True)
  js=subprocess.run(['node',str(guarddir/'check-directed.mjs'),*args],capture_output=True,text=True)
  try:P=json.loads(py.stdout);J=json.loads(js.stdout)
  except json.JSONDecodeError:
   print('guard failed decode',r['pair'],py.stderr,js.stderr,flush=True);continue
  if P['passed']and J['passed']:
   r=dict(r);r['guard']=True
   (here/('guard-'+'-'.join(r['pair'])+'-python.json')).write_text(json.dumps(P,indent=2))
   (here/('guard-'+'-'.join(r['pair'])+'-node.json')).write_text(json.dumps(J,indent=2))
   guards.append(r);print('guard accepted',r['pair'],r['row'],r['atom'],r['dec'],flush=True)
   if len(guards)>=3:break
  else:print('guard rejected',r['pair'],flush=True)
 (here/'guarded-roots.json').write_text(json.dumps(guards,indent=2))
if __name__=='__main__':main()
