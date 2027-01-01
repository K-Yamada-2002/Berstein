from fractions import Fraction as F
from pathlib import Path
from itertools import product
from math import gcd
import json,gzip,sys
M=json.load(open(sys.argv[1]));A=json.load(open(sys.argv[2]));J=(F(5,19),F(19,24));G=F(139957,34155);W=(F(41,10),F(2051,500));spacing=F(1,5000)
def obj(p):return json.load(gzip.open(p,'rt')if p.endswith('.gz')else open(p))
def mat(w):
 # Reverse composition, independent from forward product in generator.
 a,b,c,d=1,0,0,1
 for k in reversed(w):
  z=int(k);a,b,c,d=c,d,a+z*c,b+z*d
 return a,b,c,d
def mul(X,Y):
 a,b,c,d=X;e,f,g,h=Y;return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def hmat(M):
 a,b,c,d=M;return tuple(sorted(((a*x+b)/(c*x+d)for x in J)))
def hull(w):return hmat(mat(w))
def down(x):return divmod(x.numerator,x.denominator)[0]
def up(x):
 q,r=divmod(x.numerator,x.denominator);return q+bool(r)
def unite(I):
 # Independent event-sweep union; start events before end at ties.
 events=[]
 for a,b in I:
  assert a<=b;events.append((a,0));events.append((b,1))
 count=0;lo=None;U=[]
 for x,t in sorted(events):
  if t==0:
   if count==0:lo=x
   count+=1
  else:
   count-=1
   if count==0:U.append((lo,x))
 assert count==0
 return U
def holes(I,lo,hi):
 U=unite([(max(a,lo),min(b,hi))for a,b in I if b>=lo and a<=hi])
 boundaries=[lo]
 for a,b in U:boundaries.extend((a,b))
 boundaries.append(hi)
 return [(a,b)for a,b in zip(boundaries[::2],boundaries[1::2])if a<b]
