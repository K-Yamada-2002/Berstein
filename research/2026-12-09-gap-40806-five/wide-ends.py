from core import *
from pathlib import Path
import sys
from decimal import Decimal,localcontext
U=10**25
def dump(n):
 assert n>0
 return f'{n//U}.{n%U:025d}'
def short(z):
 u,v=z
 for n in range(1,len(v)+1):
  if len(v)%n==0 and v[:n]*(len(v)//n)==v:
   v=v[:n];break
 while u and u[-1]==v[-1]:
  u=u[:-1];v=v[-1]+v[:-1]
 return u,v
def bracket(x,y,side):
 x,y=int(x*U),int(y*U)
 if side=="left":
  hi=x;lo=x-(y-x)*5
  while not roots(Q(lo,U),Q(x,U))[0]:
   if x-lo>U//10000:raise RuntimeError('left bracket')
   lo=x-2*(x-lo)
 else:
  lo=y;hi=y+(y-x)*5
  while not roots(Q(y,U),Q(hi,U))[0]:
   if hi-y>U//10000:raise RuntimeError('right bracket')
   hi=y+2*(hi-y)
 while hi-lo>1:
  m=(lo+hi)//2
  if side=="left":
   if roots(Q(m,U),Q(x,U))[0]:lo=m
   else:hi=m
  else:
   if roots(Q(y,U),Q(m,U))[0]:hi=m
   else:lo=m
 pad=30000000
 return (lo-pad,hi) if side=="left" else (lo,hi+pad)
def contenders(lo,hi,ismax):
 B=necessary_bans(hi);good,ctx,live,extreme=automaton(B)
 W,stats=roots(lo,hi,24,cap=3000)
 ans=[]
 for p,q in W:
  if not good(p[::-1]+'3'+q) or ctx(p)not in live or ctx(q)not in live:continue
  def extend(w):
   a,b=extreme(ctx(w),ismax^(len(w)%2==1))
   return short((w+a,b))
  u,v=sorted((extend(p),extend(q)))
  if (u,v) not in ans:ans.append((u,v))
 A=sorted([(*endpoint_hull(a),a) for a in ans],key=lambda q:q[0],reverse=ismax)
 return A,stats
def floatlong(a):
 with localcontext() as ctx:
  ctx.prec=38
  return str(Decimal(a.numerator)/Decimal(a.denominator))
for line in open('gaps.tsv'):
 name,aa,bb=line.split()
 if name not in sys.argv[1:]:continue
 a,b=map(Q,(aa,bb))
 out={'name':name}
 for s in ('left','right'):
  x=json.loads(Path(f'{name}.candidate.json').read_text())[s]['collar']
  lo,hi=int(Q(x[0])*U)-30000000,int(Q(x[1])*U)+30000000
  A,counts=contenders(Q(lo,U),Q(hi,U),s=='left')
  out[s]={'collar':[dump(lo),dump(hi)],'counts':counts,'contenders':len(A),'top':[[floatlong(x),floatlong(y),z]for x,y,z in A[:4]]}
  print(json.dumps(dict(name=name,side=s,**out[s])),flush=True)
  box.cache_clear();height.cache_clear()
 with open(f'{name}.wide.json','w')as f:json.dump(out,f,indent=2)
