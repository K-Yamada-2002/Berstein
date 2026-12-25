"""Exact entry candidates centered at an already certified common point.
Only physical binding and finite guards; no closed-table claim."""
from pathlib import Path
import json,sys
from fractions import Fraction as F
from bisect import bisect_right
sys.path.insert(0,'../../repo/research/2026-12-20-width')
from chart import Chart,cf_matrix,digits,ratio_cuts,cf_outer,UNIT
from verify import inward
p=Path('.');raw=list(map(int,Path('chart').read_text().split()));N,W,D,T,Q=raw[:5]
A=[raw[5+9*i:5+9*(i+1)]for i in range(N)]
pa=raw[5+9*N+W*T+1:]
m=json.load(open('map.json'))['old'];p57=json.load(open('../restart-Y58/state-map.json'))['states'];old=[p57[i][1]for i in m]
cfg=json.load(open('../../repo/research/2026-12-20-width/hazel.json'))
c=Chart(tuple(cfg['bans']),cfg['width'],cfg['grid'],cfg['scale'],split=tuple(cfg['split']),group=cfg['group'])
cuts=ratio_cuts(W,1,c.scale)
left='1121113222222211213112'+'2'*16;right='12121333213'+'2'*16
ll,lh=cf_outer(digits(left+'2'*80));rl,rh=cf_outer(digits(right+'2'*80));xl=3+ll+rl;xh=3+lh+rh
def ends(w):
 S=set(range(N))
 for d in map(int,w):S={A[i][d-1]for i in S if A[i][d-1]>=0}
 return S
def side(w):
 z=digits(w);state=c.index.get(c.key(z));_,_,den,num=cf_matrix(z)
 a,b=(c.lg.endpoint_outer(z,low)for low in(True,False));width=(b[0]-a[1],b[1]-a[0])
 opts=[i for i in ends(w)if old[i]==state and A[i][3]*den<=num*Q<=A[i][4]*den and sum(t>=0 for t in A[i][:3])==3]
 return opts,len(w)%2,a,b,width
L=[(left[:k],side(left[:k]))for k in range(2,len(left)-5)]
R=[(right[:k],side(right[:k]))for k in range(2,len(right)-5)]
out=[]
for w,x in L:
 for v,y in R:
  if not x[0] or not y[0]:continue
  if x[4][0]<y[4][0]:u,z,y1,y2=v,w,y,x
  else:u,z,y1,y2=w,v,x,y
  I,p,a,b,U=y1;J,q,m,M,V=y2
  lo,hi=(F(1),F(1))if u==z else(V[0]/U[1],V[1]/U[0])
  k=bisect_right(cuts,UNIT*lo)-1
  if lo==hi==1:k-=1
  if not(0<=k<W and lo<=hi<=F(cuts[k+1],UNIT)):continue
  for i in I:
   for j in J:
    row=(2*(i*N+j)+(p^q))*W+k
    for d in (104,208):
     m0=a[1]+m[1];M0=b[1]+M[1];m1=a[0]+m[0];M1=b[0]+M[0]
     b0=int((xl-3-m0)/(M0-m0)*d)
     for z0 in range(max(0,b0-1),min(d,b0+2)):
      l,h=F(z0,d),F(z0+1,d)
      low=3+(1-l)*m0+l*M0;high=3+(1-h)*m1+h*M1
      if F('4.31184')<low<=xl<=xh<=high:
       atom=d-1-z0 if p else z0
       out.append(dict(pair=[u,z],states=[i,j],D=d,row=row,atom=atom,band=[inward(low,True,35),inward(high,False,35)],width=str(high-low),ratio=[str(lo),str(hi)]))
out.sort(key=lambda z:(-F(z['width']),z['D'],z['row']))
print(json.dumps(dict(point=[inward(xl,True,35),inward(xh,False,35)],candidates=out[:30],total=len(out)),indent=2))
