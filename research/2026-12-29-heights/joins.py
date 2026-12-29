"""Ordinary seams and two nonsingular signed exits at all 11,508 marks."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json
import sys

if not __debug__:
    raise SystemExit("Enable assertions")
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-28-language"))
from dual import BANS, DIGITS, Q, adj, bulk, guards, inputs, matrix, product2, relation, segment

CUTOFF=Q(1,10000)
PAD=24


def complement(w):
    assert len(w)>=2
    if w[0]=="1":
        if w[1]=="3":
            return None
        z=str(1+int(w[1]))+w[2:]
    else:
        z="1"+str(int(w[0])-1)+w[1:]
    assert matrix(z)==product2((-1,1,0,1),matrix(w))
    return z


def det(a):
    return a[0]*a[3]-a[1]*a[2]


def residual(q,a,b):
    p,n=(q-4).as_integer_ratio()
    z=matrix(complement(b))
    h=product2(adj(z),product2((n,-p,0,n),matrix(a)))
    return tuple(k*det(z) for k in h)


def upper(w):
    return segment(w)[1]


def visible(w,k):
    return max([Q(4)]+[3+upper(w[:i][::-1]+k)+upper(w[i+1:])
                       for i,d in enumerate(w[:15]) if d=="3"])


def choices(q,u,v,l,r):
    for symbol,(x,y) in enumerate(zip(l,r)):
        m=max(1,-((min(len(u),len(v))-31)//min(len(x),len(y))))
        left,right=u+x*m,v+y*m
        assert min(len(left),len(right))>=31
        for swap,(a,b) in enumerate(((left,right),(right,left))):
            z=complement(b)
            if not z:
                continue
            ok=""
            highest=Q(4)
            for k in DIGITS:
                middle=3+upper(z)+upper(a) if k=="3" else Q(4)
                ceiling=max(visible(z,k),visible(a,k),middle)
                if ceiling<q-CUTOFF:
                    highest=max(highest,ceiling)
                    ok+=k
            if len(ok)>=2:
                return symbol,m,swap,a,b,ok,highest
    raise ValueError(q)


def exit_word(w,rule):
    # No forbidden completion at or after the explicitly appended exit.
    ctx=w[-(max(map(len,BANS[rule]))-1):]
    for p in ("","1","2","3","11","22","33"):
        word=ctx+p+"2"*PAD
        if all(not word[:j].endswith(BANS[rule])
               for j in range(len(ctx)+1,len(word)+1)):
            return p
    raise ValueError((w,rule))


def joins(q,a,b,x,y,rule):
    # x and y are in the chosen physical orientation A,B.
    p,n=(q-4).as_integer_ratio()
    z=complement(b)
    g=residual(q,a,b)
    sign=det(matrix(z))
    assert abs(det(g))==n*n and sign==-det(matrix(b))
    for v,w in zip(x,y):
        assert product2(g,matrix(v))==product2(matrix(w),g)
    result=[]
    for i,j in [(0,1),(1,0)]:
        l,r=x[i]*4,y[j]*4
        u=l+exit_word(l,rule)+"2"*PAD+(r+exit_word(r,rule))[::-1]
        h=product2(g,matrix(u))
        k=sign*(h[1]-h[2])
        assert abs(k)>2*n and abs(det(h))==n*n
        aa,bb,cc,dd=matrix(a+u+z[::-1])
        assert n*(bb-cc)-p*dd==k and abs(aa*dd-bb*cc)==1
        assert (h[1]+h[2])**2-4*h[0]*h[3] == k*k-4*det(h)>0
        result.append((k,u))
    assert result[0][0]*result[1][0]<0
    return result


def verify(q,row,top):
    tag,u,v,a,b,c,d=row
    rule={"X":"S","Y":"F"}.get(tag,tag)
    assert rule in BANS and a[0]!=c[0] and b+d!=d+b
    l,r=(a,c),(b,d)
    assert min(map(len,(u,v,a,b,c,d)))>0
    guard,sites,exits=guards(rule,q,u,v,l,r,top[rule])
    assert guard>Q(1,1000)
    h=relation(q,u,v)
    for x,y in zip(l,r):
        assert product2(matrix(x),h)==product2(h,matrix(y))
        assert len(x)%2==len(y)%2
    cost=sum(matrix(a)[2:])*sum(matrix(c)[2:])
    assert cost<2**50
    w,m,s,A,B,ok,high=choices(q,u,v,l,r)
    assert q-high>CUTOFF and w==0 and "2" in ok
    pairs=joins(q,A,B,r,l,rule) if s else joins(q,A,B,l,r,rule)
    return (w,m,s,ok,pairs),guard,sites,exits,cost,q-high


def checked_data():
    table=inputs()
    patch={}
    for line in (HERE/"changes.txt").read_text().splitlines():
        t,*v=line.split()
        q=Q(t)
        assert q in table and q not in patch
        patch[q]=v
        _,u,w,a,b,c,d=table[q]
        try:
            choices(q,u,w,(a,c),(b,d))
        except ValueError as exc:
            assert exc.args==(q,)
        else:
            raise AssertionError(("unnecessary patch",q))
    assert len(patch)==21
    table.update(patch)
    return table


def neighbor_examples():
    # Empty middle word. Paired inputs from the rank-one note.
    h=(-7,8,9,4)
    assert h[1]-h[2]==-1 and det(h)==-100
    assert 1-4*det(h)==401
    result={}
    for q,a,b in [(Q(41,10),"12122","21221"),(Q(43,10),"12111111122","112132221")]:
        assert residual(q,a,b)==h
        v=[]
        for j in range(4):
            z=complement(b)
            aa,bb,cc,d=matrix(a+z[::-1])
            u,w=matrix(b)[2:]
            assert 10*d==-7*u*u+17*u*w+4*w*w
            r=4+Q(bb-cc,d)
            assert r.denominator==d and 10*d*(r-q)==(-1)**len(b)
            v.append(str(r))
            b+="12221"
            a+="21122"
        result[str(q)]=v
    return result


def audit():
    table=checked_data()
    top={k:bulk(k) for k in BANS}
    kinds=Counter()
    signs=Counter()
    plan=[]
    sites=exits=cost=bound=0
    gap=margin=Q(1)
    for q,row in sorted(table.items()):
        v,g,s,e,c,h=verify(q,row,top)
        kinds[v[0],v[2],v[3]]+=1
        signs[tuple((len(z)%2 for z in (row[3],row[5])))]+=1
        gap=min(gap,g)
        margin=min(margin,h)
        sites+=s
        exits+=e
        cost=max(cost,c)
        bound=max(bound,max(abs(k) for k,u in v[-1]))
        plan.append((str(q),v))
    assert len(plan)==11508
    assert gap>CUTOFF+Q(1,2**12)
    assert Q(2,2**30)<Q(1,10**8)
    return dict(neighbors=neighbor_examples(),points=len(plan),types=sorted(kinds.items()),parities=sorted(signs.items()),
                max_cost=cost,bulk={k:str(v) for k,v in top.items()},
                stem_sites=sites,exits=exits,guard=str(gap),seam_margin=str(margin),
                max_abs_skew=bound,
                signed_plans_sha256=sha256(json.dumps(plan,separators=(",",":")).encode()).hexdigest(),
                changes_sha256=sha256((HERE/"changes.txt").read_bytes()).hexdigest())


if __name__=="__main__":
    print(json.dumps(audit(),indent=2))
