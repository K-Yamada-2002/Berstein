import sys
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
import json,math,hashlib
P=Path(__file__).resolve().parent.parent
mask=Path(sys.argv[1])
sha=hashlib.sha256()
with mask.open('rb') as f:
 for data in iter(lambda:f.read(1<<20),b''):sha.update(data)
assert sha.hexdigest()=='3a2dcb1528e362fafa0f4057c33f26e8331d7a9bbaa1a7d35e214bb5d0e0fb15'
sys.path.insert(0,str(P))
from importlib.machinery import SourceFileLoader
from importlib.util import spec_from_loader,module_from_spec
loader=SourceFileLoader("audit_band",str(P/"audit-band.py"));spec=spec_from_loader(loader.name,loader);mod=module_from_spec(spec);loader.exec_module(mod)
mat,image,literal=mod.mat,mod.image,mod.literal
B=json.load(open(P/'language.json'))['bans'];L,E,pad=literal(B)
O=json.load(open(P/'hazel-language.json'))['bans'];OL,OE,_=literal(O)
def follow(E,w):
 s=''
 for d in w:s=E[s][d]
 return s
@lru_cache(None)
def tail(s):
 val=[]
 for wantmin in (True,False):
  v=s;w=''
  for p in range(120):
   d=(max if (p%2==0)==wantmin else min)(E[v]);w+=d;v=E[v][d]
  val.append(image(w,(F(0),F(1))))
 return val
def check_equal(w):
 res=[]
 for wantmin in (True,False):
  s,t=follow(OE,w),follow(E,w);parity=0;j=0;seen={}
  while (s,t,parity)not in seen:
   seen[s,t,parity]=j
   choose=max if (parity==0)==wantmin else min
   a,b=choose(OE[s]),choose(E[t]);assert a==b,(w,wantmin,j,a,b)
   s,t=OE[s][a],E[t][b];parity^=1;j+=1
  k=seen[s,t,parity];res.append(dict(prefix=w,tail_min=wantmin,preperiod=k,period=j-k,compared_digits=j))
 return res
def side(w):
 s=follow(E,w);lo,hi=tail(s);ends=[image(w,k)for k in (lo,hi)]
 if len(w)%2:ends.reverse()
 lo,hi=ends;width=(hi[0]-lo[1],hi[1]-lo[0])
 assert width[0]>0
 return s,lo,hi,width
def shape(w,i):
 _,_,q,b=mat(w);r=F(b,q)
 assert F(st[i][3],Q)<=r<=F(st[i][4],Q),(w,i,r,st[i][3:5])
 return r
def equiv(s,t):
 seen=set();todo=[(s,t)]
 for a,b in todo:
  if (a,b)in seen:continue
  seen.add((a,b))
  assert set(E[a])==set(E[b]),(a,b)
  todo.extend((E[a][d],E[b][d])for d in E[a]if (E[a][d],E[b][d])not in seen)
 return len(seen)
def chart_check(s,i):
 seen=set();todo=[(s,i)]
 for a,j in todo:
  if (a,j)in seen:continue
  seen.add((a,j))
  for d in '123':
   b=E[a].get(d);k=st[j][int(d)-1]
   assert (b is None)==(k<0),(a,j,d,b,k)
   if b is not None and (b,k)not in seen:todo.append((b,k))
 return len(seen)
def roots(w,v,row,aa,bb):
 u,z=side(w),side(v)
 if z[3][0]>u[3][1]:w,v=v,w;u,z=z,u
 else:assert u[3][0]>=z[3][1] or w==v,(w,v,u[3],z[3])
 i,k=divmod(row//W//2,N);sign=(row//W)%2
 assert sign==((len(w)+len(v))%2)
 sc=(shape(w,i),shape(v,k))
 ec=(chart_check(u[0],i),chart_check(z[0],k))
 gr=check_equal(w)+check_equal(v)
 p=row%W;rat=(F(1),F(1))if w==v else (z[3][0]/u[3][1],z[3][1]/u[3][0])
 assert cuts[p*T]<=rat[0]<=rat[1]<=cuts[(p+1)*T]
 assert 0<=aa<bb<=D
 l,h=(D-bb,D-aa)if len(w)%2 else (aa,bb)
 lo=3+((D-l)*(u[1][1]+z[1][1])+l*(u[2][1]+z[2][1]))/D
 hi=3+((D-h)*(u[1][0]+z[1][0])+h*(u[2][0]+z[2][0]))/D
 assert lo<hi
 assert lo<F('4.311815649256002567')<F('4.3118997824499431300111733')<hi
 # Noncentral guard via all-2 baseline and exact bounds at the fixed 3s.
 guards=[];pad_equal=[]
 for x,a,other in ((w,u,z),(v,z,u)):
  s0=follow(E,'2'*L+x);pad_equal.append(equiv(a[0],s0))
  J=(F(1,4),F(4,5));central=image('3',J);two=image('2'*120,(F(0),F(1)))
  assert central[1]<two[0]
  p=image(x[::-1],central);q=image(x[::-1],two)
  delta=max(abs(i-j)for i in p for j in q)
  if len(x)%2==0:
   assert p[1]<q[0]
   delta*=F(16,25)
  guards.append(('beyond',x,str(cap+delta)))
  for j,d in enumerate(x):
   if d!='3':continue
   tailmin,tailmax=tail(a[0])
   t=(tailmin[0],tailmax[1])
   out=image(x[j+1:],t)
   inw=image(x[:j][::-1]+'3',(other[1][0],other[2][1]))
   guards.append(('fixed',x,j,str(3+out[1]+inw[1])))
 assert all(F(x[-1])<lo for x in guards),[(x,float(F(x[-1])))for x in guards]
 rlines=mask.open()
 for _ in range(row):next(rlines)
 band=list(map(int,next(rlines).split()))
 assert any(a<=aa<bb<=b for a,b in zip(band[::2],band[1::2]))
 D0=10**18;lo0=(lo*D0).__ceil__();hi0=(hi*D0).__floor__()
 inward=[f'{a//D0}.{a%D0:018}' for a in (lo0,hi0)]
 print(json.dumps(dict(inward_18dp=inward,raw_graph_cap=rawcap,max_pad_length=pad,mask_sha256=sha.hexdigest(),pair=[w,v],row=row,band_atoms=[aa,bb],guaranteed=[str(lo),str(hi)],decimal=[float(lo),float(hi)],shape=[str(r)for r in sc],ratio=list(map(str,rat)),chart_pairs=ec,padding_equivalence_pairs=pad_equal,greedy_equality=gr,guards=guards,guard_decimal=[float(F(x[-1]))for x in guards],status='PASS'),indent=2))
ls=(P/'data/aux/chart').read_text().splitlines();N,W,D,T,Q=map(int,ls[0].split());st=[list(map(int,x.split()))for x in ls[1:N+1]];cuts=[F(int(x),Q)for x in ls[N+1].split()]
# Use the previous independently verified cap (integer dyadic exact upper) and require same frozen chart.
from audit_literal import graph,integer_cap
assert {w[::-1]for w in B}==set(B)
rawcap=integer_cap(*graph(B));cap=F(rawcap['upper'])
assert cap==F(1303121611172689818277341,302231454903657293676544)
if __name__=='__main__':roots('112121','12133',353477,36,194)
