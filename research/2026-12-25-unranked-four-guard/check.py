"""An independent, rank-free height guard for the four state-aware words.

Regenerate the original Hazel chart; then keep only its ordinary edges and
the four forbidden monitored paths. This verifies NO row certificates.
Python 3.10+, standard library; exact integer and rational arithmetic.
"""
from collections import defaultdict, deque
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
from pathlib import Path
from tempfile import TemporaryDirectory
import json, sys

HERE=Path(__file__).resolve().parent
WIDTH=HERE.parent/'2026-12-20-width'
sys.path.insert(0,str(WIDTH))
from chart import Chart
MASKS={15:10,17:10,18:8,20:2,21:12,22:2,23:4,24:2,25:2,26:4,
       27:2,28:2,29:4,30:2,32:8,33:4}
WORDS=((17,'11213112313'),(17,'11312112313'),(32,'32113121123'),(32,'321121311231'))
LIMIT=F('4.31180159050316831821970')
EXPECTED=(F(8311159988035657,1927537420105401),F(-339714260,1927537420105401))
CHART_SHA='8ebf9c3df98756f5f58741be21344aa61a2c9217ef153b046f2f0f9d34a775fd'

def chart_data():
    cfg=json.loads((WIDTH/'hazel.json').read_text())
    c=Chart(tuple(cfg['bans']),cfg['width'],cfg['grid'],cfg['scale'],
            split=tuple(cfg.get('split',())),memory=cfg.get('memory',2),
            group=cfg.get('group',''))
    with TemporaryDirectory() as tmp:
        p=Path(tmp)/'chart';c.write(p,cfg['ratio_parts'])
        assert sha256(p.read_bytes()).hexdigest()==CHART_SHA
    assert c.n==42 and all(-1<=j<34 for r in c.edges[:34] for j in r)
    assert c.index[c.key(tuple(map(int,'111111')))]==1
    assert c.index[c.key(tuple(map(int,'1231')))]==32
    assert c.edges[16][1]==16 and 16 not in MASKS
    assert all(c.edges[i][d-1]>=0 for i,m in MASKS.items() for d in (1,2,3) if m&(1<<d))
    return c.edges[:34]

def machine(adj):
    # Track only the last m-1 monitored symbols; retain all their ordinary
    # source states. Check banned suffix BEFORE truncating. Nonmonitored
    # digits erase the history. No rank or run-length condition is used.
    banned=tuple((i,tuple(map(int,w)))for i,w in WORDS)
    m=max(len(w) for i,w in banned)-1
    roots=[(i,(),(i,))for i in range(34)]
    nodes=roots.copy();num={z:i for i,z in enumerate(nodes)};edges=[]
    for k,(_,word,hist) in enumerate(nodes):
        for a,j in enumerate(adj[hist[-1]],1):
            if j<0:continue
            if MASKS.get(hist[-1],0)&(1<<a):
                u,h=word+(a,),hist+(j,)
                if any(len(u)>=len(v) and u[-len(v):]==v and h[len(u)-len(v)]==i
                       for i,v in banned):
                    continue
                u,h=u[-m:],h[-m-1:]
                z=h[0],u,h
            else:z=roots[j]
            if z not in num:num[z]=len(nodes);nodes.append(z)
            edges.append((k,a,num[z]))
    return nodes,edges

def matrix(w):
    a,b,c,d=1,0,0,1
    for x in w:a,b,c,d=b,a+x*b,d,c+x*d
    assert abs(a*d-b*c)==1
    return a,b,c,d

def add(x,y):return x[0]+y[0],x[1]+y[1]
def mul(x,y):return x[0]*y[0]+10*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def div(x,y):
    d=y[0]*y[0]-10*y[1]*y[1];assert d
    return mul(x,(y[0]/d,-y[1]/d))
