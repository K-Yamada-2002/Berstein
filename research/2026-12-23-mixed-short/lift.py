"""Two-level substate for a wider neighboring-cylinder bundle.

Ordinary state O has three digit branches. Keep 2,3 whole and restrict
the 1-child to its two-digit lower-tail group (12), retaining its lower
part after F_1. This is broader than 23 and narrower than O. It does not
impose a new global ban. The next digit consumes the extra local constraint.
"""
from blend import A,B
from chart import Chart,UNIT,shape_image,ratio_cuts
from adaptive import Separated
from pathlib import Path
from fractions import Fraction as F
import json,sys

HERE=Path(__file__).resolve().parent
SHORT13=json.loads((HERE/'blend8.json').read_text())['bans']

def make(bans,w,D,scale,T,mode='low',memory='0'):
    if memory=='0':
        C=Chart(tuple(bans),w,D,scale,memory=1,group='23+12')
    else:
        Separated.eps=F(memory)
        C=Separated(tuple(bans),w,D,scale,memory=1,group='23+12')
    n0=C.n
    third=[-1]*n0
    C.second=list(C.second)+[-1]*(n0-len(C.second))
    for i in range(len(C.reps)):
        a,b,c=C.edges[i]
        if min(a,b,c)<0:continue
        # All child restrictions have the source's shape by construction.
        if mode=='low':
            t=C.second[a]
            if t<0:continue
            row=(t,b,c)
        elif mode=='high':
            t=C.partial[c]
            if t<0:continue
            row=(a,b,t)
        else: raise ValueError
        assert all(q>=0 for q in row)
        # The extremes of next-digit branches are disjoint. On F_d order is reversed.
        lo=shape_image(C.ends[row[2]][2:],3)
        hi=shape_image(C.ends[row[0]][:2],1)
        assert lo[1]<hi[0]
        if lo+hi==C.ends[i]:continue
        j=len(C.edges)
        C.edges.append(row)
        C.ends.append(lo+hi)
        C.shapes.append(C.shapes[i])
        C.partial.append(-1); C.second.append(-1); third.append(-1)
        third[i]=j
        for d,k in enumerate(row,1):
            a,b=shape_image(C.shapes[j],d)
            assert C.shapes[k][0]<=a<b<=C.shapes[k][1]
    return C,third,n0

def main():
    out,w,D,s,T,name,mode,mem=sys.argv[1:]; w,D,T=map(int,(w,D,T))
    bans={'A':A,'B':B,'short13':SHORT13}[name]
    C,third,n0=make(bans,w,D,s,T,mode,mem)
    d=Path(out)
    with d.with_suffix('.graph').open('w') as f:
        print(len(C.edges),UNIT,file=f)
        for i,(tr,r,e) in enumerate(zip(C.edges,C.shapes,C.ends)):
            word=''.join(map(str,C.reps[i])) if i<len(C.reps) else '-'
            print(*tr,*r,*e,word,C.partial[i],file=f)
        print(*C.second,file=f); print(*third,file=f)
    with d.with_suffix('.chart').open('w') as f:
        print(len(C.edges),w,D,T,UNIT,file=f)
        for tr,r,e in zip(C.edges,C.shapes,C.ends):print(*tr,*r,*e,file=f)
        print(*ratio_cuts(w,T,s),file=f)
        print(*C.partial,file=f);print(*C.second,file=f);print(*third,file=f)
    print('states',n0,'->',len(C.edges))
if __name__=='__main__':main()
