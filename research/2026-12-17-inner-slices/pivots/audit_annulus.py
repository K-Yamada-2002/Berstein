"""Independent word audit, not importing the finder or its automaton."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from functools import lru_cache
from math import isqrt
from hashlib import sha256
import sys,json

P=Path(__file__).resolve().parent
B=json.loads((P/'bans.json').read_text())
S=10**48
A=isqrt(5*S*S)
G=F(A-S,2*S),F(A+1-S,2*S)
PFX=('122111112212122131111'+'2312'+'1'*6,'1113211232132112111111'+'3'+'1'*8)
def matrix(w):
    a,b,c,d=1,0,0,1
    for k in map(int,reversed(w)):a,b,c,d=c,d,a+k*c,b+k*d
    return a,b,c,d
def den(w,x):
    _,_,c,d=matrix(w)
    return c*x+d
def hden(w,x):
    a,b,c,d=matrix(w)
    return c*x+d+x*(a*x+b)
# Positive denominators, ignore correlation for a directed enclosure.
L,R='232'+'1'*8,'13'+'1'*11
def ratio(x,y,z,w):return (den(PFX[0],x)*hden(L,z)/(den(PFX[1],y)*hden(R,w)))**2
vals=[ratio(*v) for v in product(G,repeat=4)]
LO,HI=min(vals),max(vals)

@lru_cache(200_000)
def point(i,w):
    orig='111'+w
    assert all(b not in orig for b in B)
    for j in range(60):
        for d in ('321' if (len(w)+j)%2==0 else '123'):
            if not any(orig.endswith(b[:-1]) and b[-1]==d for b in B):break
        else:raise AssertionError('dead prefix')
        orig+=d
    a,b,c,d=matrix(orig[3:])
    x,y=sorted((F(a+4*b,c+4*d),F(4*a+5*b,4*c+5*d)))
    vals=[(v-g)*(1+g*g)/(1+v*g) for g,v in product(G,(x,y))]
    if i:vals=[p*r for p,r in product(vals,(LO,HI))]
    return min(vals)*S//1,-(-max(vals)*S//1)

def check(witnesses,receipt,e,tags):
    expected={x['j']:x for s in Path(receipt).read_text().splitlines() if (x:=json.loads(s)).get('complete')}
    assert set(expected)=={0,1}
    I=[[],[]];D=[sha256(),sha256()]
    for line in Path(witnesses).read_text().splitlines():
        j,w,z=line.split('\t');j=int(j);assert j in (0,1)
        if tags[j]!='-':
            k,ab=tags[j].split('/');assert len(ab)==2 and int(k)%2==j
            assert w.startswith('1'*int(k)+ab[0]) and z.startswith('1'*int(k)+ab[1])
        a,b=point(0,w);c,d=point(1,z);I[j].append((b+d-e,a+c+e))
        D[j].update((w+'/'+z+'\n').encode())
    lo,hi=map(lambda x:int(F(x)*S),('.00229','.006'))
    for j,(start,stop) in enumerate(((-hi,-lo),(lo,hi))):
        assert len(I[j])==expected[j]['n'] and D[j].hexdigest()==expected[j]['sha256']
        front=start
        for a,b in sorted(I[j]):
            if a>front: break
            front=max(front,b)
        assert front>=stop,(j,front,stop)
        print(j,len(I[j]),D[j].hexdigest(),flush=True)
if __name__=='__main__':
    w,receipt,e,*tags=sys.argv[1:]
    check(w,receipt,int(F(e)*S),tags or ['-','-'])
