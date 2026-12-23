"""Scan physical roots for candidate bands, then prove guards (not closure)."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import json,sys,subprocess
sys.path.insert(0,'research/2026-12-20-width')
from chart import Chart
from verify import Binding,inward
mode=sys.argv[1];path=Path(sys.argv[2])
if mode=='alt13':
 cfg=json.load(open(path.parent/'config.json'))
 B=cfg['bans'];c=Chart(B,120,192,'2.42',memory=1,group='23+12')
 LOW,HIGH=F('4.310024232489481490'),F('4.311899782449943131')
elif mode=='waveA':
 cfg=json.load(open(path.parent/'config.json'))
 B=cfg['bans'];c=Chart(B,80,96,'2.42',memory=1,group='23+12')
 LOW,HIGH=F('4.301491566896770'),F('4.311899782449943131')
elif mode=='cp26':
 B="11131112 11131113 1312 1313 21113111 2131 31113111 3131".split()
 c=Chart(B,64,64,'2.42',split=('11','12','21','111'))
 LOW,HIGH=F('4.242642'),F('4.27')
elif mode=='tiny':
 B="111312 12131 13121 1313 213111 21312 3131".split()
 c=Chart(B,32,64,'2.42',memory=1,group='23+12')
 LOW,HIGH=F('4.299849406471463'),F('4.311899782449943136')
elif mode=='hub':
 B="111312 12131 13121 1313 213111 21312 3131".split()
 c=Chart(B,80,64,'2.42',split=('11','12','21','111'))
 LOW,HIGH=F('4.299849406471463'),F('4.311899782449943136')
else:raise ValueError(mode)
b=Binding(c,path.read_bytes().splitlines())
active={i//(2*c.width)//c.n for i,row in enumerate(b.rows)if row.strip()}
items=[]
for n in range(3,7):
 for v in product('123',repeat=n):
    w=''.join(v)
    try:s=b.side(w)
    except (AssertionError,TypeError):continue
    if s[0] not in active:continue
    items.append((w,s,float(s[2][0]),float(s[3][1]),float(s[4][0])))
print('physical words',len(items),file=sys.stderr,flush=True)
def band(p,m,M,a,A,l,h):
 if p:l,h=c.grid-h,c.grid-l
 return (3+((c.grid-l)*(m[1]+a[1])+l*(M[1]+A[1]))/c.grid,
         3+((c.grid-h)*(m[0]+a[0])+h*(M[0]+A[0]))/c.grid)
res=[]
for ii,(w,x,xlo,xhi,xw) in enumerate(items):
 for (v,y,ylo,yhi,yw) in items[ii:]:
    if xlo+ylo+3>=float(HIGH)+1e-12 or xhi+yhi+3<=float(LOW)-1e-12:continue
    if min(xw,yw)/max(xw,yw)<.088:continue
    X,Y=(x,y) if x[4][0]>=y[4][0] else (y,x)
    i,p,m,M,u=X;j,q,a,A,t=Y
    lo,hi=(F(1),F(1)) if w==v else (t[0]/u[1],t[1]/u[0])
    try:idx,k,runs=b.cell(i,p,j,q,lo,hi)
    except AssertionError:continue
    for left,right in runs:
      l,h=band(p,m,M,a,A,left,right);lower=max(LOW,l);upper=min(HIGH,h)
      if lower>=upper:continue
      atoms=[]
      for atom in range(left,right):
        x0,y0=band(p,m,M,a,A,atom,atom+1)
        if LOW<=x0<y0<=HIGH:atoms.append((atom,x0,y0))
      if not atoms:continue
      j0,l0,h0=atoms[len(atoms)//2]
      res.append((upper-lower,w,v,idx,left,right,j0,l0,h0,lower,upper))
print('candidate runs',len(res),file=sys.stderr,flush=True)
res.sort(reverse=True)
seen=set();out=[]
for width,w,v,idx,l,h,j,l0,h0,lower,upper in res:
 if(w,v)in seen:continue
 seen.add((w,v))
 if len(seen)>25:break
 guard=subprocess.run([sys.executable,'-B','-S','research/2026-12-04-finite-guard/finite-guard.py',str(LOW), '24',w+'/'+v,','.join(B)],capture_output=True,text=True)
 passed=guard.returncode==0
 out.append(dict(pair=[w,v],row=idx,run=[l,h],seed=[idx,j,j+1],
                 candidate=[inward(lower,True,24),inward(upper,False,24)],
                 atom=[inward(l0,True,24),inward(h0,False,24)],guard=passed))
 print('root',w,v,'seed',idx,j,'guard',passed,file=sys.stderr,flush=True)
 if len([x for x in out if x['guard']])>=8:break
print(json.dumps(out,indent=2))
