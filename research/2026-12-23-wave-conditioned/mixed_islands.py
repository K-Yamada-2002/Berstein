from pathlib import Path
from fractions import Fraction as F
from itertools import product
import sys,json,subprocess,types
sys.path.insert(0,'research/2026-12-20-width')
from chart import Chart,UNIT,ratio_cuts
from verify import Binding,inward
from shape_domains import generate,adaptive,root_inside
A="111312 12131 13121 1313 213111 21312 3131".split()
B=json.loads(Path('research/2026-12-20-width/maxima.json').read_text())['cp18']['bans']
assert all(any(a in b for a in A)for b in B)
w=Path('work/wave_dual')
c,d=[Chart(b,64,64,'2.42',memory=1,group='23')for b in(A,B)]
N=c.n+d.n
with (w/'mixed.chart').open('w') as f:
 print(N,64,64,64,UNIT,file=f)
 for C,off in ((c,0),(d,c.n)):
  for row,r,ends in zip(C.edges,C.shapes,C.ends):
   print(*(v+off if v>=0 else v for v in row),*r,*ends,file=f)
 print(*ratio_cuts(64,64,'2.42'),file=f)
 print(*(v+off if v>=0 else v for C,off in((c,0),(d,c.n))for v in C.partial),file=f)
for typ,fun in [('uniform',generate),('adaptive',adaptive)]:
 a,ar,aa=fun(c,6,8);b,br,bb=fun(d,6,8)
 text=f'{N} 8'+(' adaptive'if typ=='adaptive'else'')+'\n'+'\n'.join(a.splitlines()[1:]+b.splitlines()[1:])+'\n'
 (w/f'mixed-{typ}.mask').write_text(text)
 print(typ,ar['total_active']+br['total_active'],'of',N*8,file=sys.stderr,flush=True)
rows=(w/'mixed.sample').read_bytes().splitlines()
bind=object.__new__(Binding);bind.chart=types.SimpleNamespace(n=N,width=64,grid=64,scale='2.42');bind.rows=rows;bind.slots=1;bind.cuts=ratio_cuts(64,1,'2.42')
def words(C,off,domains):
 bind0=object.__new__(Binding);bind0.chart=C
 ret=[]
 for n in range(3,7):
  for v in product('123',repeat=n):
   word=''.join(v)
   try:s=bind0.side(word)
   except(AssertionError,TypeError):continue
   assert root_inside(C,domains,word)
   x=(s[0]+off,*s[1:]);ret.append((word,x,float(x[2][0]),float(x[3][1]),float(x[4][0])))
 return ret
left=words(c,0,aa);right=words(d,c.n,bb)
LOW,HIGH=F('4.299849406471463'),F('4.311899782449943136')
def band(p,m,M,a,A,l,h):
 if p:l,h=64-h,64-l
 return (3+((64-l)*(m[1]+a[1])+l*(M[1]+A[1]))/64,
         3+((64-h)*(m[0]+a[0])+h*(M[0]+A[0]))/64)
res=[]
for w0,x,xlo,xhi,xw in left:
 for v,y,ylo,yhi,yw in right:
  if xlo+ylo+3>=float(HIGH)+1e-12 or xhi+yhi+3<=float(LOW)-1e-12:continue
  if min(xw,yw)/max(xw,yw)<.088:continue
  X,Y=(x,y) if x[4][0]>=y[4][0]else(y,x)
  i,p,m,M,u=X;j,q,a,A0,t=Y
  lo,hi=t[0]/u[1],t[1]/u[0]
  try:idx,k,runs=bind.cell(i,p,j,q,lo,hi)
  except AssertionError:continue
  for l,h in runs:
   a0,b0=band(p,m,M,a,A0,l,h);L=max(LOW,a0);H=min(HIGH,b0)
   if L>=H:continue
   ok=[]
   for z in range(l,h):
    p0,q0=band(p,m,M,a,A0,z,z+1)
    if LOW<=p0<q0<=HIGH:ok.append((z,p0,q0))
   if not ok:continue
   z,p0,q0=ok[len(ok)//2]
   res.append((H-L,w0,v,idx,l,h,z,p0,q0,L,H))
res.sort(reverse=True);out=[];seen=set()
for width,w0,v,idx,l,h,z,p0,q0,L,H in res:
 if(w0,v)in seen:continue
 seen.add((w0,v))
 if len(seen)>25:break
 guard=subprocess.run([sys.executable,'-B','-S','research/2026-12-04-finite-guard/finite-guard.py',str(LOW),'24',w0+'/'+v,','.join(B)],capture_output=True)
 passed=guard.returncode==0
 out.append(dict(pair=[w0,v],seed=[idx,z,z+1],run=[l,h],candidate=[inward(L,True,24),inward(H,False,24)],
                 atom=[inward(p0,True,24),inward(q0,False,24)],guard=passed))
 print('root',w0,v,idx,z,passed,file=sys.stderr,flush=True)
 if sum(x['guard']for x in out)>=8:break
 print('',end='')
print(json.dumps(out,indent=2))
