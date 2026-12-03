"""Locate old synthetic holes in the re-normalized chart.
Midpoint approximations only guide exact follow-up.
"""
from pathlib import Path
from fractions import Fraction as F
from functools import cache
from bisect import bisect_right
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'bad2139'))
from lookup_local import read
D=1<<48
old,l,h,T,G,A=read('../w13/candidate');new,lo,hi,NB,NG,B=read('candidate')
# Correspondence is on true product languages, not old copied state values.
B0=old['forbidden'];B1=old['additional_bans']
p1=sorted({s[:t]for s in B0 for t in range(len(s))}|{''},key=len,reverse=True)
p2=sorted({s[:t]for s in B1 for t in range(len(s))}|{''},key=len,reverse=True)
keys={}
for j,w in enumerate(new['prototypes']):
 q=next(k for k in p1 if w.endswith(k));a=next(k for k in p2 if w.endswith(k))
 key=(q,len(w)%2,w[-2:],a)
 assert key not in keys
 keys[key]=j
def trans(i,r):
 k=(*old['geometry'][i],old['copied_base_states'][i][1])
 j=keys[k]
 x,y,z=A[i];u,v,w=B[j]
 r=F(r,D);par=k[1]
 md=lambda box:sum(box)/2
 old0=md(y);old1=md(z);new0=md(v);new1=md(w)
 f=lambda x: (-1 if par else 1)*(x-old0)*(1+r*old0)/(1+r*x)
 return j, (1+r*old0)**2/(1+r*new0)**2, f(new0), f(new1), f(old1),u[0]<=r<=u[1]
test=[(2139,-16,234349433269494,205039268450189,195262834561904,101084604766351),(2297,-111,158198427987581,31247892098923,75395083047497,220791412243752)]
for g,k,t,n,x,y in test:
 r=F(n,D);l0,r0=divmod(g,80)
 i,lam,a,b,z,R=trans(l0,x);j,mu,c,d,s,S=trans(r0,y)
 val=F(t,D)*(z+r*s)
 t0=(val-(a+r*c))/((b-a)+r*(d-c))
 rho=r*mu/lam
 print(json.dumps({'old_geometry':g,'new_geometry':80*i+j,'candidate_t':float(t0),'candidate_rho':float(rho),
        'synthetic_shape_still_in_new_box':[R,S],'inside_unit_atom':0<=t0<=1,
        'ratio_bin':bisect_right([sum(x)/2 for x in NG],rho)-1+lo,
        'old_clipped_shapes':[x,y],'method':'midpoint nomination only'}))
