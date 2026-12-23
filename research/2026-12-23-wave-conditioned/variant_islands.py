from pathlib import Path
from fractions import Fraction as F
from itertools import product
import json,sys,subprocess,types
sys.path.insert(0,'research/2026-12-20-width')
from chart import Chart,UNIT,ratio_cuts,digits
from verify import Binding,inward
B="111312 12131 13121 1313 213111 21312 3131".split()
c=Chart(B,48,64,'2.42',memory=1,group='23');W=Path('work/wave_dual')
rows=Path(sys.argv[1]).read_bytes().splitlines()
f=(W/'variant.map').read_text().splitlines();N=int(f[0]);fam=[list(map(int,l.split()))[1:]for l in f[1:]]
chart=(W/'variant.chart').read_text().splitlines();shapes=[tuple(map(int,l.split()[3:5]))for l in chart[1:1+N]]
bind=object.__new__(Binding);bind.chart=types.SimpleNamespace(n=N,width=48,grid=64,scale='2.42');bind.rows=rows;bind.slots=1;bind.cuts=ratio_cuts(48,1,'2.42')
bind0=object.__new__(Binding);bind0.chart=c
items=[]
for n in range(3,7):
 for v in product('123',repeat=n):
   word=''.join(v)
   try:s=bind0.side(word)
   except(AssertionError,TypeError):continue
   r=F(0)
   for a in digits(word):r=1/(a+r)
   for i in fam[s[0]]:
     lo,hi=shapes[i]
     if F(lo,UNIT)<=r<=F(hi,UNIT):
       x=(i,*s[1:]);items.append((word,x,float(x[2][0]),float(x[3][1]),float(x[4][0]),s[0]))
LOW,HIGH=F('4.299849406471463'),F('4.311899782449943136')
def band(p,m,M,a,A,l,h):
 if p:l,h=64-h,64-l
 return (3+((64-l)*(m[1]+a[1])+l*(M[1]+A[1]))/64,
         3+((64-h)*(m[0]+a[0])+h*(M[0]+A[0]))/64)
res=[]
for ii,(w,x,xlo,xhi,xw,ib)in enumerate(items):
 for v,y,ylo,yhi,yw,jb in items[ii:]:
  if x[0]==ib and y[0]==jb:continue # prioritize actual geometric substate
  if xlo+ylo+3>=float(HIGH)+1e-12 or xhi+yhi+3<=float(LOW)-1e-12:continue
  if min(xw,yw)/max(xw,yw)<.088:continue
  X,Y=(x,y)if x[4][0]>=y[4][0]else(y,x)
  i,p,m,M,u=X;j,q,a,A,t=Y
  lo,hi=(F(1),F(1))if w==v else(t[0]/u[1],t[1]/u[0])
  try:idx,k,runs=bind.cell(i,p,j,q,lo,hi)
  except AssertionError:continue
  for l,h in runs:
   a0,b0=band(p,m,M,a,A,l,h);L=max(LOW,a0);H=min(HIGH,b0)
   if L>=H:continue
   ok=[]
   for z in range(l,h):
     p0,q0=band(p,m,M,a,A,z,z+1)
     if LOW<=p0<q0<=HIGH:ok.append((z,p0,q0))
   if not ok:continue
   z,p0,q0=ok[len(ok)//2]
   res.append((H-L,w,v,idx,l,h,z,p0,q0,L,H,x[0],y[0]))
res.sort(reverse=True);out=[];seen=set()
for width,w,v,idx,l,h,z,p0,q0,L,H,i,j in res:
 if(w,v,i,j)in seen:continue
 seen.add((w,v,i,j))
 if len(seen)>25:break
 guard=subprocess.run([sys.executable,'-B','-S','research/2026-12-04-finite-guard/finite-guard.py',str(LOW),'24',w+'/'+v,','.join(B)],capture_output=True)
 passed=guard.returncode==0
 out.append(dict(pair=[w,v],states=[i,j],seed=[idx,z,z+1],run=[l,h],candidate=[inward(L,True,24),inward(H,False,24)],
                 atom=[inward(p0,True,24),inward(q0,False,24)],guard=passed))
 print('root',w,v,i,j,idx,z,passed,file=sys.stderr,flush=True)
 if sum(x['guard']for x in out)>=8:break
print(json.dumps(out,indent=2))