S=10**9;Q=10**24;levels=[]
for k in range(15):
 R=obj(M[str(k)]);rec=A['levels'][k];t=F(R['t']);assert t==((W[0]+k*spacing)if k<11 else F(775,189)if k==11 else F(857,209)if k==12 else F(525,128)if k==13 else F(808,197))
 u,v=R['prefix'];P=R['returns'];L,Rh=hull(u),hull(v);swap=L[0]+L[1]>Rh[0]+Rh[1]
 if swap:u,v=v,u;P=[[b,a]for a,b in P];L,Rh=Rh,L
 assert rec['orientation_swapped']==swap and rec['stems']==[u,v]and rec['strict_dimension_lower']==R['s'] and rec['loops']==len(P)
 U=mat(u);C=[mat(a)for a,b in P]
 I=sorted((hmat(mul(U,c)),i)for i,c in enumerate(C))
 g=I[-1][0][0]-I[0][0][1]
 assert g==F(rec['diam_K_lower'])and 2*g==F(rec['diam_K_minus_K_lower'])
 assert L[1]-L[0]==F(rec['stem_width_upper'])
 assert 3+L[0]+Rh[0]-G==F(rec['guard_margin_lower'])
 # Recheck each matched loop family fixes the exact rational level
 # independently of sampling; prior full literal audits separately
 # verify pressure and guard, and here suffix legality relevant to
 # mixed-arm proofs is checked for all possible seams by states.
 def tr(m):return m[0],m[2],m[1],m[3]
 h0=(0,t.denominator,t.denominator,3*t.denominator-t.numerator)
 h=mul(mul(tr(mat(u)),h0),mat(v));assert h[0]*h[3]-h[1]*h[2]in (t.denominator**2,-t.denominator**2)
 for i,(p,q)in enumerate(P):
  assert mul(mul(tr(C[i]),h),mat(q))in (h,tuple(-z for z in h))
 H=unite((down(a*S),up(b*S))for (a,b),i in I)
 assert len(H)==rec['rounded_left_hull_components']
 codes={I[(len(I)-1)*i//31][1]for i in range(32)};V=[]
 for i in sorted(codes):
  X=mul(U,C[i]);i0=hmat(X)
  while i0[1]-i0[0]>=F(1,10**28):
   X=mul(X,C[i]);i0=hmat(X)
  V.append(i0)
 assert len(V)==rec['sampled_actual_periodic_codes']
 levels.append((t,L,Rh,H,V,g))
 print('level',k,'replayed',file=sys.stderr,flush=True)
safe=[];Srows=[];Hrows=[];Arows=[];WIT=set();OLD=set()
for i,j in product(range(15),repeat=2):
 t,L,Rh,H,V,g=levels[i];t2,L2,R2,H2,V2,g2=levels[j]
 a=3+L[0]+R2[0];b=3+L[1]+R2[1];good=G<a and b<F('4.52173')
 p=A['pair_matrix'][i*15+j]
 assert p==dict(i=i,j=j,safe=good,lower=str(a),upper=str(b))
 tlo=down(t2*S);thi=up(t2*S)
 for x,y in H:
  for z,w in H2:
   l=tlo+x-w;r=thi+y-z
   if r>=W[0]*S and l<=W[1]*S:
    Arows.append((l,r))
    if good:Hrows.append((l,r))
 if not good:continue
 safe.append((i,j));Srows.append((a,b))
 for x,y in V:
  for z,w in V2:
   l=down((t2+x-w)*Q);r=up((t2+y-z)*Q)
   if l>=W[0]*Q and r<=W[1]*Q:
    WIT.add((l,r))
    if i<13 and j<13:OLD.add((l,r))
for t,*_ in levels:
 x=t*Q;l,r=down(x),up(x);WIT.add((l,r));OLD.add((l,r))
sg=holes(Srows,*W);hg=holes(Hrows,int(W[0]*S),int(W[1]*S));ag=holes(Arows,int(W[0]*S),int(W[1]*S))
assert len(safe)==A['safe_pairs']and len(sg)==A['stem_outer_gap_count']
assert max((b-a for a,b in sg),default=F(0))==F(A['max_stem_outer_gap'])
for gaps,keys in [(hg,('rounded_loop_outer_gap_count','max_rounded_loop_outer_gap','max_rounded_loop_outer_gap_endpoints')),(ag,('all_pairs_outer_gap_count','all_pairs_max_rounded_outer_gap','all_pairs_max_gap_endpoints'))]:
 assert len(gaps)==A[keys[0]]
 m=max(gaps,key=lambda x:x[1]-x[0]);assert F(m[1]-m[0],S)==F(A[keys[1]])and [str(F(x,S))for x in m]==A[keys[2]]
assert sum(g>=spacing for *_,g in levels)==A['radius_ge_spacing_count']
assert sum(2*g>=spacing for *_,g in levels)==A['diam_K_minus_K_ge_spacing_count']
assert len(WIT)==A['witness_interval_count']and len(OLD)==A['point_only_control_interval_count']
O=sorted(OLD);oldstep,P0=max((max(d-a,b-c),((a,b),(c,d)))for (a,b),(c,d)in zip(O,O[1:]))
assert F(oldstep,Q)==F(A['point_only_control_max_step'])and [[str(F(a,Q)),str(F(b,Q))]for a,b in P0]==A['point_only_control_max_step_enclosures']
I=sorted(WIT);step,P=max((max(d-a,b-c),((a,b),(c,d)))for (a,b),(c,d)in zip(I,I[1:]))
assert F(step,Q)==F(A['max_step_between_actual_witnesses_bound'])
assert [[str(F(a,Q)),str(F(b,Q))]for a,b in P]==A['max_step_witness_enclosures']
# Distinct count: earliest closing interval, discard any touching or overlapping it.
end=None;distinct=0
for l,r in sorted(WIT,key=lambda a:(a[1],a[0])):
 if end is None or l>end:distinct+=1;end=r
assert distinct==A['certified_distinct_witness_count']
oldgap=tuple(map(F,A['old_hole_endpoints']))
assert oldgap==(F(4101501104,10**9),F(4101599482,10**9))
for Hh,keys in [(Hrows,('old_hole_restricted_gaps','old_hole_max_restricted_gap')),(Arows,('old_hole_all_pairs_restricted_gaps','old_hole_all_pairs_max_restricted_gap'))]:
 T=holes(Hh,int(oldgap[0]*S),int(oldgap[1]*S));assert len(T)==A[keys[0]]and F(max((b-a for a,b in T),default=0),S)==F(A[keys[1]])
for I0,key in [(O,'old_hole_point_only'),(I,'old_hole_enriched')]:
 lo,hi=(int(x*Q)for x in oldgap);local=[(a,b)for a,b in I0 if lo<=a<=b<=hi]
 end=None;num=0
 for l,r in sorted(local,key=lambda a:(a[1],a[0])):
  if end is None or l>end:num+=1;end=r
 mx=max((max(d-a,b-c)for (a,b),(c,d)in zip(I0,I0[1:])if max(b,d)>=lo and min(a,c)<=hi),default=0)
 assert len(local)==A[key]['witness_interval_count']and num==A[key]['distinct_lower']and F(mx,Q)==F(A[key]['max_local_chain_step'])
print(json.dumps(dict(levels=15,safe_pairs=len(safe),all_pairs_checked=225,all_grid_return_identities_replayed=True,
outer_gaps=len(hg),largest_outer_gap=A['max_rounded_loop_outer_gap_endpoints'],all_pair_outer_gaps=len(ag),
witness_enclosures=len(WIT),distinct_witness_lower=distinct,max_actual_witness_chain_step=str(F(step,Q)),physical_diameter_bounds_checked=True,point_only_control_max_step=str(F(oldstep,Q)),old_hole_local_controls_checked=True),indent=2))
