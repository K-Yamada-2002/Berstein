import runpy,sys,json
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
import subprocess
P=Path(__file__).resolve().parent
A=runpy.run_path(str(P/'net-audit-wide.py'));D=A['D'];ends=A['ends']
src=Path(sys.argv[1])
def heights(fn):
 with fn.open() as f:
  assert json.loads(next(f))['found']==50000
  for k,l in enumerate(f):
   i,w=l.split();assert int(i)==k
   a,b=ends(w),ends(w[::-1])[::-1]
   zz=[(3*D+a[j][0]+b[j+1][0],3*D+a[j][1]+b[j+1][1])for j,z in enumerate(w)if z=='3']
   yield max(x[0] for x in zz),max(x[1] for x in zz),w
def probe(v):
 b,gap,i,p=v
 r=subprocess.check_output(['python3','-B',str(src),b,'121222/212211',str(p),'--nodes','45000','--depth','30'],text=True)
 return dict(rank_index=i,witness_spacing_upper=str(Fraction(gap,D)),**json.loads(r))
if __name__=='__main__':
 tasks=[]
 for f in sorted(P.glob('netwide*txt')):
  b=f.stem[8:];H=list(heights(f));sizes=[(v[1]-u[0],i,Fraction(v[0]+u[1],2*D)) for i,(u,v) in enumerate(zip(H,H[1:]))]
  g=min(max(sizes)[0],D);first=H[0][1]-Fraction('4.099995')*D;last=Fraction('4.100005')*D-H[-1][0]
  bound=Fraction(max(g,first,last),D)
  print(json.dumps(dict(bans=b,window_spacing_upper=str(bound),upper_float=float(bound))),flush=True)
  tasks+= [(b,*x) for x in sorted(sizes,reverse=True)[:12]]
 with ProcessPoolExecutor(max_workers=2) as pool:
  for v in pool.map(probe,tasks):print(json.dumps(v),flush=True)
