"""Independent raw forbidden-word and physical entry checks for PR #106."""
from pathlib import Path
from itertools import product
from fractions import Fraction as F
from functools import lru_cache
import hashlib,json,lzma,sys
base=Path(__file__).resolve().parent.parent/'2026-12-20-width'
sys.path.insert(0,str(base.resolve()))
from chart import Chart, UNIT, ratio_cuts
cfg=json.loads((base/'hazel.json').read_text())
bans=set(cfg['bans']); N=max(map(len,bans))-1
assert N==8 and bans=={w[::-1] for w in bans}
c=Chart(tuple(cfg['bans']),cfg['width'],cfg['grid'],cfg['scale'],
        split=tuple(cfg['split']),group=cfg['group'])
def legal(w):return not any(b in w for b in bans)
def tup(w):return tuple(map(int,w))
def strings(n):return (''.join(x) for x in product('123',repeat=n))
@lru_cache(None)
def label(w):return c.index[c.key(tup(w))]
contexts=sorted(w for w in strings(N) if legal(w))
for w in contexts:
    assert any(legal(w+pad+'2'*(N+1)) for n in range(3) for pad in strings(n))
    i=label(w)
    assert i<34
    for d,j in zip('123',c.edges[i]):
        if legal(w+d):
            assert j==label((w+d)[-N:])
        else:
            assert j<0
print("raw legal contexts",len(contexts),"checked",3*len(contexts),"transitions")
# Continued fraction evaluation is by composition, not continuant matrices.
def cf(w,x):
    for d in w[::-1]:
        x=1/(int(d)+x)
    return x
def enclosing(w):
    u,v=cf(w,F(1,4)),cf(w,F(4,5))
    return min(u,v),max(u,v)
def greedy(prefix, low, length=120, first='123'):
    w=prefix
    for k in range(length):
        opts=[d for d in ('123' if k else first) if legal(w+d)]
        w+=max(opts) if low==(k%2==0) else min(opts)
    return w[len(prefix):]
# Endpoints of all 42 states checked through raw legality, allowing a
# restricted first digit for each of the eight partial states.
representatives=[''.join(map(str,w)) for w in c.reps]
for i,j in enumerate(c.partial):
    if j>=0:
        while len(representatives)<=j:representatives.append(None)
        if representatives[j] is None:representatives[j]=representatives[i]
for i,w in enumerate(representatives):
    first='123' if i<34 else '23'
    e=[F(t,UNIT) for t in c.ends[i]]
    for low,(a,b) in ((True,e[:2]),(False,e[2:])):
        A,B=enclosing(greedy(w,low,first=first))
        assert a<=A<=B<=b,(i,w,low,a,A,B,b)
print("raw greedy 84 endpoint enclosures checked")
# Compute physical extrema of both root cylinders through raw legality.
def arm(w):
    out=[]
    for low in (True,False):
        tail=greedy(w,low!=(len(w)%2==1))
        out.append(enclosing(w+tail))
    m,M=out
    k=cf(w[::-1],F(0))
    lo,hi=(F(x,UNIT) for x in c.shapes[label(w)])
    assert lo<=k<=hi
    return w,label(w),len(w)%2,m,M,(M[0]-m[1],M[1]-m[0])
x,y=sorted(map(arm,cfg['roots'][0]),key=lambda z:z[-1][0],reverse=True)
i,p,m,M,u=x[1:];j,q,a,A,v=y[1:]
lo,hi=v[0]/u[1],v[1]/u[0]
cuts=[F(n,UNIT) for n in ratio_cuts(c.width,1,c.scale)]
bins=[k for k in range(c.width) if cuts[k]<=lo<=hi<=cuts[k+1]]
(k,)=bins
cell=(2*(i*c.n+j)+(p^q))*c.width+k
assert cell==62405
raw=(base/'hazel.txt.xz').read_bytes()
assert hashlib.sha256(raw).hexdigest()==cfg['sha256']
data=lzma.decompress(raw)
rows=data.splitlines()
v=list(map(int,rows[cell].split()));pair=list(zip(v[::2],v[1::2]))
assert (22,199) in pair
l,h=(9,186) if p else (22,199)
lower=3+(1-F(l,208))*(m[1]+a[1])+F(l,208)*(M[1]+A[1])
upper=3+(1-F(h,208))*(m[0]+a[0])+F(h,208)*(M[0]+A[0])
start=F('4.3118997824499431300111733');top=F('4.312')
assert lower<start<top<upper
print("independent entry",cell,"covering",(float(lower),float(upper)))
# Exact comparisons: B-start>5.3e-18 and B-start<5.4e-18.
def below_B(t):
    a=13369-2769*t
    return a>0 and a*a>452*452*10
assert below_B(start+F(53,10**19)) and not below_B(start+F(54,10**19))
print("algebraic improvement bracket (5.3e-18,5.4e-18)")
# Check actual archived pads on every suffix, not just prefix representatives.
new=Path(__file__).resolve().parent.parent/'2026-12-23-guard'
receipt=json.loads((new/'verification.json').read_text())
pads=receipt['pads']
assert len(pads)==37 and all(len(p)<=2 for p in pads.values())
proper_prefixes={b[:j] for b in bans for j in range(len(b))}
assert set(pads)=={w for w in proper_prefixes if legal(w)}
cut3={'231','313','132','323'}; cuts=0; block='2313'*5
for w in contexts:
    p=max((x for x in proper_prefixes if w.endswith(x)),key=len)
    joined=w+pads[p]+'2'*70
    assert legal(joined)
    if w[-3:] not in cut3:
        cuts+=1
        assert block not in joined
print("actual stored pads and cut restriction",len(contexts),cuts)
# A separate check of the limit of a uniform guard, not a spectral gap.
x,y=receipt['obstruction']['x'],receipt['obstruction']['y']
w='111111'+'2'*9+x+'3'+y+'2'*9
assert legal(w) and block not in w and block not in '1231'+'2'*9
rival=3+sum(enclosing(z)[0] for z in [x[::-1],y])
assert rival>F('4.31189978244994313001117319')
assert start-rival<F(11,10**26)
print("uniform guard obstruction exact comparison, margin <1.1e-25")
# Verify actual shape interval propagation and all early continuations,
# since the literal roots are shorter than maximum memory.
shapes=[tuple(F(y,UNIT) for y in r) for r in c.shapes]
edges=0
for i, (lo,hi) in enumerate(shapes):
    for d,j in enumerate(c.edges[i],1):
        if j<0:continue
        L,H=shapes[j]
        assert L<=1/(d+hi)<=1/(d+lo)<=H
        edges+=1
    p=c.partial[i]
    if p>=0:
        L,H=shapes[p]
        assert L<=lo<=hi<=H
early=0
for root in cfg['roots'][0]:
    queue=[root]
    while queue:
        w=queue.pop()
        i=label(w)
        for d,j in zip('123',c.edges[i]):
            if legal(w+d):
                assert j==label(w+d)
                if len(w)+1<N:queue.append(w+d)
            else:assert j<0
            early+=1
print("shape propagation",edges,"edges; short root continuations",early)
