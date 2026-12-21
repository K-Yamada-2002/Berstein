"""Outward exact fixed-parameter audit of one trimmed dependency leaf."""
from fractions import Fraction as F
import json
from bisect import bisect_left,bisect_right
import sys
from pathlib import Path

from fixed import *

masks=[list(map(int,line.split())) for line in Path(sys.argv[2]).read_text().splitlines()]
assert len(masks)==2*n*n*w
rd,z=96511,26
i,j,sign,k=chartrow(rd)
assert (i,j,sign)==(38,34,1)
# Interior of the first rejected verifier box, including its residual height.
rx=p(F(450691961767+452733332515,2*Q))
ry=p(F(763227878181+764266742664,2*Q))
r=p(F(396974237427+397594994513,2*Q))
z=F(29474497821314+29477789542494,2*Q*d)
assert F(26,d)<z<F(27,d)
assert crange(k).l<r.l<crange(k).h
K=[crange(k).l for k in range(-w,w)]+[crange(w-1).h]
assert K==sorted(set(K))

def make(base,shape,reflect,depth):
    records=[[] for _ in range(depth+1)]
    m,M=axes(base)
    def add(st,f,word):
        a,b=axes(st)
        if len(word)%2:a,b=b,a
        if not word and st==base:
            x0,x1=p(0),p(1)
        else:
            x0=normalize(shape,matrix(f,a),m,M)
            x1=normalize(shape,matrix(f,b),m,M)
        width=x1-x0
        assert width.l>0
        if reflect:x0,x1=one-x1,one-x0
        records[len(word)].append((st,word,x0,x1,width))
    def visit(st,f,word):
        add(st,f,word)
        for child in (partial[st],second[st]):
            if child>=0:add(child,f,word)
        if len(word)==depth:return
        a,b,c,d=f
        for digit,k in enumerate(states[st][:3],1):
            if k>=0:visit(k,(b,a+b*digit,d,c+d*digit),word+str(digit))
    visit(base,(1,0,0,1),'')
    return records

def run(depth,mask):
    L,R=make(i,rx,False,depth),make(j,ry,bool(sign),depth)
    lfac=one/(one+r); rfac=r*lfac
    A,B=z/lfac.l,z/rfac.l
    checked=0; full=0; kept=0; old=0; strict=[]
    minleft,maxright=None,None
    def sides(l,h):
        nonlocal minleft,maxright
        if h<z:maxright=h if maxright is None else max(maxright,h)
        if l>z:minleft=l if minleft is None else min(minleft,l)
    proof=[]
    for a in range(depth+1):
        for b in range(depth+1-a):
            for u,lword,x0,x1,xw in L[a]:
                lx,hx=x0.l*lfac.l,x1.h*lfac.l
                if lx>z or hx+rfac.l<z:continue
                for v,rr,y0,y1,yw in R[b]:
                    if a+b==0 and (u,v)==(i,j):continue
                    ly,hy=y0.l*rfac.l,y1.h*rfac.l
                    if lx+ly>z or hx+hy<z:continue
                    checked+=1
                    ratio=r*yw/xw
                    start=max(0,bisect_left(K,ratio.l)-1)
                    end=min(2*w-1,bisect_right(K,ratio.h)-1)
                    for idx in range(start,end+1):
                        kk=idx-w
                        parity=sign^((a+b)&1)
                        rev=bool((a&1)^(parity and kk>=0))
                        row=(2*(u*n+v if kk<0 else v*n+u)+parity+1)*w+(kk if kk<0 else -1-kk)
                        full+=1
                        a0=(x0*lfac+y0*rfac)
                        a1=(x1*lfac+y1*rfac)
                        if a0.h<=z<=a1.l:
                            kept+=1
                            if not proof:
                                proof=[lword or '-',rr or '-',row,kk,a0.report(),a1.report()]
                        pairs=mask[row]
                        for l0,h0 in zip(pairs[::2],pairs[1::2]):
                            if rev:l0,h0=d-h0,d-l0
                            l= ((d-l0)*a0.l+l0*a1.l)/d
                            h= ((d-h0)*a0.h+h0*a1.h)/d
                            if l<=z<=h:
                                old+=1
                                low=((d-l0)*a0.h+l0*a1.h)/d
                                high=((d-h0)*a0.l+h0*a1.l)/d
                                if low<z<high and K[idx]<ratio.l<=ratio.h<K[idx+1]:
                                    strict.append([lword or '-',rr or '-',row,kk,l0,h0,I(low,high).report()])
                            else:sides(l,h)
    return dict(depth=depth,hulls_at_point_before_width_filter=checked,possible_full_table=full,strict_full_table=kept,
                mask_outer_bands_at_point=old,strict_full_witness=proof,strict_old_bands_at_point=strict,
                nearest_audited_eligible_mask_bound_left=(I(maxright,maxright).report() if maxright is not None else None),
                nearest_audited_eligible_mask_bound_right=(I(minleft,minleft).report() if minleft is not None else None))

out=[run(int(a),masks) for a in sys.argv[3:]]
print(json.dumps(out,indent=2))
