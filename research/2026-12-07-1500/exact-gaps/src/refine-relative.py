from pathlib import Path
from fractions import Fraction as F
from functools import cache
from subprocess import run
import json,sys
T,U,inp,out=sys.argv[1:]
C=set()
@cache
def box(w):
 l,h=F(1,4),F(4,5)
 for d in reversed(w):l,h=1/(int(d)+h),1/(int(d)+l)
 return l,h
def flags(arms):
 (p,q),(s,t)=arms
 def d(i):
  if not i:return '3'
  if i<0:
   j=-i-1
   return p[j] if j<len(p) else q[(j-len(p))%len(q)]
  j=i-1
  return s[j] if j<len(s) else t[(j-len(s))%len(t)]
 for n in range(2,33):
  x=''.join(d(i) for i in range(-1,-n-1,-1));y=''.join(d(i)for i in range(1,n+1))
  w=x[::-1]+'3'+y
  h=3+box(x)[1]+box(y)[1]
  for k in range(1,2*n):
   if k==n or w[k]!='3':continue
   z=3+box(w[:k][::-1])[0]+box(w[k+1:])[0]
   if z>h:return x,y,k-n
 return None
for i in range(55):
 b=Path(out+'.root-bans');b.write_text(''.join(f'{x} {y} {i}\n' for x,y,i in sorted(C)))
 j=run([sys.executable,'markov-limit.py',T,U,inp,'--center-bans',str(b),'--budget','90000'],capture_output=True,text=True,check=True).stdout
 Path(out+'.limit.json').write_text(j)
 a=json.loads(j);z=set()
 for G in a['winners']:
  for _,R,_ in G:
   W=flags(R)
   if W:z.add(W)
 print(json.dumps(dict(round=i,center_bans=len(C),new=len(z-C),limits=a['interval_approx'],winners=list(map(len,a['winners'])),proof_tree=a['stats'])),flush=True)
 if not (z-C):break
 C|=z
