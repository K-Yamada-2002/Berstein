"""Exact rational transport along two recorded donor paths."""
from fixed import *

root_shape=I(F(414213562373094,10**15),F(414213562373096,10**15))
assert (1+root_shape.l)**2<2<(1+root_shape.h)**2
root_ratio=I(F(10**15-1,10**15),F(1))
# Each line supplies the actual attempted projection, whether or not it was
# useful to the trace. A different path may lead to the same row.
base=[(55991,56744,15,38,0,(1,0,0,1),22,0,(1,0,0,1),60,92,60),
      (56744,26831,-1,10,1,(0,1,1,1),38,0,(1,0,0,1),6,66,7)]
trim=[(55991,56745,14,38,0,(1,0,0,1),22,0,(1,0,0,1),65,69,68),
      (56745,119148,-12,47,0,(1,0,0,1),38,0,(1,0,0,1),63,65,64),
      (119148,26831,-1,10,1,(0,1,1,1),38,0,(1,0,0,1),47,50,47),
      (26831,96511,16,34,0,(1,0,0,1),38,0,(1,0,0,1),24,27,26)]
out={}
for lab,route in [('raw',base),('clipped',trim)]:
    args=(root_shape,root_shape,root_ratio)
    height=I(F(45,d),F(46,d))
    out[lab]=[]
    for row,ch,k,i,ll,f,j,rr,g,A,B,ch_atom in route:
        if height is None:break
        rec,args,z=step(row,k,(i,ll,f),(j,rr,g),chartrow(row)[2],*args,height,A,B)
        assert ch==rec['child']
        rec['next_atom']=ch_atom
        rec['target_slice']=(z.narrow(I(F(ch_atom,d),F(ch_atom+1,d))).report() if z and z.narrow(I(F(ch_atom,d),F(ch_atom+1,d))) else None)
        out[lab].append(rec)
        if not rec['bin_valid']:break
        height=z.narrow(I(F(ch_atom,d),F(ch_atom+1,d))) if z else None
print(json.dumps(out,indent=2))
