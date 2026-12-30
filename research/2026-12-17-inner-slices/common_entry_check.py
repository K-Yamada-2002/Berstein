"""Fixed-entry rescaling and independent replay of the thickness witnesses."""
import json
from pathlib import Path
from fractions import Fraction as F
from inner import G, cf, ctx, choices, end, legal, shift

D=Path(__file__).resolve().parent
A=G[0]**2,G[1]**2
lo,hi=F('.00229'),F('.006')
assert lo<A[0]*hi
assert lo/A[0]**2 < F('.015696') < F('.281872') < hi/A[1]**4
assert F('2e-8')/A[0]**4 < F('9.4e-7')
assert F('2e-7')/A[0]**4 < F('9.4e-6')

def hull(w):
    low=len(w)%2==0
    return [shift(G,cf(w,end(ctx('111'+w),small)),G) for small in (low,not low)]

def endpoint_cut(obj):
    w=obj['prefix']
    a,b=obj['gap'].split('/')
    assert a.startswith(w) and b.startswith(w) and len(a)==len(b)
    u=a[:-1]
    assert b[:-1]==u and legal('111'+u)
    digits=choices(ctx('111'+u),len(u)%2==0)
    i=digits.index(a[-1])
    assert digits[i+1]==b[-1]
    l=hull(a)[1]
    r=hull(b)[0]
    L,R=hull(w)
    assert l[1]<r[0]
    if obj['stop']=='left boundary': bridge=l[1]-L[0]
    elif obj['stop']=='right boundary': bridge=R[1]-r[0]
    else: raise ValueError('Unsupported witness')
    assert F(0)<bridge/(r[0]-l[1])<F(obj['upper'])

for line in (D/'thickness.ndjson').read_text().splitlines():
    x=json.loads(line)
    endpoint_cut(x['left'])
    endpoint_cut(x['right'])
    assert F(x['left']['upper'])*F(x['right']['upper'])==F(x['product_upper'])<F('.066')
print('common entry scales and eight endpoint-gap thickness witnesses passed')

# A broad, genuine gap in this restricted tangent sum; not in the spectrum.
# The two values bracketing it are attained extremal pairs.
import entry_global as atlas
from inner import plus, mul
bridge=(F('-.010980'),F('-.010704'))
x,y=hull('2'),hull('1')
outer=plus(x[0],mul(atlas.Q,y[0])),plus(x[1],mul(atlas.Q,y[1]))
assert outer[0][1]<bridge[0]<bridge[1]<outer[1][0]
l,h=bridge[0]*atlas.S//1,-(-bridge[1]*atlas.S//1)
for exact in (False,True):
    atlas.EXACT=exact
    atlas.side.cache_clear()
    r=atlas.check(('2','1'),l,h,18,1000000)
    assert r[0]=='excluded'
    print('entry-hull gap',exact,r)
