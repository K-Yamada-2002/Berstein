from fractions import Fraction as F
from pathlib import Path
import json,sys,gzip
from itertools import product
M=json.load(open(sys.argv[1]));J=(F(5,19),F(19,24));G=F(139957,34155);W=(F(41,10),F(2051,500));spacing=F(1,5000)
def read(p):
 return json.load(gzip.open(p,'rt')if p.endswith('.gz')else open(p))
def mat(w):
 a,b,c,d=1,0,0,1
 for k in w:a,b,c,d=b,a+int(k)*b,d,c+int(k)*d
 return a,b,c,d
def hull(w):
 a,b,c,d=mat(w);return tuple(sorted((a*x+b)/(c*x+d)for x in J))
def floor(x):return x.numerator//x.denominator
def ceil(x):return -floor(-x)
def merge(rows):
 out=[]
 for a,b in sorted(rows):
  if out and a<=out[-1][1]:out[-1]=(out[-1][0],max(b,out[-1][1]))
  else:out.append((a,b))
 return out
def merge_gaps(rows,lo,hi):
 z=lo;g=[]
 for a,b in merge(rows):
  if b<lo or a>hi:continue
  a=max(a,lo);b=min(b,hi)
  if z<a:g.append((z,a))
  z=max(z,b)
 if z<hi:g.append((z,hi))
 return g
