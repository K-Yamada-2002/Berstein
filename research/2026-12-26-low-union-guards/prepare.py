from pathlib import Path
from fractions import Fraction as F
from itertools import product,combinations_with_replacement
from bisect import bisect_right
import sys,json,math
p=(Path(__file__).resolve().parents[1]/'repo/research/2026-12-20-width')
sys.path.insert(0,str(p))
from chart import Chart,digits,ratio_cuts,UNIT
from verify import Binding
def prepare(path,name,W,D,memory=1,group='23+12'):
 cfg=json.load(open(path)); rad=cfg['radius']; cap=F(cfg['safe_upper']); top=min(F('4.3117'),cap+F('0.006'))
 c=Chart(tuple(cfg['bans']),W,D,'2.42',memory=memory,group=group)
 n=2*c.n*c.n*W; table=['0 '+str(D)]*n
 b=Binding(c,table); out=Path(name);out.mkdir(exist_ok=True)
 c.write(out/'chart',64)
 (out/'geometry').write_text(f'{c.n}\n'+''.join(''.join('1' if j>=0 else '0' for j in row)+'\n' for row in c.edges))
 vals={}
 for k in range(max(4,rad),9):
  for w in map(''.join,product('12',repeat=k)):
   try: vals[w]=b.side(w)
   except (AssertionError,KeyError):continue
 b.side=lambda w:vals[w]
 # Cache real endpoint approximations during combinatorial search.
 v=[(w,a,float(a[2][1]),float(a[3][0]),float(a[4][0]))for w,a in vals.items()]
 results=[]
 for ia,(w,a,l,h,wd) in enumerate(v):
  for w2,z,l2,h2,wd2 in v[ia:]:
   if len(w)+len(w2)>15:continue
   L,H=3+l+l2,3+h+h2
   lo=max(L,float(cap)+1e-6);hi=min(H,float(top))
   if hi-lo<2e-6:continue
   r=min(wd,wd2)/max(wd,wd2)
   if r<0.13:continue
   if a[4][0]>=z[4][0]: x,y=a,z
   else:x,y=z,a
   # Must lie entirely in physical cutoff and bin; exact binding in final step.
   j=bisect_right(b.cuts,UNIT*F(r))-1
   if not 0<=j<W:continue
   row=(2*(x[0]*c.n+y[0])+(x[1]^y[1]))*W+j
   bins=[]
   # Prefer central atom and width balance; keep candidates of each row distinct.
   for t in range(D):
    z0=(D-t-1 if x[1] else t)/D;z1=z0+1/D
    pl,ph=L+(H-L)*z0,L+(H-L)*z1
    if lo<=pl<ph<=hi:
     score=(abs(t+.5-D*.5)/D + .18*(1-r) + .02*(len(w)+len(w2)-8))
     bins.append((score,t,pl,ph))
   if not bins:continue
   # Three nearest middle targets plus one edge on either side to sample local geometry.
   for score,t,pl,ph in sorted(bins)[:3]:
    table[row]=f'{t} {t+1}'
    try: pl,ph,data=next(b.bands(w,w2))
    except (AssertionError,StopIteration):continue
    finally:table[row]=f'0 {D}'
    if data['cell']!=row or pl<=cap or ph>=top:continue
    results.append(dict(score=score,pair=[w,w2],row=row,atom=t,r=float(r),lo=float(pl),hi=float(ph),guaranteed=data['guaranteed']))
 seen=set(); roots=[]
 for v in sorted(results,key=lambda v:v['score']):
  if (v['row'],v['atom']) in seen: continue
  seen.add((v['row'],v['atom']));roots.append(v)
  if len(roots)>=100:break
 print(name,'N',c.n,'rows',n,'rootcount',len(roots),'cap',str(cap))
 print(roots[:4])
 (out/'roots.json').write_text(json.dumps({'source':path,'cap':str(cap),'chart_states':c.n,'roots':roots,'W':W,'D':D,'group':group,'memory':memory},indent=2)+'\n')
 with (out/'rows').open('w')as f:f.write((f'0 {D}\n')*n)
 (out/'root-list').write_text(''.join(f"{r['row']} {r['atom']} {r['atom']+1}\n"for r in roots))
 # Shape support: for every legal K-digit path from every state shape interval, and every actual
 # fixed-prefix shape + shorter than K descendants, mark every cell touching the resulting enclosure.
 # For first comparison omit this optional narrowing; actual chart shape intervals already valid.
if __name__=='__main__':prepare(sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),*(map(int,sys.argv[5:6])))
