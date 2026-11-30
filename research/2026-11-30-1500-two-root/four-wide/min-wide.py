import numpy as np,sys,subprocess,json
from pathlib import Path
p=Path('candidate.dat'); h=p.open().readline().split();S,L,H,T=map(int,[h[1],h[3],h[4],h[5]])
def go(kind,g):
 a=np.fromfile(kind+'-w.bin',dtype=np.uint8).reshape(S,S,H-L+1,T)
 def check(c,d):
  x=a.copy();x[:,:,:c-L,:]=0;x[:,:,d-L+1:,:]=0;x.tofile(kind+'-trial.bin')
  r=subprocess.run(['../audit','candidate.dat',kind+'-trial.bin',str(g),str(g+1),kind+'-p.bin'],capture_output=True,text=True)
  assert r.returncode in (0,1)
  print(json.dumps(dict(kind=kind,left=c,right=d,passes=r.returncode==0,summary=json.loads(r.stdout.splitlines()[-1]))),flush=True)
  return r.returncode==0
 def bis(lo,hi,P):
  while hi-lo>1:
   m=(lo+hi)//2
   if P(m):hi=m
   else:lo=m
  return hi
 left_try=check(-190,140);right_try=check(-140,190)
 b=bis(140,190,lambda v:check(-v,v))
 print(json.dumps(dict(kind=kind,first_symmetric=b,left_only=left_try,right_only=right_try)),flush=True)
 if left_try: print(json.dumps(dict(kind=kind,min_left=-bis(140,190,lambda v:check(-v,140)))))
 if right_try: print(json.dumps(dict(kind=kind,min_right=bis(140,190,lambda v:check(-140,v)))))
go('root',382);go('kid',472)
