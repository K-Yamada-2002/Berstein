"""Read pinned chart; independently bracket witness transport using Fraction."""
from fractions import Fraction as Q
from pathlib import Path
from itertools import product
import struct
U = 1<<48
tok = iter(Path('g.dat').read_text().split())
i = lambda: int(next(tok))
assert next(tok) == 'FREIMAN_DYADIC_GRAPH_V1'
states, nxt, start, stop, K, np, root = [i() for _ in range(7)]
assert (states, start, stop, K) == (56, -155, 155, 64)
raw = lambda: (i(),i())
bands = [raw() for _ in range(K)]
pairs = [(i(),i(),i()) for _ in range(np)]
cuts = [raw() for _ in range(stop-start+2)]
sides = []
for _ in range(states):
    width = raw()
    parity, shape, anchor, nn = i(), raw(), i(), i()
    tails = [raw() for _ in range(nn)]
    moves = []
    for e in range(nxt):
        s = i()
        if s < 0:
            moves.append(None)
            continue
        spine,tag,x,eta1,eta2,l,h = i(),i(),raw(),raw(),raw(),i(),i()
        moves.append((s,spine,tag,x,l,h))
    sides.append((parity,shape,anchor,tails,moves))
assert next(tok,None) is None
parity, shape, anchor, tails, moves = sides[0]
bounds = lambda r: tuple(Q(v,U) for v in r)
lat = lambda xs: (min(xs),max(xs))
cs = lambda a,m,k: [(a[m][4],Q(K-k,K)),(a[m][5],Q(k,K))]
s = bounds(shape)
T = list(map(bounds,tails))
prod = lambda a,b: lat([x*y for x,y in product(a,b)])
def dice(a,b,restrict):
    ra, rb = T[a], T[b]
    if a == b:return (0,0)
    def ratio(a):
        if a == anchor:return (1,1)
        if restrict:
            return lat([(1+r*x)/(1+r*y) for r,x,y in product(s,T[anchor],T[a])])
        return lat([(1+r*x)/(1+t*y) for r,t,x,y in product(s,s,T[anchor],T[a])])
    z = prod((ra[0]-rb[1],ra[1]-rb[0]),prod(ratio(a),ratio(b)))
    return (-z[1],-z[0]) if parity else z
def output(a,k,b,j,restrict):
    c={}
    for m,x,v in [(a,k,1),(b,j,-1)]:
        for u,w in cs(moves,m,x): c[u]=c.get(u,0)+w*v
    P=[(u,z) for u,z in c.items() if z>0]; N=[(u,-z) for u,z in c.items() if z<0]
    def one(N):
        P0=list(P); N0=list(N); expr=[]
        while P0:
            x,w=P0.pop(0); y,v=N0.pop(0)
            z=min(w,v)
            expr.append((x,y,z,dice(x,y,restrict)[0]))
            if w>z:P0.insert(0,(x,w-z))
            if v>z:N0.insert(0,(y,v-z))
        assert not N0
        return sum(z*t for _,_,z,t in expr),expr
    return max(one(N),one(N[::-1]))
rawrows=Path('rows').read_bytes()
def bit(g,h,k):
    if k>=0:g,h,k=h,g,-1-k
    return struct.unpack_from('<Q',rawrows,8*((g*states+h)*stop+stop+k))[0]
B=[]; failing=[0,0]; shift = None
for l in Path('witness.txt').read_text().splitlines():
    k,*words=l.split();w=list(map(int,words))
    if k=='piece':front=(0,0,28); shift=w[:2]; continue
    if k=='end':nxtpt=(0,0,29);p,q=w
    else:
        pid,lm,rm,sp,lg,rg,xsp,ysp,xc,yc,a,b,j,k,xL,xU,yL,yU,shiftL,dL,shiftU,dU,p,q,*M=w
        assert pairs[pid]==(lm,rm,sp)
        assert moves[lm][:4]==(lg,xsp,xc,(xL,xU)) and moves[rm][:4]==(rg,ysp,yc,(yL,yU))
        assert M==[bit(lg,rg,idx) for idx in range(a,b+1)]
        nxtpt=(lm,rm,j)
    for idx,n in enumerate((p,q)):
        data=(front[idx],front[2],nxtpt[idx],nxtpt[2])
        no,yes=[output(*data,r) for r in (False,True)]
        bound=Q(n,U)
        failing[0]+=no[0]<bound
        failing[1]+=yes[0]<bound
        assert yes[0]>=bound
        B.append((data,n,yes[1]))
    if l.startswith('hop'):front=(lm,rm,k)
if __name__ == '__main__': print(f'Authenticated graph transitions and all supplied masks. {len(B)} endpoint lower bounds; misses with independent shape interval vs common-r endpoint monotonicity: {failing}.')
