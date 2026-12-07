"""Discover exact finite necessary bans only from failed extremal witnesses."""
from pathlib import Path
from fractions import Fraction as F
from functools import cache
from subprocess import run
import json,sys
T,U,inp,out=sys.argv[1:]
U=F(U); C=set(Path(inp).read_text().split())
@cache
def low(w,i):
 def ray(p):
  x,y=F(1,4),F(4,5)
  for d in p[::-1]:x,y=1/(int(d)+y),1/(int(d)+x)
  return x
 return int(w[i])+ray(w[:i][::-1])+ray(w[i+1:])
def flags(arms):
 (p,q),(s,t)=arms
 def d(i):
  if not i:return '3'
  if i<0:
   j=-i-1
   return p[j] if j<len(p) else q[(j-len(p))%len(q)]
  j=i-1
  return s[j] if j<len(s) else t[(j-len(s))%len(t)]
 results=set()
 for j in range(-len(p)-len(q)-10,len(s)+len(t)+11):
  if d(j)!='3':continue
  for n in range(1,25):
   w=''.join(d(k)for k in range(j-n,j+n+1))
   if any(v in w for v in C):break
   if low(w,n)>U:
    results.add(w);results.add(w[::-1]);break
 return results
for i in range(40):
 b=Path(out+'.bans');b.write_text('\n'.join(sorted(C))+'\n')
 j=run([sys.executable,'markov-limit.py',T,str(U),str(b),'--budget','85000'],capture_output=True,text=True,check=True).stdout
 Path(out+'.limit.json').write_text(j)
 a=json.loads(j);z=set()
 for G in a['winners']:
  for _,R,_ in G:z|=flags(R)
 print(json.dumps(dict(round=i,bans=len(C),new=len(z-C),limits=a['interval_approx'],winners=list(map(len,a['winners'])),proof_tree=a['stats'])),flush=True)
 if not (z-C):
  break
 C|=z
 C={w for w in C if not any(v in w for v in C if len(v)<len(w))}
