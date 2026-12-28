"""Projection gaps on the full shift X after the all-2 prefix."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import isqrt
from hashlib import sha256
import json

if not __debug__:
    raise SystemExit("enable assertions")

WORDS = ("131", "2313", "21322", "21323", "123121")
BANS = sorted(set(WORDS) | {w[::-1] for w in WORDS})
Q = 10**33
P = 10**9
WIDTH = Q*194//10**6
ERROR = P*Q**2//10000


def graph():
    pref = {w[:i] for w in BANS for i in range(len(w))}
    origin = max((v for v in pref if set(v) <= {"2"}), key=len)
    labels = [origin]
    adj = []
    for s in labels:
        row = []
        for d in "123":
            u = s+d
            if u.endswith(tuple(BANS)):
                row.append(-1)
                continue
            w = max((v for v in pref if u.endswith(v)), key=len)
            if w not in labels:
                labels.append(w)
            row.append(labels.index(w))
        adj.append(row)
    live = set(range(len(adj)))
    while True:
        new = {i for i in live if any(j in live for j in adj[i])}
        if new == live:
            break
        live = new
    ids = sorted(live)
    assert ids[0]==0
    adj = [[ids.index(j) if j in live else -1 for j in adj[i]] for i in ids]
    back = {0}
    while True:
        before = len(back)
        back |= {i for i,a in enumerate(adj) if set(a) & back}
        if len(back)==before:
            break
    assert len(back)==len(adj)==20 and adj[0][1]==0
    return adj


ADJ = graph()


def extreme(i, high):
    prefix = ""
    seen = {}
    while (i,high) not in seen:
        seen[i,high] = len(prefix)
        options = [d for d,j in enumerate(ADJ[i],1) if j >= 0]
        d = max(options) if not high else min(options)
        prefix += str(d)
        i,high = ADJ[i][d-1],not high
    n = seen[i,high]
    return prefix[:n],prefix[n:]


@lru_cache(None)
def value(start, period):
    n = (160+len(period)-1)//len(period)
    a,b,c,d = 1,0,0,1
    for k in map(int,start+period*n):
        a,b,c,d = b,a+k*b,d,c+k*d
    assert abs(a*d-b*c)==1
    lo,hi = sorted((F(b,d),F(a+b,c+d)))
    assert hi-lo < F(1,Q*10000)
    return lo,hi


STARTS = [[extreme(i,h) for h in (False,True)] for i in range(len(ADJ))]
M0, M1 = [value(*word) for word in STARTS[0]]
R0 = F(isqrt(2*(Q*Q)**2),Q*Q)-1
R1 = R0 + F(1,Q*Q)
assert (1+R0)**2 < 2 < (1+R1)**2


def normalize(x,m,M,r):
    return (x-m)*(1+r*M)/((M-m)*(1+r*x))


@lru_cache(None)
def end(word,i,high):
    p,t = STARTS[i][high ^ (len(word)%2)]
    a,b = value(word+p,t)
    x = normalize(a,M0[1],M1[1],R0)
    y = normalize(b,M0[0],M1[0],R1)
    u,v = max(0,(Q*x).__floor__()),min(Q,(Q*y).__ceil__())
    assert 0 <= u <= v <= Q and v-u<=2
    return u,v,word+p,t


def blocks():
    """(left endpoint, right endpoint), increasing in the arm coordinate."""
    def pieces(w,i):
        a,b = end(w,i,0),end(w,i,1)
        if b[1]-a[0] < WIDTH:
            yield a,b
        else:
            assert len(w)<20
            for d in ((1,2,3) if len(w)%2 else (3,2,1)):
                j = ADJ[i][d-1]
                if j>=0:
                    yield from pieces(w+str(d),j)
    ans = []
    count = 0
    for a,b in pieces("",0):
        count += 1
        if not ans or a[0]-ans[-1][1][1] > WIDTH:
            ans.append([a,b])
        else:
            y = ans[-1][1]
            assert 0 < a[0]-y[1] and a[1]-y[0] < WIDTH
            ans[-1][1] = b
    assert ans[0][0][0]==0 and ans[-1][1][1]==Q
    assert len(ans)==186
    return ans,count


def plane(x,y):
    return P//2*(x+y)*Q, (y-x)*Q, x*y


def eval_at(f,u,v):
    a,b,c = f
    return a+u*b+v*c


def delta(a,b):
    return tuple(z-w for z,w in zip(a,b))


def products(b):
    for i,(l,h) in enumerate(b):
        for j,(s,t) in enumerate(b):
            lo = plane(l[0],s[0]),plane(l[1],s[1])
            hi = plane(h[0],t[0]),plane(h[1],t[1])
            yield (i,j),lo,hi


# Each line is the last lower pair, the first upper pair and the
# distance in q until which to verify this particular gap.
SLOTS = ((50,83,84,48,80000),(24,139,130,25,420000),(34,101,102,33,310000))


def classify(prods, lim, max_g):
    out = []
    for i,j,k,l,u_max in SLOTS:
        low, high = prods[i,j][1],prods[k,l][0]
        assert u_max<lim and i<j and k>l
        for (x,y),(start,stop) in prods.items():
            if stop[1][0] <= low[0][0] or (x,y) in ((i,j),(j,i)):
                diff = delta(low[0],stop[1])
                if (x,y) not in ((i,j),(j,i)):
                    assert min(eval_at(diff,u,v) for u,v in product((0,u_max),(-max_g,max_g))) > 0, (i,j,x,y,'left')
            else:
                diff = delta(start[0],high[1])
                if (x,y) not in ((k,l),(l,k)):
                    assert min(eval_at(diff,u,v) for u,v in product((0,u_max),(-max_g,max_g))) > 0, (i,j,x,y,'right')
        small,big = delta(high[0],low[1]), delta(high[1],low[0])
        assert min(z[1] for z in low)>0>max(z[1] for z in high)
        for v in (-max_g,max_g):
            assert eval_at(small,0,v)>ERROR and eval_at(big,u_max,v)<ERROR
            assert eval_at(small,u_max,v)>0
        out.append((low[1], high[0], 0, u_max))
    return out


# Virtual starting and ending levels. Neither is used as an
# actual projection, and each is 10 times the test width outside
# the interval in the assertion.
FROM = (P*Q**2*249//1000,0,0)
TO = (P*Q**2*751//1000,0,0)


def spans(sources, extra, L,H, A,B):
    # A short greedy path among hulls at the midpoint. Only the
    # four-corner test for each edge is used in the proof.
    x,y = (L+H)//2,(A+B)//2
    options = [(eval_at(f,x,y),eval_at(g,x,y),f,g) for f,g in sources]
    for f,g,w,u in extra:
        if w<=L and H<=u:
            options.append((eval_at(f,x,y),eval_at(g,x,y),f,g))
    options.sort(key=lambda v:v[0])
    def bound(left,right):
        a,b,c = delta(right,left)
        return a+b*(H if b>0 else L)+c*(B if c>0 else A)

    s,t = FROM,FROM[0]
    n = 0
    room = ERROR
    k = 0
    while True:
        if bound(s,TO)<ERROR:
            return n, min(room,ERROR-bound(s,TO)), None
        best = revisit = None
        while k < len(options) and options[k][0] < t+ERROR:
            at,end,f,g=options[k]
            if end > t and (best is None or best[0] < end):
                gap = bound(s,f)
                if gap < ERROR:
                    best = end,g,gap
                elif revisit is None:
                    revisit = k
            k+=1
        if best is None:
            return n,0,s
        if revisit is not None:
            k=revisit
        t,s,gap=best
        room = min(room,ERROR-gap)
        n+=1


def cover(prods,extra,lim,max_g):
    sources = [(l[1],h[0]) for l,h in prods.values()
               if h[1][0]*100>24*P*Q*Q and l[0][0]*100<76*P*Q*Q]
    joins = [0,80000,160000,235000,310000,370000,420000]
    joins += list(range(510000,lim,90000)) + [lim]
    joins = sorted(set(joins + [LEFT, RIGHT]))
    chain = []
    def part(L,H,A,B,level):
        n,r,x = spans(sources,extra,L,H,A,B)
        if x is None:
            assert r>0
            chain.append((L,H,A,B,n,r,level))
            return
        assert level<16, (L,H,A,B,x[0]//(P*Q*Q//10**10))
        if H-L >= (B-A)//8:
            M = (L+H)//2
            part(L,M,A,B,level+1)
            part(M,H,A,B,level+1)
        else:
            M = (A+B)//2
            part(L,H,A,M,level+1)
            part(L,H,M,B,level+1)
    for start,stop in zip(joins,joins[1:]):
        part(start,stop,-max_g,max_g,0)
    return chain


LIMIT = 15000000
GAMMA = 400000
LEFT, RIGHT = 11500000, 13200000
CASE = ((117,98), (95,128), (94,129), (116,99))


def fourth(prods):
    a,b,c,d = CASE
    l0,l1 = prods[a][1],prods[b][1]
    r0,r1 = prods[c][0],prods[d][0]
    corners = list(product((LEFT,RIGHT),(-GAMMA,GAMMA)))

    def lower(l,r):
        f = delta(r,l)
        return min(eval_at(f,u,g) for u,g in corners)

    # The true gap has the form (max(L0,L1),min(R0,R1)).
    assert min(lower(l[1],r[0]) for l in (l0,l1) for r in (r0,r1))>0
    # Extending this fourth bridge to L1 and R0 can additionally
    # fill only intervals of length strictly less than the threshold.
    assert lower(l0[1],l1[0])>-ERROR and lower(r0[1],r1[0])>-ERROR
    for ij,(s,t) in prods.items():
        if ij in CASE:
            continue
        assert (lower(t[1],l0[0])>0 or lower(t[1],l1[0])>0 or
                lower(r0[1],s[0])>0 or lower(r1[1],s[0])>0)
    # When L0 to R0 reaches the threshold, L1 to R0 is already long.
    assert lower(l0[1],r1[0])>ERROR
    assert delta(r0[0],l1[1])[1]>0
    for v in (-GAMMA,GAMMA):
        assert eval_at(delta(r0[0],l1[1]),11619000,v)>ERROR
        assert eval_at(delta(r0[1],l0[0]),11619000,v)<ERROR
    assert max(f[1] for f in l0+r1)<0<min(f[1] for f in r0+l1)
    for v in (-GAMMA,GAMMA):
        assert eval_at(delta(r0[1],l0[0]),LEFT,v)<ERROR
        assert eval_at(delta(r1[1],l1[0]),RIGHT,v)<ERROR
        assert min(eval_at(delta(r[0],l[1]),12000000,v)
                   for r in (r0,r1) for l in (l0,l1))>ERROR
    return l1[1],r0[0],LEFT,RIGHT



def report():
    b,n = blocks()
    assert F(".27") < M0[0] and F(".77")<M1[0]<M1[1]<F(".78")
    assert M1[1]-M0[0]<F(".5") and R0>F(".41")
    assert F(".0009")*F(".5")/((1+F(".41")*F(".77"))*(1+F(".41")*F(".27")))<F(1,3000)
    assert WIDTH*(P//2+LIMIT+GAMMA)*Q < ERROR
    assert P//2-LIMIT-GAMMA>0
    prods = {k:(l,h) for k,l,h in products(b)}
    extra = classify(prods,LIMIT,GAMMA)+[fourth(prods)]
    assert all(h[0][0]>l[1][0] for l,h in prods.values())
    for i,(f,g,l,r) in enumerate(extra):
        a,z = [(299,302),(403,407),(424,427),(676,680)][i]
        for u,v in product((l,r),(-GAMMA,GAMMA)):
            # Locate the whole artificial bridge, leaving at least
            # 10^-20 for outward rounding at actual points.
            assert eval_at(f,u,v) > a*P*Q**2//1000 + 10**48
            assert eval_at(g,u,v) < z*P*Q**2//1000 - 10**48

    def threshold(lower,upper,kind):
        # Solve B-A=10^-4 in the normalized u coordinate with v fixed.
        a,b = prods[lower][1], prods[upper][0]
        d,e = delta(b[0],a[1]),delta(b[1],a[0])
        def solve(v):
            x,y = sorted(F(ERROR-eval_at(h,0,v),h[1]*P) for h in (d,e))
            assert y-x<F(1,10**22)
            return [(x*10**20).__floor__(),(y*10**20).__ceil__()]
        faces = [solve(v) for v in (-GAMMA,0,GAMMA)]
        return dict(kind=kind, bottom=lower, top=upper, limits=faces)

    cuts = [threshold((i,j),(k,l),"falling") for i,j,k,l,_ in SLOTS]
    a,b1,c,d = CASE
    cuts += [threshold(a,c,"rising"),threshold(b1,d,"falling")]
    for lev in (0,1,2):
        order = [cuts[i]["limits"][lev] for i in (0,2,1,3,4)]
        assert all(r[1]<s[0] for r,s in zip(order,order[1:]))
    chain = cover(prods,extra,LIMIT,GAMMA)
    sample = {}
    for row in cuts:
        for selector,key in enumerate(("top","bottom")):
            for index in row[key]:
                word = b[index][selector]
                sample[str(index)+"-+"[selector]] = word[2:]
    return dict(forbidden=BANS, states=len(ADJ), cylinders=n, blocks=len(b),
                rectangles=len(prods), markers=sample,
                weights=[P,LIMIT,GAMMA], grid=Q, scale_limits=10**20,
                cuts=cuts, boxes=len(chain), depth=max(c[-1] for c in chain),
                hulls=sum(c[4] for c in chain), margin=min(c[5] for c in chain),
                certificate=sha256(json.dumps(chain,separators=(",",":")).encode()).hexdigest())


if __name__=="__main__":
    print(json.dumps(report(), indent=2))
