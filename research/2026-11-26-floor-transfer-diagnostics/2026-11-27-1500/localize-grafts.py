"""Grow deeper physical roots only where earlier candidate hulls fail to join."""
import os,subprocess,tempfile,json,sys
from pathlib import Path
from fractions import Fraction as F
name,mask,lo,hi,out=sys.argv[1:6];L,H=F(lo),F(hi)
bind=Path(__file__).with_name('bind-runs.py')
def run(d,l,h):
    with tempfile.TemporaryDirectory() as t:
        z=Path(t)/'pieces.json';env=os.environ.copy()
        env['BIND_EXACT_RANGE']=f'{l},{h}'
        p=subprocess.run([sys.executable,str(bind),name,mask,'seven',str(d),str(z)],capture_output=True,text=True,env=env,timeout=150,check=True)
        return json.loads(z.read_text())
def compress(seq):
    p=L;g=[]
    for a,b in sorted((F(w[0]),F(w[1]))for w in seq):
        if a>p:g.append((p,a))
        p=max(p,b)
    if p<H:g.append((p,H))
    return sorted(g,key=lambda z:z[1]-z[0],reverse=True)
X=run(2,L,H);print('broad seed pieces',len(X),'gaps',len(compress(X)),flush=True)
for d in (4,5):
  g=compress(X);zones=[(l,h)for l,h in g if h-l>F('0.000000001')][:8]
  for l,h in zones:
      eps=min(F('0.000000001'),(h-l)/20)
      try:
        y=run(d,max(L,l-eps),min(H,h+eps));X.extend(y)
        print('depth',d,'target',float(l),float(h),'added',len(y),flush=True)
      except subprocess.TimeoutExpired:
        print('depth',d,'target',float(l),float(h),'timeout',flush=True)
  gg=compress(X)
  print('depth',d,'remaining gaps',len(gg),'largest',[(float(l),float(h),float(h-l))for l,h in gg[:8]],flush=True)
  if not gg:break
Path(out).write_text(json.dumps(X)+'\n')
