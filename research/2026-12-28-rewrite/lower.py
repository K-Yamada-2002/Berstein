"""An exclusion interval and uniqueness up to reflection at three interior marks."""
from fractions import Fraction as F

from thirds import D, HEADS, N, RHO, Z, centre, hull, raw, value, window, words
from upper import HIGH, LOCAL, LOW

GAP = F("4.51944896999223529887"), F("4.51944896999223529900")
CAP = list(map(F, ("4.427946","4.427943522","4.42794351755")))
DEPTH = [15,23,27]


def search(l,h,cap,n):
    nodes = [("","")]
    counts = []
    for i in range(1,n+1):
        nxt = []
        for a,b in nodes:
            for e in "123":
                x = a+e
                p,q = hull(x)
                for f in "123":
                    y = b+f
                    if x>y:
                        continue
                    u,v = hull(y)
                    if 3+p+u>h or 3+q+v<l:
                        continue
                    w = x[::-1]+"3"+y
                    if any(c=="3" and j!=i and window(w,j,0)>cap for j,c in enumerate(w)):
                        continue
                    nxt.append((x,y))
        nodes = nxt
        counts.append(len(nodes))
        if not nodes:
            break
    return nodes,counts


def departure():
    bounds = []
    for u in words(4):
        if u[0]=="3":
            continue
        w = "3"*N+u
        if any(c=="3" and window(w,j,0)>max(CAP) for j,c in enumerate(w)):
            continue
        a,b = hull(u)
        bounds.append((value(D,a),value(D,b)))
    l,h = min(a for a,b in bounds),max(b for a,b in bounds)
    assert 0<l<h<1
    return l,h,len(bounds)


def size(word,l,h):
    a,b,c,d = raw(word)
    assert a*d-b*c==-1
    scale = (Z+1/Z)/((c*Z+d)*(c*Z+d))
    w = (c/Z-d)/(c*Z+d)
    err = max(w,-w)*RHO*RHO*RHO*RHO*h
    assert 0<scale and err<F(1,100)
    return scale*l/(1+err),scale*h/(1-err)


def negative():
    assert 4+F(6,23)+F(6,29)>F("4.43")
    assert 4+F(12,23)>F("4.52") and F("4.43")**2<20
    assert LOW<HIGH<min(CAP) and max(CAP)<F("4.43")
    l,h = GAP
    assert F("4.1")<l<h<F("4.52")
    nodes,counts = search(l,h,LOW,32)
    assert not nodes
    lo,hi,k = departure()
    unique = []
    for i,(a,b) in enumerate(HEADS):
        assert a<b
        t = centre(a,b)
        leaves,log = search(t,t,CAP[i],DEPTH[i])
        assert leaves and all(x.startswith(a+"3"*N) and y.startswith(b+"3"*N)
                              for x,y in leaves)
        l1,h1 = size(a,lo,hi)
        l2,h2 = size(b,lo,hi)
        assert RHO*max(h1,h2)<min(l1,l2)
        w = a[::-1]+"3"+b
        costs = [(centre(w[:j][::-1],w[j+1:]),j-len(a)) for j,d in enumerate(w)
                 if d=="3" and j!=len(a)]
        best,pos = max(costs)
        assert pos==2 and F("4.38")<best<LOCAL[i]
        assert all(c<best for c,j in costs if j!=2)
        unique.append(dict(counts=log, cost=str(best.a), sqrt13=str(best.b)))
    return dict(exclusion=counts, unique=unique, first=k)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    print(negative())
