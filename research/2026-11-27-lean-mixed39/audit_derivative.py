"""Check fine shape/anchor inputs against all archived #39 untagged outputs."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from math import ceil, floor
from pathlib import Path
import json, sys

def check(dat, metadata, archive):
    data = Path(dat).read_bytes()
    assert sha256(data).hexdigest() == '30c9ab07fc65114f4291227fa6fa4351ff5aee9263e9c2df3d7fcf8fdc426bf2'
    meta = json.loads(Path(metadata).read_bytes())
    arc = Path(archive).read_bytes()
    assert sha256(arc).hexdigest() == '62d69d1ac23f53f3ac8d9be60d5cc649adc43f7ff7fc48b98671db492b7dfc5a'
    bans = sorted(meta["forbidden"])
    assert bans == ["1313", "21312", "3131"]
    proper = {v[:i] for v in bans for i in range(len(v))}
    def context(w):
        return max((v for v in proper if w.endswith(v)), key=len)
    def legal(w):
        return all(v not in w for v in bans)
    states = [tuple(k) for k in meta["geometry"]]
    exts = meta["ext"]
    reps = meta["prototypes"]
    def key(w):
        return context(w),len(w)%2,w[-2:]
    assert len(set(states)) == len(states) == 26 and len(set(exts)) == len(exts) == 337
    assert all(key(w) == k and legal(w) for w,k in zip(reps, states, strict=True))

    def inner(s,j):
        p,k,t = states[s]
        if not legal(p+str(j)):
            return None
        return states.index((context(p+str(j)),1-k,(t+str(j))[-2:]))
    edges = [(i,j,k) for i in range(26) for j in range(1,4) if (k:=inner(i,j)) is not None]
    assert len(edges) == 70

    def refine(box,u):
        vals = tuple(sorted(F(1,int(u)+x) for x in box))
        return vals
    @cache
    def mat(w):
        a,b,c,d=1,0,0,1
        for j in map(int,w):
            a,b,c,d=b,a+b*j,d,c+d*j
        return a,b,c,d
    def fold(w,iv):
        a,b,c,d=mat(w)
        return tuple(sorted((a*x+b)/(c*x+d) for x in iv))
    def shape(w):
        _,_,c,d=mat(w)
        return F(c,d)
    def hull(v):
        return min(x[0] for x in v), max(x[1] for x in v)
    J=(F(2637,10000),F(7914,10000))
    def contains(box, v):
        return box[0] <= v[0] <= v[1] <= box[1]
    R=[fold(w[-max(2,len(context(w))):][::-1],J) for w in reps]
    source_words = meta["seed_words"]
    assert set(source_words) == {"11","12","1211","1221","132","133","1311","1332",
      "12123121231211","1212312123122","2123313312111","2123313312121"}
    seeds=[[] for _ in range(26)]
    for u in source_words:
        i=states.index(key(u))
        point=(shape(u),)*2
        if contains(R[i],point):
            seeds[i].append(point)
    for _ in range(10):
        links=[a.copy() for a in seeds]
        for i,d,j in edges:
            links[j].append(refine(R[i],d))
        S=[hull(v) if v else old for v,old in zip(links,R,strict=True)]
        assert all(contains(a,b) for a,b in zip(R,S,strict=True))
        R=S
    Q=2**51
    fine=[(floor(Q*a),ceil(Q*b)) for a,b in R]
    D=[(F(a,Q),F(b,Q)) for a,b in fine]
    assert len(set(fine)) == 13
    assert all(contains(D[j],refine(D[i],d)) for i,d,j in edges)
    for _,_,l,r,g,*_ in json.loads(arc)["chain"]:
        i,j=states.index(key(l)),states.index(key(r))
        assert g==26*i+j and legal(l) and legal(r)
        assert contains(D[i],(shape(l),)*2) and contains(D[j],(shape(r),)*2)

    @cache
    def anchor(ctx,par):
        seen,w={},""
        while (ctx,par) not in seen:
            seen[ctx,par]=len(w)
            u=next(c for c in ("321" if par==0 else "123") if legal(ctx+c))
            ctx,par=context(ctx+u),1-par
            w+=u
        k=seen[ctx,par]
        p,c=w[:k],w[k:]
        c=next(c[:i] for i in range(1,len(c)+1)
          if len(c)%i==0 and c[:i]*(len(c)//i)==c)
        while p and p[-1]==c[-1]:
            p,c=p[:-1],c[-1]+c[:-1]
        assert not p
        return c
    anchors=[anchor(p,k) for p,k,s in states]
    assert len(set(anchors))==12
    crops=[fold((u*26)[:26],(F(1,4),F(4,5))) for u in anchors]

    lines=iter(data.decode().splitlines())
    magic,N,E,L,H,T,P,A=next(lines).split()
    assert magic=="FREIMAN_DYADIC_GRAPH_V1"
    N,E,L,H,T,P,A=map(int,(N,E,L,H,T,P,A))
    assert (N,E,L,H,T,P,A)==(26,337,-140,140,32,17159,0)
    for _ in range(T+P+H-L+2):
        next(lines)
    U=2**48
    old_shapes,old_anchors,rows=[],[],[]
    for i in range(N):
        next(lines)
        parity,lo,hi,root,ntail=map(int,next(lines).split())
        assert parity==states[i][1]
        assert (lo,hi)==(floor(U*R[i][0]),ceil(U*R[i][1]))
        old_shapes.append((F(lo,U),F(hi,U)))
        tail=[tuple(map(int,next(lines).split())) for _ in range(ntail)]
        raw=fold((anchors[i]*90)[:90],J)
        assert tail[root]==(floor(U*raw[0]),ceil(U*raw[1]))
        old_anchors.append(tuple(F(x,U) for x in tail[root]))
        for word in exts:
            row=list(map(int,next(lines).split()))
            if row==[-1]:
                assert not legal(states[i][0]+word)
                continue
            j,_,tag,lo,hi,*_=row
            assert legal(states[i][0]+word) and states[j]==key(reps[i]+word)
            if tag==0:
                rows.append((i,word,j,lo,hi))
    assert next(lines,None) is None and len(rows)==6176

    def corners(i,w,j,s,x,y):
        a,b,c,d=mat(w)
        return [(F(1+r*xx,d+r*b+(c+r*a)*yy))**2
                for r in s[i]
                for xx,yy in ((x[i][0],y[j][1]),(x[i][1],y[j][0]))]
    counts=Counter()
    for i,w,j,lo,hi in rows:
        fine_bounds=corners(i,w,j,D,crops,crops)
        assert all(F(lo,U)<=x<=F(hi,U) for x in fine_bounds),(i,w,j)
        coarse=corners(i,w,j,old_shapes,old_anchors,old_anchors)
        if min(coarse)<F(lo,U) or max(coarse)>F(hi,U):
            counts["coarse failures"]+=1
        if (i,w)==(0,"1"):
            assert min(coarse)<F(lo,U) and F(hi,U)<max(coarse)
            assert (lo,hi)==(65427945440415,67486749300667)
    assert counts["coarse failures"]==47
    return fine, edges, anchors, rows

if __name__=="__main__":
    fine, edges, anchors, rows=check(*sys.argv[1:4])
    print("6176/6176 fine-bound rows checked, 47 failures with coarse inputs as expected")
    print("26 shape boxes, 70 one-digit transitions; 12 distinct anchors")
    Path("derivative-data.json").write_text(json.dumps(
        {"fine":fine,"edges":edges,"anchors":anchors,"rows":rows},separators=(",",":"))+"\n")
