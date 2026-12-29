"""Read the original Hazel table. No conclusion about new response strategies."""
from hashlib import sha256
from tempfile import TemporaryDirectory
import sys

from ceilings import ADJ, F, HERE, MASKS, Path, defaultdict, eight, fixed, interval, json
sys.path.insert(0,str(HERE.parent/"2026-12-29-trim"))
import cuts

BASE = eight.old.d.old.pitch.replay.base
START,STOP = F("4.30183"),F("4.3115")
EPS = F(1,10**7)


def available():
    initial = cuts.edited()
    more = (HERE.parent/"2026-12-29-reserved/cells.txt").read_bytes()
    assert sha256(initial).hexdigest()=="a49bb5b65a7378456098c30ee74fc1357c16f7f721a01a76b22d8139a98defda"
    assert sha256(more).hexdigest()=="0929d6eb5eee4888c6b7c998a316ae1e15b1d47c6a5cbc31648cbd8453315597"
    absent = set(eight.old.d.three.DELETE)
    assert len(absent)==80
    absent.update(tuple(map(int,s.split()[:2])) for s in (initial+more).splitlines())
    return {i for i,z in absent}


def partial():
    # Each of seven histories ending at state 8 or 27.
    denied = set()
    leaves = {8:set(),27:set()}
    for k,line in enumerate(eight.old.n.headers()):
        s,w = line.decode().split()
        v = set(map(int,s.split(",")))
        for c in w:
            v = {ADJ[i][int(c)-1] for i in v}
            i, = v
            assert i>=0
            denied.add(i)
        assert i==(8 if k<6 else 27)
        for j in map(int,s.split(",")):
            assert (j,w) not in leaves[i]
            leaves[i].add((j,w))
    for v,ends in leaves.items():
        visited = set()
        def back(u,w):
            if (u,w) in ends:
                visited.add((u,w))
                return
            assert u in denied and len(w)<4
            sources = [(j,str(d)) for j,row in enumerate(ADJ) for d,t in enumerate(row,1) if t==u]
            assert sources
            for j,d in sources:
                back(j,d+w)
        back(v,"")
        assert visited==ends
    return denied


def past():
    # Two witnesses on the ordinary graph, read inward.
    choices = {16:("","")}
    for _ in range(12):
        more = defaultdict(list)
        for i,pair in choices.items():
            for d,j in enumerate(ADJ[i],1):
                if j>=0 and not MASKS.get(i,0)&(1<<d):
                    more[j].extend(str(d)+x for x in pair)
        choices = {j:(min(ws,key=lambda w:interval(w)[1]),max(ws,key=lambda w:interval(w)[0]))
                   for j,ws in more.items()}
    for i,pair in choices.items():
        for w in pair:
            v = 16
            for d in map(int,reversed(w)):
                assert not MASKS.get(v,0)&(1<<d)
                v = ADJ[v][d-1]
                assert v>=0
            assert v==i
    return choices


def side(c,b,w):
    i,k,l,h,s = b.side(w)
    x,y,q,p = BASE.cf_matrix(BASE.digits(w))
    assert i<34 and q>0 and F(p,q)==cf(w[::-1],F(0))
    assert c.shapes[i][0]*q<(p<<40)<c.shapes[i][1]*q
    assert y*q-x*p==(-1)**k and (x,q)==(cf(w,F(0)).numerator,cf(w,F(0)).denominator)
    return i,k,l,h,s,p,q


def cf(w,x):
    for d in reversed(w):
        x = 1/(int(d)+x)
    return x


def narrow(c,b,t,u,record):
    # Independent check with rounded chart endpoints alone.
    l,h = 1-EPS,1+EPS
    def rounded(y,w):
        i,p = y[:2]
        values = [cf(w,F(v,1<<40)) for v in c.ends[i]]
        low,high = sorted(values)[:2],sorted(values)[2:]
        assert low[1]<high[0]
        return i,p,low,high,(high[0]-low[1],high[1]-low[0])
    w,v = record["pair"]
    x,y = rounded(t,w),rounded(u,v)
    if x[4][0]<y[4][0]:
        x,y = y,x
    i,p,m,M,L = x
    j,q,n,N,S = y
    ratio = l*S[0]/(h*L[1]),h*S[1]/(l*L[0])
    rid,k,runs = b.cell(i,p,j,q,*ratio)
    assert k==record["bin"] and 0<ratio[0]<ratio[1]<1
    a,z = record["run"]
    assert rid==record["cell"] and (a,z) in runs
    D = c.grid
    r,s = (D-z,D-a) if p else (a,z)
    lo = 3+h*((D-r)*(m[1]+n[1])+r*(M[1]+N[1]))/D
    hi = 3+l*((D-s)*(m[0]+n[0])+s*(M[0]+N[0]))/D
    return lo,hi


def check(where):
    _,c,b,chart,rows = BASE.data(where)
    assert c.n==42 and c.grid==208 and c.width==419
    assert all(tuple(c.edges[i])==tuple(v) for i,v in enumerate(ADJ))
    assert len(ADJ)==34
    banned,missing = available(),partial()
    inward = past()
    lines,roots,sides,info = [],[],{},[]
    for line in (HERE/"roots.txt").read_text().splitlines():
        w,v,r = line.split()
        lines.append([w,v])
        t,u = side(c,b,w),side(c,b,v)
        roots.append((w,t[0],v,u[0]))
        for x,y,a in ((w,v,t),(v,w,u)):
            i,k,_,_,_,p,q = a
            assert not MASKS.get(i,0) and i not in missing
            assert sides.setdefault(x,[i,p,q])==[i,p,q]
            m,M = inward[i]
            low,high = interval(x[::-1]+"3"+y)
            assert interval(m)[1]<low<high<interval(M)[0]
        info.append((t,u,int(r)))
    original = b.chain(lines,START,STOP)
    assert len(original)==49
    front = START
    widths,records = [],[]
    for (t,u,idx),row in zip(info,original):
        assert row["cell"]==idx and idx not in banned
        low,high = narrow(c,b,t,u,row)
        assert low<front<high
        widths.append(front-low)
        front = high
        moved = [eight.G.q.decimal_bound(low,18,True),eight.G.q.decimal_bound(high,18)]
        records.append(dict(pair=row["pair"],row=idx,bin=row["bin"],run=row["run"],band=moved))
    assert front>STOP and min(widths)>F("0.000001")
    for prev,nextrow in zip(records,records[1:]):
        a,z = map(F,prev["band"])
        l,h = map(F,nextrow["band"])
        assert z<h and z-max(a,l)>F("0.000001")
    states = sorted({row[0] for row in sides.values()})
    assert all(len(path)==12 for i in states for path in inward[i])
    assert len(sides)==54 and len({r["row"] for r in records})==49
    assert len(states)==8
    inner = fixed(roots)
    assert max(inner)<F("4.3018")
    return dict(target=[str(START),str(STOP)],eps=str(EPS),states=states,
                overlap=eight.G.q.decimal_bound(min(widths),18),
                max_denominator=max(z[2] for z in sides.values()),
                fixed_threes=len(inner),fixed_upper=str(max(inner)),sides=sides,
                inward={str(i):inward[i] for i in states},bands=records)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    with TemporaryDirectory() as raw:
        print(json.dumps(check(Path(raw)),indent=2))
