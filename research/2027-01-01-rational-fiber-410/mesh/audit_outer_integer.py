"""Independent exact integer open-cell coverage census. Uses only int64 arrays, not floating point."""
import json,gzip,sys,numpy as np
from fractions import Fraction as F
from itertools import product
M=json.load(open(sys.argv[1]));A=json.load(open(sys.argv[2]));S=A['rounded_scale'];G=F(139957,34155);J=(F(5,19),F(19,24));lo,hi=int(F('4.1')*S),int(F('4.102')*S);N=hi-lo
assert N==20000000
def hull(w):
 a,b,c,d=1,0,0,1
 for z in reversed(w):
  k=int(z);a,b,c,d=c,d,a+k*c,b+k*d
 return tuple(sorted((a*x+b)/(c*x+d) for x in J))
def bil(H,w,left):
 for z in w:
  a,b,c,d=H;k=int(z);H=(c,d,a+k*c,b+k*d)if left else(b,a+k*b,d,c+k*d)
 return H
def down(x):return divmod(x.numerator,x.denominator)[0]
def up(x):q,r=divmod(x.numerator,x.denominator);return q+bool(r)
def merge_event(I):
 ev=[]
 for a,b in I:ev.append((a,1));ev.append((b,-1))
 count=0;U=[]
 for x,k in sorted(ev,key=lambda z:(z[0],-z[1])):
  if count==0:assert k==1;start=x
  count+=k
  if count==0:U.append((start,x))
 assert count==0;return U
L=[]
for i,p in enumerate(M['certs']):
 R=json.load(gzip.open(p,'rt')if p.endswith('.gz')else open(p));t=F(R['t']);u,v=R['prefix'];P=R['returns'];A1,B=hull(u),hull(v)
 if sum(A1)>sum(B):u,v=v,u;A1,B=B,A1;P=[(b,a)for a,b in P]
 H=bil(bil((0,t.denominator,t.denominator,3*t.denominator-t.numerator),u,True),v,False)
 for a,b in P:assert bil(bil(H,a,True),b,False)in(H,tuple(-x for x in H))
 I=merge_event((down(x*S),up(y*S))for x,y in(hull(u+w)for w,z in P));assert all(a<b for a,b in I)
 L.append((t,A1,B,np.asarray(I,dtype=np.int64)));print('outer integer family',i,len(I),file=sys.stderr,flush=True)
allD=np.zeros(N+1,dtype=np.int64);safeD=np.zeros_like(allD);total=0;safe=0
for i,j in product(range(len(L)),repeat=2):
 t,A1,B,H=L[i];s,C,D,U=L[j];good=G<3+A1[0]+D[0] and 3+A1[1]+D[1]<F('4.52173');safe+=good
 a,b=down(s*S),up(s*S)
 # Whole loop hull intervals have strictly positive rounded length, so no interior isolated point can split an uncovered open-cell run.
 for H0 in np.array_split(H,max(1,(len(H)+63)//64)):
  X=a+H0[:,0,None]-U[:,1];Y=b+H0[:,1,None]-U[:,0];assert np.all(X<Y)
  mask=(X<hi)&(Y>lo);x=np.maximum(X[mask]-lo,0);y=np.minimum(Y[mask]-lo,N);assert np.all(x<y)
  total+=len(x);assert total<2**62
  np.add.at(allD,x,1);np.add.at(allD,y,-1)
  if good:np.add.at(safeD,x,1);np.add.at(safeD,y,-1)
 if j==len(L)-1:print('outer integer left',i,total,file=sys.stderr,flush=True)
assert safe==A['safe_pairs']
def gaps(D):
 np.cumsum(D,out=D);assert D[-1]==0 and np.all(D>=0)
 z=np.flatnonzero(np.diff(np.concatenate((np.array([False]),D[:-1]==0,np.array([False])))))
 starts=z[::2];ends=z[1::2];assert len(starts)==len(ends);k=int(np.argmax(ends-starts));return len(starts),[str(F(int(starts[k])+lo,S)),str(F(int(ends[k])+lo,S))]
ans={}
for label,D in [('all',allD),('safe',safeD)]:
 n,pair=gaps(D);assert n==A[label+'_outer_gaps']and pair==A[label+'_largest_gap'];ans[label+'_outer_gaps']=n;ans[label+'_largest_gap']=pair
print(json.dumps({'integer_open_cell_audit':True,'no_interior_zero_length_interval':True,'all_return_identities':True,'families':len(L),'safe_pairs':safe,'raw_rounded_intervals':total,'grid_cells':N,**ans},indent=2))