def exact10(path):
    pref,cyc=path
    a,b,c,d=matrix(cyc)
    disc=(d-a)**2+4*b*c
    k=isqrt(disc//10);assert 10*k*k==disc
    t=(F(a-d,2*c),F(k,2*c))
    a,b,c,d=matrix(pref)
    return div(add((F(b),F(0)),mul((F(a),F(0)),t)),
               add((F(d),F(0)),mul((F(c),F(0)),t)))

def enclosure(path,n=180):
    pref,cyc=path
    seq=(pref+cyc*(1+n//len(cyc)))[:n]
    a,b,c,d=matrix(seq)
    return tuple(sorted((F(b,d),F(a+b,c+d))))

def decimal_bound(f,digits,up=False):
    b=10**digits
    a=-(-f.numerator*b//f.denominator) if up else f.numerator*b//f.denominator
    return str(a//b)+'.'+str(a%b).zfill(digits)

def check():
    adj=chart_data();nodes,edges=machine(adj)
    assert len(nodes)==687 and len(edges)==1814
    # All ordinary states admit a short legal pad to the all-2 state.
    # Starting after a nonmonitored digit, history is empty; these pads
    # are shorter than each forbidden word and 2 never reopens a history.
    pads=[]
    for i in range(34):
        seen={i};todo=deque([(i,'')])
        while todo:
            j,w=todo.popleft()
            if j==16:pads.append(w);break
            if len(w)<4:
                for d,k in enumerate(adj[j],1):
                    if k>=0 and k not in seen:
                        seen.add(k);todo.append((k,w+str(d)))
        else:raise AssertionError('no pad')
    assert len(pads)==34 and max(map(len,pads))<min(len(w) for _,w in WORDS)

    # Disjoint forward and reverse graphs. At the left seed vertices,
    # add the exact finite traversal through the marked central block
    # followed by the opposite outward arm. The fixed 3 in the right
    # root word is treated separately below.
    out=defaultdict(list)
    for i,d,j in edges:
        out[('R',i)].append((d,('R',j)))
        out[('L',j)].append((d,('L',i)))
    for i,w,j in [(1,'11111131231',32),(32,'13213111111',1)]:
        cur=('L',i)
        for k,d in enumerate(w):
            nxt=('R',j) if k==len(w)-1 else ('S',i,k)
            out[cur].append((int(d),nxt));cur=nxt
    alive=set(out)
    while True:
        new={i for i in alive if any(j in alive for d,j in out[i])}
        if new==alive:break
        alive=new

    def extreme(start,want_max=True):
        # Greedy on a SET of live states (nondeterminism of reverse graph).
        # CF order alternates; equality of (set,parity) yields a periodic
        # extremal digit string. Every finite prefix has continuation.
        assert start in alive
        states=frozenset([start]);parity=0;seen={};word=[]
        while (states,parity) not in seen:
            seen[states,parity]=len(word)
            opts=[(d,j)for i in states for d,j in out[i] if j in alive]
            digit=(min if ((parity==0)==want_max) else max)(d for d,j in opts)
            word.append(digit);states=frozenset(j for d,j in opts if d==digit)
            parity^=1
        k=seen[states,parity];return word[:k],word[k:]

    # Independently bound ALL vertices by interval DP on the combined
    # graph, starting [0,1]. No use of the lexicographic result in this
    # upper bound; arithmetic rounded only outwards.
    A=10**80;idx={s:k for k,s in enumerate(sorted(alive))}
    ev=[(idx[i],d,idx[j])for i in idx for d,j in out[i] if j in idx]
    V=[(0,A)]*len(idx)
    for _ in range(150):
        nxt=[(A,0)]*len(idx)
        for i,d,j in ev:
            a,b=V[j];l,h=nxt[i]
            nxt[i]=(min(l,A*A//(d*A+b)),max(h,-(-A*A//(d*A+a))))
        V=nxt
    cand=[]
    for i,d,j in edges:
        if d==3 and ('L',i) in alive and ('R',j) in alive:
            a,b=V[idx[('L',i)]],V[idx[('R',j)]]
            cand.append((3*A+a[1]+b[1],i,j))
    cand.sort(reverse=True);_,i,j=cand[0]
    L,R=extreme(('L',i)),extreme(('R',j))
    z=add((F(3),F(0)),add(exact10(L),exact10(R)))
    assert z==EXPECTED
    ll,lh=enclosure(L);rl,rh=enclosure(R);lo,hi=3+ll+rl,3+lh+rh
    assert F(cand[0][0],A)>=lo
    ties=[]
    for ub,i,j in cand:
        if F(ub,A)<lo:break
        l,r=extreme(('L',i)),extreme(('R',j))
        l0,l1=enclosure(l);r0,r1=enclosure(r)
        if 3+l1+r1<lo:continue
        assert add((F(3),F(0)),add(exact10(l),exact10(r)))==z
        ties.append([i,j])
    assert ties
    # The only remaining noncentral 3 inside the fixed entry 1231.
    def prepend(w,p):return list(map(int,p))+w[0],w[1]
    fL=enclosure(prepend(extreme(('R',1),False),'213111111'))
    fR=enclosure(prepend(extreme(('R',32),False),'1'))
    assert 3+fL[1]+fR[1]<lo
    # Two tails agreeing with a comparison sequence for ≥80 digits.
    assert hi+F(2,2**79)<LIMIT
    return dict(chart_sha256=CHART_SHA,ordinary_states=34,
                history_states=len(nodes),edges=len(edges),
                graph_sha256=sha256(''.join(f'{i} {d} {j}\n'for i,d,j in edges).encode()).hexdigest(),
                central_candidates=len(cand),ties=ties,pads=pads,
                left=[''.join(map(str,w))for w in L],
                right=[''.join(map(str,w))for w in R],
                exact=[str(g)for g in z],lower=decimal_bound(lo,65),
                upper=decimal_bound(hi,65,True),
                fixed_upper=decimal_bound(3+fL[1]+fR[1],34,True),
                robust_margin_lower=decimal_bound(LIMIT-hi-F(2,2**79),40),
                claim='conditional height guard only; no rank, row, or interval acceptance')

if __name__=='__main__':
    assert __debug__
    print(json.dumps(check(),indent=2))
