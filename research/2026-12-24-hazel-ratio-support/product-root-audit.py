"""Independent finite transition and root-binding audit for product envelopes."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import json,sys
import os
D=Path(__file__).resolve().parent;R=Path(os.environ.get('BERSTEIN_RESEARCH',str(D.parents[1])))
sys.path.insert(0,str(R/'2026-12-20-width'))
from chart import Chart,digits,UNIT,ratio_cuts
old=json.loads((R/'2026-12-20-width/hazel.json').read_text());new=json.loads((R/'2026-12-23-hazel-short/shape-control/config-shape.json').read_text())
def make(c):return Chart(tuple(c['bans']),c['width'],c['grid'],c['scale'],split=tuple(c['split']),group=c['group'])
a,b=make(old),make(new);B=new['bans'];O=old['bans']
raw=json.loads((D/'state-map.json').read_text());states=[tuple(s) for s in raw['states']];index={v:k for k,v in enumerate(states)}
n0=raw['ordinary'];N=len(states);W=raw['width'];G=raw['grid']
data=list(map(int,(D/'chart').read_text().split()))
assert data[:5]==[N,W,G,64,UNIT]
rows=[data[5+9*i:5+9*(i+1)] for i in range(N)]
cuts=data[5+9*N:-N];partial=data[-N:]
assert cuts==ratio_cuts(W,64,old['scale'])
geom=(D/'geometry.mask').read_text().split();assert int(geom[0])==N
shape=(D/'shape.mask').read_text().split();base=(R/'2026-12-23-hazel-short/shape-control/shape-K6-S16.mask').read_text().split()
assert list(map(int,shape[:2]))==[N,16]
for k,(i,j) in enumerate(states):
 assert tuple(rows[k][3:5])==b.shapes[i]
 assert tuple(rows[k][5:9])==a.ends[j]
 assert geom[k+1]==''.join('1' if t>=0 else '0' for t in a.edges[j])
 assert shape[2+k]==base[2+i]
 for d,t in enumerate(rows[k][:3]):
  if t>=0:assert states[t]==(b.edges[i][d],a.edges[j][d])
  else:assert b.edges[i][d]<0
 if partial[k]>=0:
  assert states[partial[k]]==(b.partial[i],a.partial[j])
  assert rows[k][1:3]==rows[partial[k]][1:3] and rows[partial[k]][0]==-1
 else:assert b.partial[i]<0
# Direct raw-word legality for H=max ban length-1 (and all earlier
# contexts for the physically entered root).
H=max(map(len,B))-1
checked=0;contexts=0;early=0
def state(w):
 return index[(b.index[b.key(digits(w))],a.index[a.key(digits(w))])]
for tup in product('123',repeat=H):
 w=''.join(tup)
 if any(z in w for z in B):continue
 i=state(w);contexts+=1
 for d in '123':
  t=rows[i][int(d)-1]
  legal=not any((w+d).endswith(z) for z in B)
  assert (t>=0)==legal
  if legal:assert t==state(w+d)
  checked+=1
# independent root endpoint evaluation in original legal language
def extreme(prefix,low,allowed='123'):
 ctx=prefix[-(max(map(len,O))-1):];par=0;seen={};w='';first=True
 while (ctx,par,first) not in seen:
  seen[ctx,par,first]=len(w);order='321' if low^bool(par) else '123'
  d=next(d for d in order if (not first or d in allowed) and not any(z in ctx+d for z in O))
  ctx=(ctx+d)[-(max(map(len,O))-1):];w+=d;par^=1;first=False
 t=seen[(ctx,par,first)]
 return (w[:t]+w[t:]*100)[:110]
def cf(w,a=F(0),b=F(1)):
 for d in reversed(w):a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
# Check exact old envelope extrema for all ordinary and partial contexts.
envelopes=0
for j,w in enumerate(a.reps):
 w=''.join(map(str,w))
 for k,allowed in [(j,'123')]+([(a.partial[j],'23')] if a.partial[j]>=0 else []):
  e=a.ends[k]
  for low,p in [(True,0),(False,2)]:
   t=extreme(w,low,allowed);lo,hi=cf(t)
   assert F(e[p],UNIT)<=lo<=hi<=F(e[p+1],UNIT)
   order='321' if low else '123'
   expected=next(d for d in order if a.edges[k][int(d)-1]>=0)
   assert t[0]==expected
   envelopes+=1
def physical(w):
 lo=cf(w+extreme(w,True));hi=cf(w+extreme(w,False))
 assert len(w)%2==0 and lo[1]<hi[0]
 return lo,hi,(hi[0]-lo[1],hi[1]-lo[0])
l,r='111111','1231'
todo=[l,r]
while todo:
 w=todo.pop()
 if len(w)>=H:continue
 i=state(w)
 for d in '123':
  legal=not any(z in w+d for z in B);t=rows[i][int(d)-1]
  assert (t>=0)==legal
  if legal:assert t==state(w+d);todo.append(w+d)
  early+=1
x,y=physical(l),physical(r)
assert x[2][0]>y[2][1]
ratio=y[2][0]/x[2][1],y[2][1]/x[2][0]
k=-26
assert F(cuts[(k+W)*64],UNIT)<=ratio[0]<=ratio[1]<=F(cuts[(k+W+1)*64],UNIT)
row=(2*(state(l)*N+state(r))+1)*W+k
assert row==73299
m0,m1=x[0][0]+y[0][0],x[0][1]+y[0][1]
M0,M1=x[1][0]+y[1][0],x[1][1]+y[1][1]
run=list(map(int,sys.argv[1:])) if len(sys.argv)>1 else [75,91]
l,h=run;assert 0<=l<h<=G
lo=3+(G-l)*m1/G+l*M1/G
hi=3+(G-h)*m0/G+h*M0/G
guard=F('4.311667730243655665081344')
oldleft=F('4.311899782449943131')
assert max(lo,guard)<oldleft<hi

print(json.dumps(dict(states=N,ordinary=n0,contexts=contexts,transitions=checked,early=early,envelopes=envelopes,
 root=row,run=run,ratio=list(map(str,ratio)),inner_hull=[str(lo),str(hi)]),indent=2))
