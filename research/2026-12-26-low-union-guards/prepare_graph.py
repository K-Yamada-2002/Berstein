from pathlib import Path
from fractions import Fraction as F
from itertools import product
from bisect import bisect_right
import sys,json,os
p=Path(__file__).resolve().parents[1]/'repo/research/2026-12-20-width';sys.path.insert(0,str(p))
from chart import Chart,digits,UNIT,cf_matrix
from verify import Binding,inward
def image_word(w,I):
 p,a,q,b=cf_matrix(digits(w));return tuple(sorted((p+a*x)/(q+b*x)for x in I))
def sharp_guard_error(w):
 # Actual central residual begins with 3, background residual all 2s.
 a=image_word(w[::-1],(F(5,19),F(4,13)))
 b=image_word(w[::-1],image_word('2'*40,(F(0),F(1))))
 delta=max(abs(x-y)for x in a for y in b)
 # If even prefix, initial change is downward. Any later upward change
 # has at least one additional reciprocal contraction on J.
 return delta*(F(16,25)if len(w)%2==0 else 1)

def prepare(path,name,W,D,memory,group,split):
 cfg=json.load(open(path));cap=F(cfg['safe_upper']);top=min(F(os.environ.get('ROOT_TOP','4.3117')),cap+F('.006'));floor=F(os.environ.get('ROOT_MIN','0'))
 c=Chart(tuple(cfg['bans']),W,D,'2.42',memory=memory,group=group,split=tuple(split));print('chart N',c.n,'background',float(cap),flush=True)
 assert c.n<=100
 sharp=os.environ.get('GUARD_SHARP')=='1'
 n=2*c.n*c.n*W;table=[f'0 {D}']*n;b=Binding(c,table)
 out=Path(name);out.mkdir(exist_ok=True);c.write(out/'chart',64)
 (out/'geometry').write_text(f'{c.n}\n'+''.join(''.join('1'if j>=0 else '0'for j in row)+'\n'for row in c.edges))
 vals=[]
 L=max(map(len,c.bans))-1
 for k in range(3 if sharp else 4,9):
  for w in map(''.join,product('12',repeat=k)):
   # Any allowed root tail also follows an infinite all-2 past.
   x=c.lg.scan(digits(w));y=c.lg.scan(digits('2'*L+w))
   if x is None or y is None or c.labels[x]!=c.labels[y]:continue
   try:u=b.side(w)
   except (AssertionError,KeyError):continue
   _,_,q,_=cf_matrix(digits(w));guard=cap+(sharp_guard_error(w)if sharp else F(1,q*q))
   if guard>=top:continue
   vals.append((w,u,guard,float(u[2][1]),float(u[3][0]),float(u[4][0]),float(guard)))
 print('safe prefixes',len(vals),flush=True)
 b.side=lambda w:{x[0]:x[1]for x in vals}[w] # exact binding only few final cases
 found=[]
 for ia,(w,u,c0,l,h,a,g0) in enumerate(vals):
  for v,z,c1,l2,h2,bw,g1 in vals[ia:]:
   if len(w)+len(v)>15:continue
   low=max(3+l+l2,g0+1e-8,g1+1e-8,float(floor));high=min(3+h+h2,float(top))
   if high-low<1e-6:continue
   ratio=min(a,bw)/max(a,bw)
   if ratio<.13:continue
   x,y=(u,z)if u[4][0]>=z[4][0]else (z,u)
   k=bisect_right(b.cuts,UNIT*F(ratio))-1
   if not 0<=k<W:continue
   row=(2*(x[0]*c.n+y[0])+(x[1]^y[1]))*W+k
   expect=(3+l+l2,3+h+h2);opts=[]
   for a0 in range(D):
    t=(D-a0-1 if x[1] else a0)/D
    ll=expect[0]+(expect[1]-expect[0])*t;hh=ll+(expect[1]-expect[0])/D
    if low<=ll<hh<=high:
     score=abs(a0+.5-D*.5)/D+.18*(1-ratio)+.015*(len(w)+len(v)-8)
     opts.append((score,a0))
   if not opts:continue
   for score,a0 in sorted(opts)[:2]:
    table[row]=f'{a0} {a0+1}'
    try:ll,hh,data=next(b.bands(w,v))
    except (AssertionError,StopIteration):continue
    finally:table[row]=f'0 {D}'
    if data['cell']!=row or not max(c0,c1)<ll<hh<top:continue
    found.append(dict(score=score,pair=[w,v],row=row,atom=a0,r=ratio,lo=float(ll),hi=float(hh),guard=inward(max(c0,c1),True,31),guaranteed=data['guaranteed']))
 seen=set();R=[]
 for x in sorted(found,key=lambda r:r['score']):
  if (x['row'],x['atom'])in seen:continue
  seen.add((x['row'],x['atom']));R.append(x)
  if len(R)>=100:break
 with (out/'rows').open('w')as f:f.write((f'0 {D}\n')*n)
 (out/'roots.json').write_text(json.dumps({'source':path,'cap':str(cap),'chart_states':c.n,'roots':R,'W':W,'D':D,'group':group,'memory':memory,'split':split,'guard_method':'delta'if sharp else 'denominator'},indent=2)+'\n')
 (out/'root-list').write_text(''.join(f"{r['row']} {r['atom']} {r['atom']+1}\n"for r in R))
 print('rootcount',len(R),'top',R[:4],flush=True)
if __name__=='__main__':prepare(sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),sys.argv[6],sys.argv[7:])
