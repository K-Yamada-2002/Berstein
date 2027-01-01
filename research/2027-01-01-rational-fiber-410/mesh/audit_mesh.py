from fractions import Fraction as F
from itertools import product
import json,gzip,sys
from pathlib import Path
M=json.load(open(sys.argv[1]));R=json.load(open(sys.argv[2]));Q=R['witness_scale'];S=R['rounded_scale'];K=R['samples_per_family'];G=F(139957,34155);lo,hi=F('4.1'),F('4.102');J=(F(5,19),F(19,24))
def hull(w):
 a,b=J
 for d in reversed(w):a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
def down(x):return divmod(x.numerator,x.denominator)[0]
def up(x):
 q,r=divmod(x.numerator,x.denominator);return q+bool(r)
def bil(H,w,i):
 for d in w:
  a,b,c,e=H;k=int(d);H=(c,e,a+k*c,b+k*e)if i==0 else(b,a+k*b,e,c+k*e)
 return H
def event_union(xs):
 ev=[]
 for a,b in xs:assert a<=b;ev.append((a,1));ev.append((b,-1))
 c=0;U=[]
 for x,k in sorted(ev,key=lambda z:(z[0],-z[1])):
  if c==0:assert k==1;start=x
  c+=k
  if c==0:U.append((start,x))
 assert c==0;return U
def gaps(U):
 a,b=int(lo*S),int(hi*S);pts=[a]
 for x,y in U:pts.extend((max(a,x),min(b,y)))
 pts.append(b);return [(x,y)for x,y in zip(pts[::2],pts[1::2])if x<y]
L=[]
for k,path in enumerate(M['certs']):
 x=json.load(gzip.open(path,'rt')if path.endswith('.gz')else open(path));t=F(x['t']);u,v=x['prefix'];ps=x['returns'];A,B=hull(u),hull(v)
 if sum(A)>sum(B):u,v=v,u;A,B=B,A;ps=[(w,z)for z,w in ps]
 assert G<3+A[0]+B[0]<t<3+A[1]+B[1]<F('4.52173')
 H=bil(bil((0,t.denominator,t.denominator,3*t.denominator-t.numerator),u,0),v,1)
 for z,w in ps:assert bil(bil(H,z,0),w,1)in(H,tuple(-h for h in H))
 I=sorted((hull(u+z),k)for k,(z,w)in enumerate(ps));A0=event_union((down(a*S),up(b*S))for(a,b),i in I)
 codes={I[(len(I)-1)*i//(K-1)][1]for i in range(K)};V=[]
 for i in sorted(codes):
  z,w=ps[i];a,b=hull(u+z);n=1
  while b-a>=F(1,10**22):n+=1;a,b=hull(u+z*n)
  V.append((down(a*Q),up(b*Q)))
 L.append((t,A,B,A0,V));print('audit family',k,str(t),len(V),file=sys.stderr,flush=True)
P={(down(F(t)*Q),up(F(t)*Q))for t in M['known_rationals']+[str(t)for t,*_ in L]};I=P.copy();O=P.copy();B15=P.copy();safe=0;U=[];A=[]
for i,(s,L1,R1,H,V)in enumerate(L):
 for j,(t,L2,R2,J,W)in enumerate(L):
  good=G<3+L1[0]+R2[0] and 3+L1[1]+R2[1]<F('4.52173');slo,shi=down(t*S),up(t*S)
  X=[]
  for a,b in H:
   for c,d in J:
    x,y=slo+a-d,shi+b-c
    if x>hi*S or y<lo*S:continue
    X.append((max(x,int(lo*S)),min(y,int(hi*S))))
  X=event_union(X);A=event_union(A+X)
  if not good:continue
  safe+=1;U=event_union(U+X);a,b=down(t*Q),up(t*Q)
  for x,y in V:
   for z,w in W:
    e,f=a+x-w,b+y-z
    if e>=lo*Q and f<=hi*Q:
     I.add((e,f))
     if i<13 and j<13:O.add((e,f))
     if i<15 and j<15:B15.add((e,f))
 print('audit left',i,len(I),file=sys.stderr,flush=True)
assert len(P)==R['known_rational_points'] and safe==R['safe_pairs']
for label,pts in [('point_only_13_families',O),('point_only_15_families',B15),('all_families',I)]:
 rec=R[label];T=sorted(pts);assert T[0]==(int(lo*Q),int(lo*Q)) and T[-1]==(int(hi*Q),int(hi*Q))
 s,pair=max((max(d-a,b-c),((a,b),(c,d)))for(a,b),(c,d)in zip(T,T[1:]));assert F(s,Q)==F(rec['max_step']) and [list(x)for x in pair]==rec['max_step_witness_enclosures'];n=0;end=None
 for a,b in sorted(pts,key=lambda x:(x[1],x[0])):
  if end is None or a>end:n+=1;end=b
 assert n==rec['distinct_lower'] and len(pts)==rec['witness_enclosures']
for name,U0 in [('safe',U),('all',A)]:
 gs=gaps(U0);assert len(gs)==R[name+'_outer_gaps'];p=max(gs,key=lambda x:x[1]-x[0],default=(0,0));assert list(map(str,(F(x,S)for x in p)))==R[name+'_largest_gap']
print(json.dumps({'independent_digit_recurrence':True,'independent_event_sweep':True,'all_return_identities':True,'levels':len(L),'safe_pairs':safe,'witness_chain':R['all_families'],'outer_gaps':R['all_outer_gaps'],'all_baselines_replayed':True},indent=2))
