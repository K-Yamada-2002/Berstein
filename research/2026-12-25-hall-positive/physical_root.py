#!/usr/bin/env python3
"""Exact physical root binding for known Hall C4 positive control."""
from macro_exact import *
S,info=readgraph('hall-k2-m2.graph',[]);A,Q,Z,q0,M=bins('hall-positive.mask')
B,R=S[0][1:3];w='2222';T=matrix(w);r=val(tr(T),F(0))
assert R[0]<=r<=R[1]
a,b=sorted(val(T,x)for x in B)
q=F(1,2);qrow=int((q-q0)*Q/(1-2*q0));assert q0+(1-2*q0)*F(qrow,Q)==q
z0,z1=1,Z-1;assert all(M[qrow][z0:z1])
lo=2*a+2*(b-a)*F(z0,Z);hi=2*a+2*(b-a)*F(z1,Z)
assert lo<hi
print(json.dumps(dict(prefix_left=w,prefix_right=w,shape=str(r),q=str(q),qrow=qrow,z=[z0,z1],sum_interval=list(map(str,(lo,hi))),decimal_display=list(map(float,(lo,hi)))),indent=2))
