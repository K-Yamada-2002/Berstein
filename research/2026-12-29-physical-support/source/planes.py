"""Second replay using affine halfspaces, three-plane intersections and
independent subtraction of individual target cells. No import of cover.py.
"""
from functools import lru_cache
from itertools import combinations
import json
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent
S = 1 << 32
GRID = 36
BANS = ("1313","3131","21312")
LABELS = ("1","13","131","2","21","213","2131","3","31","313")


def add(f,g):
    return tuple(a+b for a,b in zip(f,g))


def mul(r,f):
    return tuple(r*a for a in f)


def sub(f,g):
    return tuple(a-b for a,b in zip(f,g))


def dot(h,v):
    a,b,c,d = h
    x,y,z,w = v
    return a*x+b*y+c*z+d*w


def vertex(u,v,w):
    # Intersection in the chart (1,q,G,Z). All coordinates have one denominator.
    a,b,c,d = u
    e,f,g,h = v
    x,y,z,t = w
    ab,ac,ad,bc,bd,cd = a*f-b*e,a*g-c*e,a*h-d*e,b*g-c*f,b*h-d*f,c*h-d*g
    k = bc*t-bd*z+cd*y
    if k==0:
        return
    m,n,o = -ac*t+ad*z-cd*x,ab*t-ad*y+bd*x,-ab*z+ac*y-bc*x
    i = gcd(k,m,n,o)*(1 if k>0 else -1)
    return k//i,m//i,n//i,o//i


def meet(hs,u,v,w):
    a = vertex(u,v,w)
    return a if a and all(dot(h,a)>=0 for h in hs) else None


def polytope(hs):
    vs = {meet(hs,*c) for c in combinations(hs,3)} - {None}
    assert len(vs)==8
    return hs,vs


def keep(hs,vs):
    assert len(vs)>=4
    # A constraint that is tight at fewer than three vertices cannot
    # support a facet of a full-dimensional bounded three-polytope.
    return tuple(h for h in hs if sum(dot(h,v)==0 for v in vs)>=3), vs


def remove(poly, constraints):
    # Try the target cell as a whole before actually splitting a fragment.
    hs,vs = poly
    active = []
    for f in constraints:
        signs = [dot(f,p) for p in vs]
        if max(signs)<=0:
            return [poly]
        if min(signs)<0:
            active.append(f)
    pieces = []
    for f in active:
        plus,minus = set(),set()
        for p in vs:
            d = dot(f,p)
            if d>=0:
                plus.add(p)
            if d<=0:
                minus.add(p)
        if not vs-minus:
            return [poly]
        if not vs-plus:
            continue
        rim = {meet(hs,h,g,f) for h,g in combinations(hs,2)} - {None}
        assert len(rim)>=3
        pieces.append(keep(hs+(mul(-1,f),),minus|rim))
        hs,vs = keep(hs+(f,),plus|rim)
    return pieces


P = (1,-1,0,0)
Q = (0,1,0,0)
G = (0,0,1,0)
Z = (0,0,0,1)


def box(row,lo,hi,coeff,pad):
    i,j,sign,k = row
    p,q,g,z = coeff
    total = add(p,q)
    ends = [cuts[k],cuts[k+1]]
    r = add(mul(radii[j],p),mul(radii[i],q))
    def qmin(v,d):
        return sub(mul(S*d,q),mul(v,total))
    def lower(u,d):
        return sub(mul(d*d,z),mul(u,add(mul(d,total),mul(u,g))))
    if pad:
        a,b = ends
        n = 100000
        shape = [add(mul(10001,r),mul(sign*S*10000,g)) for sign in (-1,1)]
        return (qmin(a*n-S,n),mul(-1,qmin(b*n+S,n)),*shape,
                lower((lo-18)*n-36,36*n),mul(-1,lower((hi-18)*n+36,36*n)))
    return (qmin(ends[0],1),mul(-1,qmin(ends[1],1)),
            add(r,mul(S,g)),sub(r,mul(S,g)),
            lower(lo-18,36),mul(-1,lower(hi-18,36)))


@lru_cache(None)
def transform(i,word,old,new):
    text = LABELS[i]+word
    assert not any(p in text for p in BANS) and set(word)<=set("123")
    j = max((s for s,v in enumerate(LABELS) if text.endswith(v)),
            key=lambda s:len(LABELS[s]))
    a,b,c,d = charts[j]
    e,f,g,h = charts[i]
    def apply(t):
        x,y = d*t*new-b,a-c*t*new
        for m in word[::-1]:
            x,y = y,x+int(m)*y
        return old*(e*x+f*y),g*x+h*y
    return j,apply(0),apply(1)


def pull(i,j,sign,x,y):
    parity = (-1)**(len(x)+len(y))*sign
    u,l0,l1 = transform(i,x,1,1)
    v,r0,r1 = transform(j,y,sign,parity)
    def val(L,R):
        a,b = L
        c,d = R
        return mul((-1)**len(x), (a*d,b*c-a*d,a*c,-b*d))
    h = val(l0,r0)
    p = sub(val(l1,r0),h)
    q = sub(val(l0,r1),h)
    g = sub(sub(val(l1,r1),h),add(p,q))
    return [(u,v,parity,(p,q,g,mul(-1,h))),
            (v,u,parity,(q,p,mul(parity,g),mul(-parity,h)))]


def load():
    global charts,cuts,radii
    data = json.loads((HERE/"ordinary.json").read_text())
    assert data["unit"]==S and data["grid"]==GRID and data["length"]==6
    assert tuple(data["labels"])==LABELS and tuple(data["bans"])==BANS
    charts,cuts,radii = (data[n] for n in ("charts","cuts","radii"))
    assert len(cuts)==13 and cuts[-1]*2==S
    masks,hints = {},{}
    for i in range(10):
        for j in range(10):
            for sign in (1,-1):
                for k in range(12):
                    masks[i,j,sign,k] = []
    lines = (HERE/"ordinary.txt").read_text().splitlines()
    for row,line in zip(masks,lines,strict=True):
        left,right = line.split("|")
        p = iter(map(int,left.split()))
        masks[row] = list(zip(p,p,strict=True))
        hints[row] = [w.split("/") for w in right.split()]
    return masks,hints


def check():
    masks,hints = load()
    count = used = pieces = peak = 0
    for row,ivals in masks.items():
        todo = [polytope(box(row,a,b,(P,Q,G,Z),True)) for a,b in ivals]
        for x,y in hints[row]:
            if not todo:
                break
            assert 1<=len(x)+len(y)<=6
            used += 1
            for i,j,s,coeff in pull(*row[:3],x,y):
                for k in range(12):
                    target = i,j,s,k
                    for a,b in masks[target]:
                        walls = box(target,a,b,coeff,False)
                        # Ignore a cell if one plane already separates it.
                        if any(all(dot(f,v)<=0 for _,vs in todo for v in vs) for f in walls):
                            continue
                        todo = [p for poly in todo for p in remove(poly,walls)]
                        pieces += len(todo)
                        peak = max(peak,len(todo))
        assert not todo,row
        count+=1
    assert count==2400
    print("rows",count,"steps",used,"fragments after cuts",pieces,"peak",peak)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    check()
