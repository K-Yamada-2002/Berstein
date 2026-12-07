"""A family of periodic points tending from below to the model 100 cap."""
from fractions import Fraction as F
import sys,runpy,json
M=runpy.run_path('bulk-periodic-controls.py')
mk,follow,connect,box,dec=(M[s]for s in ('mk','follow','connect','box','dec'))
D=json.load(open(sys.argv[1]));B=D['bans'];G=mk(B)
W='11131212121213'
V='213'
assert W[0]=='1' and follow(G,V,W)==V
c=min([k + p for k,v in G[V].items() if k!=W[0] and (p:=connect(G,v,V)) is not None],key=lambda w:(len(w),w))
assert c[0]!=W[0] and follow(G,V,c)==V
R=[]
for k in range(2,13,2):
 w=W*k+c
 assert all(b not in w*3 for b in B)
 X=[]
 for z,v in enumerate(w):
  if v!='3':continue
  l=''.join(w[(z-i)%len(w)]for i in range(1,len(w)+1))
  r=''.join(w[(z+i)%len(w)]for i in range(1,len(w)+1))
  a,b=box(('',l),d=260);p,q=box(('',r),d=260)
  X.append((3+a+p,3+b+q,z))
 lo=max(i[0]for i in X);hi=max(i[1]for i in X)
 T=10**120
 from math import isqrt
 isq=isqrt(252590*T*T)
 lo_cap=F(12*isq,1379*T);hi_cap=F(12*(isq+1),1379*T)
 assert hi<lo_cap,(k,dec(hi,True,97))
 if R:assert F(R[-1]['upper'])<lo
 R.append(dict(k=k,word=w,loop_length=len(w),lower=dec(lo,d=100),upper=dec(hi,True,d=100),
          strictly_below_certified_bulk_max=True,difference=[dec(lo_cap-hi,d=100),dec(hi_cap-lo,True,d=100)]))
print(json.dumps(dict(bans=B,orbit=W,detour=c,state=V,certified_bulk=[dec(lo_cap,d=100),dec(hi_cap,True,d=100)],periodic_controls=R),indent=2))
