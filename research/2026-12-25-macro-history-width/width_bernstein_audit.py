#!/usr/bin/env python3
"""Exact coefficient-ratio bounds for relative cylinder width."""
from macro_exact import *
from collections import Counter
def bounds(a,b,x,y,r,t):
 v=(y-x)/(b-a);L=lambda q:(1+a*q)/(1+x*q);H=lambda q:(1+b*q)/(1+y*q)
 old=v*L(t)*H(r),v*L(r)*H(t)
 n0=(1+a*r)*(1+b*r);n2=(1+a*t)*(1+b*t);n1=((1+a*r)*(1+b*t)+(1+a*t)*(1+b*r))/2
 d0=(1+x*r)*(1+y*r);d2=(1+x*t)*(1+y*t);d1=((1+x*r)*(1+y*t)+(1+x*t)*(1+y*r))/2
 V=tuple(v*n/d for n,d in zip((n0,n1,n2),(d0,d1,d2)))
 new=max(old[0],min(V)),min(old[1],max(V))
 assert 0<old[0]<=new[0]<=new[1]<=old[1]
 for k in range(9):
  u=r+(t-r)*F(k,8); w=v*L(u)*H(u)
  assert new[0]<=w<=new[1]
 return old,new
def audit(graph,bans):
 S,ga=readgraph(graph,bans);counts=Counter();r0=[];r1=[];maximum=F(0);minratio=F(1)
 for i,(_,B,R,E) in enumerate(S):
  for j,w,M in E:
   a,b=B;x,y=sorted(val(M,c)for c in S[j][1])
   for l,h in [(0,4),(0,2),(2,4),(0,1),(1,2),(2,3),(3,4)]:
    r=R[0]+(R[1]-R[0])*F(l,4);t=R[0]+(R[1]-R[0])*F(h,4)
    o,n=bounds(a,b,x,y,r,t);counts['all']+=1
    if o[1]>o[0]:
     counts['nonconstant_old']+=1;rat=(n[1]-n[0])/(o[1]-o[0]);minratio=min(minratio,rat)
     counts['strict']+=rat<1
     if rat<F(1,2):counts['less_half']+=1
     if rat<F(1,10):counts['less_tenth']+=1
     # Sum relative widths; exact ratio of sum is reported.
     r0.append(float((o[1]-o[0])/o[0]));r1.append(float((n[1]-n[0])/n[0]))
 out=dict(graph=graph,sha256=hsh(graph),counts=dict(counts),ratio_of_relative_width_sums=float(sum(r1)/sum(r0)),min_width_ratio=float(minratio),**ga)
 return out
if __name__=='__main__':
 for g,b in zip(sys.argv[1::2],sys.argv[2::2]):
  print(json.dumps(audit(g,json.load(open(b))['bans'])))
