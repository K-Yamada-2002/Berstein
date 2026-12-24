"""Independent rational audit of the fixed-row finite cylinder exclusions.
Uses exact rational endpoints and unrounded continued-fraction hull recursion;
no C++ interval routine imported. The conclusion is about the uniform chart.
"""
from fractions import Fraction as F
from pathlib import Path
import sys, json
from collections import defaultdict
from functools import lru_cache
Q = 2**40
def merge(ranges):
    out=[]
    for l,h in sorted(ranges):
        if out and l<=out[-1][1]:
            if h>out[-1][1]:out[-1]=(out[-1][0],h)
        else:out.append((l,h))
    return out
def invert(d,r):
    l,h=r
    return 1/(d+h),1/(d+l)
def main(chart,mask,parts,receipt,deletions):
    vals=list(map(int,Path(chart).read_text().split()))
    N,W,D,T,U=vals[:5];assert U==Q and N>0 and W>0 and D>0 and T>0
    st=[vals[5+9*i:5+9*(i+1)] for i in range(N)]
    cuts=vals[5+9*N:5+9*N+W*T+1]
    m=Path(mask).read_text().split();assert list(map(int,m[:2]))==[N,parts]
    ms=m[2:];assert len(ms)==N
    rec=json.loads(Path(receipt).read_text()); sample=rec['sample']; depth=rec['depth']
    # Bound tails through 96 exact transitions starting from [0,1].
    tail=[(F(0),F(1))]*N
    for _ in range(96):
        all_v=[[invert(d+1,tail[t]) for d,t in enumerate(s[:3]) if t>=0]for s in st]
        tail=[(min(x[0]for x in a),max(x[1]for x in a))for a in all_v]
    for _ in range(depth):
        # For the finite cylinder union retain every allowed branch.
        if _==0:unions=[[r]for r in tail]
        unions=[merge([invert(d+1,v) for d,t in enumerate(s[:3])if t>=0 for v in unions[t]])for s in st]
    if depth==0:unions=[[r]for r in tail]
    normed=[]
    for i,(s,mm) in enumerate(zip(st,ms)):
        rs=rec['shape_samples'][i];sl,sh,ml,mh,Ml,Mh=s[3:]
        h=[j for j,z in enumerate(mm)if z=='1'];j=h[0]if sample==1 else h[-1]if sample==2 else h[len(h)//2]
        p,q=(sl+(sh-sl)*j//parts,sl+(sh-sl)*(j+1)//parts)
        assert rs==(p if sample==1 else q if sample==2 else p+(q-p)//2)
        r=F(rs,Q)
        def Nf(z,m,M):
            m,M=F(m,Q),F(M,Q)
            return max(F(0),min(F(1),(z-m)*(1+r*M)/((M-m)*(1+r*z))))
        normed.append(merge([(Nf(l,mh,Mh),Nf(h,ml,Ml)) for l,h in unions[i]]))
    if deletions == "--axes":
        # Exact rational normalized bounds, rounded out once to Q-grid.
        print(N,W,D,Q)
        print(*[cuts[T*k] for k in range(W+1)])
        print(*rec['shape_samples'])
        for rs in normed:
            vals=[]
            for l,h in rs:
                vals.extend([l.numerator*Q//l.denominator,-(-h.numerator*Q//h.denominator)])
            print(len(rs),*vals)
        return
    refl=[sorted((1-h,1-l)for l,h in rs)for rs in normed]
    by=defaultdict(list)
    for line in open(deletions):
        row,atom=map(int,line.split());assert 0<=row<2*N*N*W and 0<=atom<D
        by[row].append(atom)
    checked=0;example=None
    for row,atoms in by.items():
        p,k=divmod(row,W);g,sign=divmod(p,2);i,j=divmod(g,N)
        lo,hi=cuts[T*k],cuts[T*(k+1)]
        r=F(lo if sample==1 else hi if sample==2 else lo+(hi-lo)//2,Q)
        X=normed[i];Y=refl[j]if sign else normed[j]
        # Only hull sums overlapping the range of requested atoms need checking.
        L,H=F(min(atoms),D),F(max(atoms)+1,D)
        pairs=[]
        for l,h in X:
            for u,v in Y:
                a,b=(l+r*u)/(1+r),(h+r*v)/(1+r)
                if a<=H and b>=L:pairs.append((a,b))
        merged=merge(pairs)
        for atom in atoms:
            a,b=F(atom,D),F(atom+1,D)
            assert not any(l<=a and b<=h for l,h in merged),(row,atom)
            checked+=1
            if example is None:
                # exact witness from a positive gap in closed outer intervals
                left=a
                for l,h in merged:
                    if h<left:continue
                    if l>left:break
                    left=max(left,h)
                    if left>=b:raise AssertionError("uncovered range expected")
                right=min([b]+[l for l,h in merged if l>left])
                if left<right:
                    w=(left+right)/2
                    assert a<=w<=b and all(not(l<=w<=h)for l,h in merged)
                    example=dict(row=row,atom=atom,states=[i,j],sign=sign,ratio=str(r),shape=[str(F(rec['shape_samples'][z],Q)) for z in(i,j)],witness=str(w))
    assert checked==rec['removed']
    print(json.dumps(dict(checked=checked,distinct_rows=len(by),source=str(receipt),example=example),indent=2))
if __name__=='__main__':main(sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4],sys.argv[5])
