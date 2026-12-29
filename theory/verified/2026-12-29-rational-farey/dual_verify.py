"""Exact independent audit of the signed short/structured Farey witnesses.
The generated manifest supplies only choices, not heights or guards.
"""
import audit as a
from fractions import Fraction as F
from pathlib import Path
import json,hashlib,gzip
from collections import Counter

base,patch=a.words()
dir=Path(__file__).resolve().parent
file=dir/"dual-farey-witnesses.txt.gz"
raw=gzip.decompress(file.read_bytes())
duals={F(l.split()[0]):l.split()[1:] for l in gzip.decompress((dir/"dual-rows.txt.gz").read_bytes()).decode().splitlines()}
# For very long exact stems, truncate each arm after 28 digits, enclosing
# the remainder by the invariant J. This gives a conservative upper
# bound, not a floating or unverified approximation.
a.upper=lambda w:a.box(w[:28])[1]
seen_rows=set()
seen=set();signs=Counter();lens=Counter();depth=0;min_margin=F(1);min_guard=F(1);maxD=0;count=0;types=Counter()
for row in raw.decode().splitlines():
    q0,s0,sym0,m0,swap0,last0,U0,flip0=row.split()
    q=F(q0);sgn,sym,m,swap,last,flip=map(int,(s0,sym0,m0,swap0,last0,flip0))
    assert sgn in (-1,1) and sym in (0,1) and swap in (0,1) and last in (0,1) and flip in (0,1)
    assert (q,sgn) not in seen
    seen.add((q,sgn))
    tag,u,v,b,c,d,e=duals[q];rule=tag
    orig=base[q]
    assert (b,c,d,e)==tuple(x[::-1] for x in orig[3:])
    assert orig[3][0]!=orig[5][0] and sum(a.mat(orig[3])[2:])*sum(a.mat(orig[5])[2:])<2**50
    seen_rows.add(q)
    bs=a.BANS[rule]
    L=(b,d);R=(c,e);n=q.denominator
    assert m>0 and min(len(u),len(v))+m*min(len(L[sym]),len(R[sym]))>=31
    assert m==1 or min(len(u),len(v))+(m-1)*min(len(L[sym]),len(R[sym]))<31
    A,B=u+L[sym]*m,v+R[sym]*m
    X,Y=L,R
    if swap:A,B=B,A;X,Y=Y,X
    H=a.proof_H(q,A,B)
    for x,y in zip(X,Y):assert a.mul(H,a.mat(x))==a.mul(a.mat(y),H) and len(x)%2==len(y)%2
    ok,margin=a.seam(q,A,B);assert len(ok)>=2 and "2" in ok
    min_margin=min(min_margin,q-margin)
    # independently verify the original marked stem at both orientations and
    # all reachable typed suffixes, rather than relying on a search witness.
    min_guard=min(min_guard,q-max(a.stem_upper(u,v,L,R,bs),a.bulk(bs)))
    assert min_guard>F(1,1000)
    a.safe_tail(u,L,bs);a.safe_tail(v,R,bs)
    if flip:
        i=next(i for i,w in enumerate(X) if len(w)%2)
        A+=X[i];B+=Y[i]
    A+=X[last]*4;B+=Y[last]*4
    assert a.proof_H(q,A,B)==H
    U="" if U0=="-" else U0
    assert set(U)<=set("123")
    assert a.short_join(A,B,U,bs),(q,sgn,U)
    # independent direct local height check across the far join, including
    # the new middle digits and every touched radius-window rival 3.
    rad=1 if rule=="S" else 2
    w=A[-2*rad:]+U+B[-2*rad:][::-1]
    for i in range(rad,len(w)-rad):
        if w[i]=="3":
            h=3+a.upper(w[i-rad:i][::-1])+a.upper(w[i+1:i+rad+1])
            assert h<q-F(1,1000),(q,sgn,U,w,h)
    k,D,h,P=a.folding(q,A,B,U,H)
    assert abs(k)==1 and k==sgn and h.denominator==D and n*D*(h-q)==sgn
    assert abs(h-q)<F(1,10**8)
    # Second independent even final repeat leaves sign and H fixed and the
    # same local and ordinary seam guards apply. This catches a hidden
    # word-dependent skew instead of merely testing a single output.
    A2=A+X[last]*2;B2=B+Y[last]*2
    assert a.proof_H(q,A2,B2)==H and a.short_join(A2,B2,U,bs)
    k2,D2,h2,P2=a.folding(q,A2,B2,U,H)
    assert k2==k and h2.denominator==D2 and D2>D and abs(h2-q)<abs(h-q)
    signs[q]+=1;lens[len(U)]+=1;types[(sgn,flip)]+=1;count+=1
    depth=max(depth,len(U));maxD=max(maxD,D)
assert seen_rows==set(duals)
print(json.dumps(dict(signed_bases=count,both=sum(c==2 for c in signs.values()),
                      only_one=sum(c==1 for c in signs.values()),at_least_one=len(signs),
                      dual_rows=len(seen_rows),max_middle_length=depth,
                      length_histogram=sorted(lens.items()),sign_flip_types=sorted(types.items()),
                      min_marked_margin=str(min_guard),min_seam_margin=str(min_margin),
                      max_example_denominator_digits=len(str(maxD)),
                      file_sha256=hashlib.sha256(raw).hexdigest()),indent=2))
