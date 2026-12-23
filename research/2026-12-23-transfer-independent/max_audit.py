"""Exact maxima via independent raw-window tree and greedy deterministic tails.
No Berstein module imports. Proves algebraic value via legal eventually
periodic maximizer and disjoint rational brackets for other windows."""
from independent import *
from math import isqrt
from collections import defaultdict
def mat(w):
 a,b,c,d=1,0,0,1
 for i in map(int,w):a,b,c,d=b,a+i*b,d,c+i*d
 return a,b,c,d
def expr(s,p):
 a,b,c,d=mat(p)
 disc=(a-d)**2+4*b*c
 # period lengths short; extract all square factors by trial division
 rad=disc;mul=1;j=2
 while j*j<=rad:
  while rad%(j*j)==0:rad//=j*j;mul*=j
  j+=1
 assert rad>1 and isqrt(rad)**2!=rad
 A,B,C,D=mat(s)
 x=A*(a-d)+B*2*c;y=A*mul;z=C*(a-d)+D*2*c;t=C*mul
 return (F(x*z-y*t*rad,z*z-t*t*rad),F(y*z-x*t,z*z-t*t*rad),rad)
def alg(L,R):
 c=F(3);coeff=defaultdict(F)
 for s,p in (L,R):
  a,b,r=expr(s,p);c+=a;coeff[r]+=b
 return c,{k:v for k,v in coeff.items() if v}
def expected(a):
 return F(a[0],a[-1]),{j:F(c,a[-1]) for c,j in zip(a[1:-1:2],a[2:-1:2])}
def algebraic_bounds(a):
 c,coeff=a;lo=hi=c;Q=10**80
 for r,p in coeff.items():
  v=isqrt(r*Q**2)
  l,h=F(v,Q)*p,F(v+1,Q)*p
  lo+=min(l,h);hi+=max(l,h)
 return lo,hi
def tail(E,live,w):
 state=''
 for k in w:state=E[state][k]
 maximize=(len(w)%2==0)
 path=[]; seen={}; p=(state,maximize)
 while p not in seen:
  seen[p]=len(path); state,high=p
  digits=[k for k,t in E[state].items() if t in live]
  if not digits:return None
  d=min(digits) if high else max(digits)
  path.append(d);p=(E[state][d],not high)
 i=seen[p]
 return w+''.join(path[:i]),''.join(path[i:])
def verify(name,result):
 b=langs[name];E,live,_=graph(b)
 target=expected(result['algebraic']);lo,hi=algebraic_bounds(target)
 m=max(map(len,b))-1
 L,R=result['stems']; lp,rp=result['period']
 assert alg((L,lp),(R,rp))==target
 ww=(L+lp*(m+1))[::-1]+"3"+R+rp*(m+1)
 assert not any(w in ww for w in b)
 # Each tail has enough length that every periodic wrap tested.
 assert len(lp)*(m+1)>=m+len(lp) and len(rp)*(m+1)>=m+len(rp)
 stack=[('','')];visited=0;terminal=0;wins=[]
 while stack:
  l,r=stack.pop();visited+=1
  if 3+box(l)[1]+box(r)[1]<lo:continue
  if len(l)==len(r)==m:
   u,v=tail(E,live,l),tail(E,live,r)
   if u is None or v is None:continue
   terminal+=1
   a=alg(u,v)
   if a==target:wins.append((l,r));continue
   assert algebraic_bounds(a)[1]<lo,(name,a,u,v)
   continue
  left=len(l)<=len(r)
  for k in '123':
   u,v=(l+k,r) if left else (l,r+k)
   if not any(w in u[::-1]+'3'+v for w in b):stack.append((u,v))
 assert len(wins)>=1
 return {'visited':visited,'terminal':terminal,'winners':wins,'exact':result['algebraic']}
if __name__=='__main__':
 results=json.loads((audit/'compare-short.json').read_text())
 entries={k:v['maximum'] for k,v in results.items()}
 entries['relaxed']=rlx['maximum']
 entries['cp35']=cp['cp35']
 out={}
 for k,v in entries.items():
  out[k]=verify(k,v)
 Path('max_audit.json').write_text(json.dumps(out,indent=2)+"\n")