def num(x):return str(x)
levels=[];SCALE=10**9;WSCALE=10**24
for k in range(15):
 R=read(M[str(k)]);t=F(R['t']);assert t==((W[0]+k*spacing)if k<11 else F(775,189)if k==11 else F(857,209)if k==12 else F(525,128)if k==13 else F(808,197))
 u,v=R['prefix'];P=R['returns'];L,Rh=hull(u),hull(v)
 # Orientation can be swapped since the two physical exact arms
 # are related by y=t-3-x, and the ordinary language is symmetric.
 swap=sum(L)>sum(Rh)
 if swap:u,v=v,u;P=[[b,a]for a,b in P];L,Rh=Rh,L
 assert all(w[:2]in ('11','12','21','22')for w in [u,v])
 intervals=sorted((hull(u+a),z)for z,(a,b)in enumerate(P))
 g=intervals[-1][0][0]-intervals[0][0][1];assert g>0
 # Every full left loop cylinder encloses an actual K point; this
 # computes an outer cover of K by dyadic/rational endpoint rounding.
 H=merge((floor(a*SCALE),ceil(b*SCALE))for (a,b),z in intervals)
 # Use at most 32 actual periodic witnesses per family, spread by
 # left physical coordinate. Repeating an available loop forever
 # gives a real strict marked pair at t.
 ids=sorted({intervals[(len(intervals)-1)*i//31][1]for i in range(32)})
 samples=[]
 for i in ids:
  a,b=P[i];w=u+a
  while True:
   I=hull(w)
   if I[1]-I[0]<F(1,10**28):break
   w+=a
  samples.append(I)
 # independent physical stem rectangle verification, not relying
 # on actual equality witnesses for the mixed-combination guard.
 lo=3+L[0]+Rh[0];hi=3+L[1]+Rh[1]
 assert G<lo<t<hi<F('4.52173')
 levels.append(dict(t=t,k=k,L=L,R=Rh,swap=swap,dim=R['s'],stems=[u,v],loops=len(P),g=g,width=L[1]-L[0],intervals=H,samples=samples,guard=lo-G))
 print('level',k,str(t),len(u),len(v),R['s'],len(P),'radius>=',float(g),flush=True,file=sys.stderr)
# All safe ordered cross-rectangle combinations.
safe=[];stemrows=[];hullrows=[];hullrows_all=[];witnesses=set();oldwitnesses=set();pair_receipts=[]
for x,y in product(levels,repeat=2):
 lo=3+x['L'][0]+y['R'][0];hi=3+x['L'][1]+y['R'][1]
 good=G<lo and hi<F('4.52173')
 pair_receipts.append(dict(i=x['k'],j=y['k'],safe=good,lower=str(lo),upper=str(hi)))
 t_lo=floor(y['t']*SCALE);t_hi=ceil(y['t']*SCALE)
 for a,b in x['intervals']:
  for c,d in y['intervals']:
   l=t_lo+a-d;h=t_hi+b-c
   if h>=int(W[0]*SCALE) and l<=int(W[1]*SCALE):hullrows_all.append((l,h))
 if not good:continue
 safe.append((x['k'],y['k']));stemrows.append((lo,hi))
 # Right matched set equals t_j-3-K_j. Outer rounded hulls give
 # t_j + K_i - K_j. Integer endpoints retain rigorous inclusions.
 
 for a,b in x['intervals']:
  for c,d in y['intervals']:
   l=t_lo+a-d;h=t_hi+b-c
   if h>=int(W[0]*SCALE) and l<=int(W[1]*SCALE):hullrows.append((l,h))
 for a,b in x['samples']:
  for c,d in y['samples']:
   l=y['t']+a-d;h=y['t']+b-c
   # Retain only enclosures wholly within W, so actual witnesses
   # definitely lie in W. Decimal grid rounding is outward.
   A=floor(l*WSCALE);B=ceil(h*WSCALE)
   if A>=W[0]*WSCALE and B<=W[1]*WSCALE:
    witnesses.add((A,B))
    if x["k"]<13 and y["k"]<13:oldwitnesses.add((A,B))
# The exact rational grid itself contains W endpoints.
for x in levels:
 t=x['t']*WSCALE;a,b=floor(t),ceil(t);witnesses.add((a,b));oldwitnesses.add((a,b))
WIT=sorted(witnesses)
OLD=sorted(oldwitnesses)
oldstep,oldpair=max((max(b2-a,b-a2),((a,b),(a2,b2)))for (a,b),(a2,b2)in zip(OLD,OLD[1:]))
maxstep,pair_step=max((max(b2-a,b-a2),((a,b),(a2,b2)))for (a,b),(a2,b2)in zip(WIT,WIT[1:]))
# Certified distinct count by choosing disjoint enclosure intervals.
distinct=0;end=-10**100
for a,b in sorted(WIT,key=lambda z:(z[1],z[0])):
 if a>end:distinct+=1;end=b
sg=merge_gaps(stemrows,*W)
hg=merge_gaps(hullrows,int(W[0]*SCALE),int(W[1]*SCALE))
hg_all=merge_gaps(hullrows_all,int(W[0]*SCALE),int(W[1]*SCALE))
assert sg==[] or all(a<b for a,b in sg)
maxgap=max(hg,key=lambda z:z[1]-z[0],default=(0,0))
maxgap_all=max(hg_all,key=lambda z:z[1]-z[0],default=(0,0))
oldgap=(F(4101501104,10**9),F(4101599482,10**9))
old_holes=merge_gaps(hullrows,int(oldgap[0]*SCALE),int(oldgap[1]*SCALE))
old_all_holes=merge_gaps(hullrows_all,int(oldgap[0]*SCALE),int(oldgap[1]*SCALE))
def local_stats(I):
 lo,hi=(int(x*WSCALE)for x in oldgap)
 local=[(a,b)for a,b in I if a>=lo and b<=hi]
 end=-10**100;distinct=0
 for a,b in sorted(local,key=lambda z:(z[1],z[0])):
  if a>end:distinct+=1;end=b
 # Include the chain steps whose possible interval crosses any part
 # of the old open hole. This bounds any true gap contained therein.
 mx=max((max(b2-a,b-a2)for (a,b),(a2,b2)in zip(I,I[1:])if max(b,b2)>=lo and min(a,a2)<=hi),default=0)
 return dict(witness_interval_count=len(local),distinct_lower=distinct,max_local_chain_step=str(F(mx,WSCALE)),max_local_chain_step_decimal=float(F(mx,WSCALE)))
out=dict(grid_spacing=str(spacing),window=list(map(str,W)),levels=[dict(k=x['k'],t=str(x['t']),orientation_swapped=x['swap'],stems=x['stems'],stem_lengths=list(map(len,x['stems'])),strict_dimension_lower=x['dim'],loops=x['loops'],diam_K_lower=str(x['g']),diam_K_minus_K_lower=str(2*x['g']),diam_K_lower_decimal=float(x['g']),diam_K_minus_K_lower_decimal=float(2*x['g']),radius_over_grid_spacing=float(x['g']/spacing),stem_width_upper=str(x['width']),guard_margin_lower=str(x['guard']),sampled_actual_periodic_codes=len(x['samples']),rounded_left_hull_components=len(x['intervals']))for x in levels],
safe_pairs=len(safe),unsafe_pairs=225-len(safe),pair_matrix=pair_receipts,
stem_outer_gap_count=len(sg),max_stem_outer_gap=str(max((b-a for a,b in sg),default=F(0))),
rounded_loop_outer_scale=SCALE,rounded_loop_outer_gap_count=len(hg),max_rounded_loop_outer_gap=str(F(max((b-a for a,b in hg),default=0),SCALE)),
max_rounded_loop_outer_gap_endpoints=[str(F(x,SCALE))for x in maxgap],all_pairs_outer_gap_count=len(hg_all),all_pairs_max_rounded_outer_gap=str(F(maxgap_all[1]-maxgap_all[0],SCALE)),all_pairs_max_gap_endpoints=[str(F(x,SCALE))for x in maxgap_all],radius_ge_spacing_count=sum(x["g"]>=spacing for x in levels),diam_K_minus_K_ge_spacing_count=sum(2*x["g"]>=spacing for x in levels),
old_hole_endpoints=list(map(str,oldgap)),old_hole_restricted_gaps=len(old_holes),old_hole_max_restricted_gap=str(F(max((b-a for a,b in old_holes),default=0),SCALE)),old_hole_all_pairs_restricted_gaps=len(old_all_holes),old_hole_all_pairs_max_restricted_gap=str(F(max((b-a for a,b in old_all_holes),default=0),SCALE)),old_hole_point_only=local_stats(OLD),old_hole_enriched=local_stats(WIT),point_only_control_interval_count=len(OLD),point_only_control_max_step=str(F(oldstep,WSCALE)),point_only_control_max_step_decimal=float(F(oldstep,WSCALE)),point_only_control_max_step_enclosures=[[str(F(a,WSCALE)),str(F(b,WSCALE))]for a,b in oldpair],witness_interval_count=len(WIT),certified_distinct_witness_count=distinct,witness_rounding_scale=WSCALE,
max_step_between_actual_witnesses_bound=str(F(maxstep,WSCALE)),max_step_decimal=float(F(maxstep,WSCALE)),max_step_witness_enclosures=[[str(F(a,WSCALE)),str(F(b,WSCALE))]for a,b in pair_step])
print(json.dumps(out,indent=2))
