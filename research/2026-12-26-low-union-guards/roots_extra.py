from pathlib import Path
from fractions import Fraction as F
from itertools import product
from bisect import bisect_right
import sys,json
p=Path(__file__).resolve().parents[1]/'repo/research/2026-12-20-width'
sys.path.insert(0,str(p))
from chart import Chart,digits,ratio_cuts,UNIT,cf_matrix,cf_outer
from verify import Binding,inward
def f_apply(w,x):
 p,a,q,b=cf_matrix(digits(w));return (p+a*x)/(q+b*x)
def im(w,b):
 x,y=map(lambda t:f_apply(w,t),b);return min(x,y),max(x,y)
def main(name):
 d=Path(name);j=json.load(open(d/'roots.json'));cfg=json.load(open(j['source']));rad=cfg['radius'];cap=F(cfg['safe_upper']);top=min(F('4.3117'),cap+F('.006'))
 W,D=j['W'],j['D'];c=Chart(tuple(cfg['bans']),W,D,'2.42',memory=j['memory'],group=j['group'])
 table=['0 '+str(D)]*(2*c.n*c.n*W);b=Binding(c,table);Vs=[]
 for k in range(rad,7):
  for w in map(''.join,product('123',repeat=k)):
   if w[0]!='1':continue # at height>4.29 at least one tail must begin with 1; prioritize both.
   try:u=b.side(w)
   except (AssertionError,KeyError):continue
   st=c.lg.scan(digits(w));tail=[cf_outer(c.lg.extremal_tail(st,low).digits(70))for low in (True,False)]
   ext=(tail[0][0],tail[1][1]);out=[]
   for i,di in enumerate(w):
    if di!='3':continue
    # Exact outgoing tail conditioned on full fixed word, then incoming opposite root.
    q=w[i+1:];r=w[:i][::-1]+'3'
    h=im(q,ext)[1]
    out.append((i,r,h))
   # For ranking, precompute actual old root data and float bounds.
   Vs.append((w,u,out,float(u[2][1]),float(u[3][0]),float(u[4][0])))
 print('prefixes',len(Vs),flush=True)
 vals={w:u for w,u,*_ in Vs};b.side=lambda w:vals[w]
 def guardf(L,R):
  # Float prefilter only. Exact guard below.
  w,u,out,l,h,_=L
  r0=R[3];r1=R[4]
  g=float(cap)
  for _,r,b0 in out:
   x,y=f_apply(r,F(r0)),f_apply(r,F(r1))
   g=max(g,3+float(b0)+max(float(x),float(y)))
  return g
 res=[]
 seen=set()
 for ia,L in enumerate(Vs):
  w,u,out,l,h,wd=L
  for R in Vs[ia:]:
   v,z,out2,l2,h2,wd2=R
   if not(out or out2) or len(w)+len(v)>12:continue
   L0,H0=3+l+l2,3+h+h2
   low=max(L0,float(cap)+1e-6);high=min(H0,float(top))
   if high-low<2e-6:continue
   r=min(wd,wd2)/max(wd,wd2)
   if r<0.15:continue
   g=max(guardf(L,R),guardf(R,L))
   if g>=high-1e-6:continue
   low=max(low,g+1e-7)
   if u[4][0]>=z[4][0]:x,y=u,z
   else:x,y=z,u
   k=bisect_right(b.cuts,UNIT*F(r))-1
   if not 0<=k<W:continue
   row=(2*(x[0]*c.n+y[0])+(x[1]^y[1]))*W+k
   good=[]
   for a in range(D):
    t=(D-a-1 if x[1] else a)/D
    ll=L0+(H0-L0)*t;hh=ll+(H0-L0)/D
    if low<=ll<hh<=high:
     # Prefer strong branching states, balanced widths, centered targets.
     branches=sum(j>=0 for st in (x[0],y[0])for j in c.edges[st])
     score=abs(a+.5-D*.5)/D+.18*(1-r)+.03*(6-branches)+.01*(len(w)+len(v)-2*rad)
     good.append((score,a))
   if not good:continue
   score,a=min(good)
   if (row,a) in seen:continue
   seen.add((row,a));table[row]=f'{a} {a+1}'
   try:ll,hh,dat=next(b.bands(w,v))
   except (AssertionError,StopIteration):continue
   finally:table[row]=f'0 {D}'
   if dat['cell']!=row:continue
   # All exact guards for actual finite defect other 3s.
   G=[]
   for source,opposite in [(L,R),(R,L)]:
    _,uu,out,*_=source;_,vv,*_=opposite
    for idx,r,hx in out:
     up=3+hx+im(r,(vv[2][0],vv[3][1]))[1];G.append(up)
   bound=max([cap]+G)
   if not bound<ll<hh<top:continue
   res.append(dict(score=score,pair=[w,v],row=row,atom=a,r=r if isinstance(r,float)else min(wd,wd2)/max(wd,wd2),lo=float(ll),hi=float(hh),guaranteed=dat['guaranteed'],guard=inward(bound,True,31),fixed_caps=[inward(x,True,31)for x in G]))
 res.sort(key=lambda r:r['score']);q=[];groups=set()
 # Keep diverse normalized state pair so root screening is not just many adjacent atoms.
 for r in res:
  g=r['row']//W
  if g in groups:continue
  groups.add(g);q.append(r)
  if len(q)>=100:break
 print('guarded roots',len(res),'distinct normalized groups',len(groups),'selected top:',q[:8],flush=True)
 (d/'extra-roots.json').write_text(json.dumps(q,indent=2)+'\n')
 (d/'extra-root-list').write_text(''.join(f"{r['row']} {r['atom']} {r['atom']+1}\n" for r in q))
if __name__=='__main__':main(sys.argv[1])
